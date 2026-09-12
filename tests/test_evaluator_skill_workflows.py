from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


external_review = load_module(
    "external_review",
    ROOT / ".agents/skills/build-legal-aids/scripts/external_review.py",
)
calibration = load_module(
    "analyze_calibration",
    ROOT / ".agents/skills/calibrate-legal-evaluator/scripts/analyze_calibration.py",
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_external_review_prepare_and_record_preserve_evidence(tmp_path: Path) -> None:
    questions = tmp_path / "questions.json"
    questions.write_text('{"questions": [{"id": "Q1"}]}\n')
    source = tmp_path / "sources.json"
    source.write_text('{"Q1": {"sources": []}}\n')
    coverage = tmp_path / "coverage.md"
    coverage.write_text("# Coverage\n")
    packages = tmp_path / "packages"
    packages.mkdir()
    (packages / "Q1.md").write_text("# Q1 package\n")
    handoff = tmp_path / "handoff"

    external_review.prepare(
        type(
            "Args",
            (),
            {
                "repo_root": str(tmp_path),
                "questions": str(questions),
                "coverage": str(coverage),
                "source": [str(source)],
                "packages_dir": str(packages),
                "output_dir": str(handoff),
                "reviewer": "Opus",
            },
        )()
    )
    manifest = json.loads((handoff / "review-input-manifest.json").read_text())
    assert manifest["status"] == "awaiting_external_review"
    assert [record["role"] for record in manifest["files"]] == [
        "questions",
        "evaluator_package",
        "closed_source",
        "source_coverage",
    ]
    prompt = (handoff / "opus-review-prompt.md").read_text()
    assert "packages/Q1.md" in prompt
    assert "candidate answers" in prompt.lower()

    response = tmp_path / "opus.txt"
    response.write_text("**B1 — BLOCKER — Q1**\nProblem.\n\n**m2 — MINOR — Q1**\nDetail.\n")
    receipt_dir = tmp_path / "receipt"
    external_review.record(
        type(
            "Args",
            (),
            {
                "repo_root": str(tmp_path),
                "handoff_dir": str(handoff),
                "response": str(response),
                "output_dir": str(receipt_dir),
            },
        )()
    )
    preserved = receipt_dir / "external-review-response.md"
    assert preserved.read_bytes() == response.read_bytes()
    disposition = json.loads((receipt_dir / "external-review-disposition.json").read_text())
    assert [finding["finding_id"] for finding in disposition["findings"]] == ["B1", "m2"]
    assert all(finding["disposition"] == "unresolved" for finding in disposition["findings"])


def test_external_review_record_stops_if_reviewed_input_changed(tmp_path: Path) -> None:
    questions = tmp_path / "questions.json"
    questions.write_text("{}\n")
    source = tmp_path / "source.json"
    source.write_text("{}\n")
    packages = tmp_path / "packages"
    packages.mkdir()
    package = packages / "Q1.md"
    package.write_text("draft\n")
    handoff = tmp_path / "handoff"
    external_review.prepare(
        type(
            "Args",
            (),
            {
                "repo_root": str(tmp_path),
                "questions": str(questions),
                "coverage": None,
                "source": [str(source)],
                "packages_dir": str(packages),
                "output_dir": str(handoff),
                "reviewer": "Opus",
            },
        )()
    )
    package.write_text("changed\n")
    response = tmp_path / "response.md"
    response.write_text("review\n")
    with pytest.raises(ValueError, match="changed after handoff"):
        external_review.record(
            type(
                "Args",
                (),
                {
                    "repo_root": str(tmp_path),
                    "handoff_dir": str(handoff),
                    "response": str(response),
                    "output_dir": str(tmp_path / "receipt"),
                },
            )()
        )


def calibration_fixture(tmp_path: Path) -> tuple[Path, Path, Path]:
    answer_root = tmp_path / "answers"
    answer_root.mkdir()
    answers = {}
    for answer_id, text in {"high": "high\n", "middle": "middle\n", "low": "low\n"}.items():
        path = answer_root / f"{answer_id}.md"
        path.write_text(text)
        answers[answer_id] = path
    gates = {
        "max_mean_absolute_score_error": 5.0,
        "max_absolute_mean_score_bias": 3.0,
        "min_score_band_agreement": 0.9,
        "min_spearman_correlation": 0.9,
        "min_pairwise_rank_agreement": 0.9,
        "min_winner_agreement": 1.0,
        "min_material_finding_recall": 1.0,
        "max_false_material_findings": 0,
        "max_repeat_mean_absolute_score_change": 3.0,
        "min_repeat_score_band_agreement": 0.95,
        "min_repeat_pairwise_rank_agreement": 0.95,
        "min_repeat_winner_agreement": 1.0,
        "min_repeat_finding_set_agreement": 1.0,
    }
    manifest = {
        "schema_version": 1,
        "status": "frozen",
        "corpus_id": "fixture-v1",
        "evaluator_id": "judge-v1",
        "answer_root": "answers",
        "score_band_cutoffs": [80, 90],
        "gates": gates,
        "questions": [
            {
                "question_id": "Q1",
                "baseline_ranking": ["high", "middle", "low"],
                "answers": [
                    {"answer_id": "high", "path": "high.md", "sha256": digest(answers["high"]), "legacy_score": 95, "material_finding_ids": []},
                    {"answer_id": "middle", "path": "middle.md", "sha256": digest(answers["middle"]), "legacy_score": 85, "material_finding_ids": []},
                    {"answer_id": "low", "path": "low.md", "sha256": digest(answers["low"]), "legacy_score": 70, "material_finding_ids": ["E1"]},
                ],
            }
        ],
    }
    manifest_path = tmp_path / "manifest.json"
    manifest_path.write_text(json.dumps(manifest))

    def result(repetition: int, scores: dict[str, float], ranking: list[str]) -> dict[str, object]:
        return {
            "schema_version": 1,
            "evaluator_id": "judge-v1",
            "repetition": repetition,
            "questions": [
                {
                    "question_id": "Q1",
                    "ranking": ranking,
                    "answers": [
                        {"answer_id": answer_id, "aggregate": score, "material_finding_ids": ["E1"] if answer_id == "low" else []}
                        for answer_id, score in scores.items()
                    ],
                }
            ],
        }

    first = tmp_path / "result-1.json"
    first.write_text(json.dumps(result(1, {"high": 94, "middle": 84, "low": 69}, ["high", "middle", "low"])))
    second = tmp_path / "result-2.json"
    second.write_text(json.dumps(result(2, {"high": 95, "middle": 83, "low": 70}, ["high", "middle", "low"])))
    return manifest_path, first, second


def test_calibration_analyzer_passes_then_requires_repeat(tmp_path: Path) -> None:
    manifest, first, second = calibration_fixture(tmp_path)
    one = calibration.analyze(manifest, [first])
    assert one["status"] == "pass_pending_repeat"
    assert one["first_pass"][0]["metrics"]["material_finding_recall"] == 1.0
    two = calibration.analyze(manifest, [first, second])
    assert two["status"] == "ready"
    assert two["repeatability"]["metrics"]["winner_agreement"] == 1.0


def test_calibration_analyzer_rejects_scale_and_rank_drift(tmp_path: Path) -> None:
    manifest, first, _ = calibration_fixture(tmp_path)
    result = json.loads(first.read_text())
    question = result["questions"][0]
    question["ranking"] = ["low", "middle", "high"]
    for answer in question["answers"]:
        answer["aggregate"] = {"high": 70, "middle": 85, "low": 96}[answer["answer_id"]]
    drift = tmp_path / "drift.json"
    drift.write_text(json.dumps(result))
    analysis = calibration.analyze(manifest, [drift])
    assert analysis["status"] == "not_ready"
    gates = analysis["first_pass"][0]["gates"]
    assert gates["mean_absolute_score_error"] is False
    assert gates["winner_agreement"] is False


def test_calibration_analyzer_accepts_new_question_bootstrap_roles(tmp_path: Path) -> None:
    manifest_path, first, _ = calibration_fixture(tmp_path)
    manifest = json.loads(manifest_path.read_text())
    package = tmp_path / "answers/evaluator-package.md"
    package.write_text("reviewed package\n")
    reference = tmp_path / "answers/reference-answer.md"
    reference.write_text("Sol High reference answer\n")
    manifest["corpus_mode"] = "new_question_bootstrap"
    manifest["roles"] = {
        "reference_answer_builder": "chatgpt/gpt-5.6-sol/high",
        "external_package_reviewer": "opus/manual-handoff",
        "candidate_answer_builder": "antigravity/gemini-flash/medium",
        "baseline_judge": "chatgpt/gpt-5.6-sol/medium",
        "compact_judge": "chatgpt/gpt-5.6-sol/medium",
    }
    question = manifest["questions"][0]
    question["evaluator_ready_status"] = "reviewed"
    question["evaluator_package"] = {
        "path": "evaluator-package.md",
        "sha256": digest(package),
    }
    question["reference_answer"] = {
        "path": "reference-answer.md",
        "sha256": digest(reference),
        "model": "gpt-5.6-sol",
        "effort": "high",
    }
    for answer in question["answers"]:
        answer["baseline_score"] = answer.pop("legacy_score")
        answer["generation"] = {
            "provider": "antigravity",
            "model": "gemini-flash",
            "effort": "medium",
            "attempt": 1,
        }
    manifest_path.write_text(json.dumps(manifest))

    analysis = calibration.analyze(manifest_path, [first])
    assert analysis["status"] == "pass_pending_repeat"

    manifest["roles"]["compact_judge"] = "chatgpt/gpt-5.6-sol/high"
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="compact judge must be"):
        calibration.analyze(manifest_path, [first])

    manifest["roles"]["compact_judge"] = "chatgpt/gpt-5.6-sol/medium"
    question["answers"][0]["generation"] = {
        "provider": "chatgpt",
        "model": "gpt-5.6-sol",
        "effort": "high",
        "attempt": 1,
    }
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="Sol High cannot build candidate"):
        calibration.analyze(manifest_path, [first])


def test_wave1c_reviewed_packages_and_stored_calibration_are_frozen() -> None:
    workspace = ROOT / "calibration/w1c-evaluator-v2"
    package_manifest = json.loads((workspace / "package-manifest-v2.json").read_text())
    assert package_manifest["status"] == "reviewed_not_calibrated"
    assert len(package_manifest["packages"]) == 4
    for record in package_manifest["packages"]:
        output = ROOT / record["output_path"]
        source = ROOT / record["source_path"]
        assert digest(output) == record["output_sha256"]
        assert digest(source) == record["source_sha256"]
        assert output.read_bytes() != source.read_bytes()

    analysis = calibration.analyze(
        workspace / "calibration-manifest-v1.json",
        [
            workspace / "stored-compact-key-repetition-1.json",
            workspace / "stored-compact-key-repetition-2.json",
        ],
    )
    assert analysis["status"] == "not_ready"
    assert [record["metrics"]["winner_agreement"] for record in analysis["first_pass"]] == [1.0, 1.0]
    assert [record["metrics"]["material_finding_recall"] for record in analysis["first_pass"]] == [1.0, 1.0]
    assert analysis["first_pass"][0]["metrics"]["mean_score_bias"] < -8
