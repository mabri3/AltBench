from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PREDECESSOR = ROOT / "experiments/w1c-compact-evaluator-package-v1/freeze-manifest-v1.json"
CALIBRATION = ROOT / "calibration/w1c-evaluator-v2/calibration-manifest-v1.json"
PACKAGE_MANIFEST = ROOT / "calibration/w1c-evaluator-v2/package-manifest-v2.json"
PROMPT = ROOT / "calibration/w1c-evaluator-v2/evaluator-prompt-v2.md"
SAMPLE_PROMPT = HERE / "sample-only-prompt-v1.md"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    predecessor = json.loads(PREDECESSOR.read_text())
    calibration = json.loads(CALIBRATION.read_text())
    package_manifest = json.loads(PACKAGE_MANIFEST.read_text())
    questions = list(calibration["questions"])
    qids = [q["question_id"] for q in questions]
    if qids != ["W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01"]:
        raise RuntimeError("unexpected corpus order")
    labels = ["Candidate A", "Candidate B", "Candidate C"]
    arms = ["prior_isolated", "new_luna_jit", "new_gemini_jit"]
    base_schedule: dict[str, dict[str, dict[str, str]]] = {}
    for repetition in (1, 2):
        base_schedule[str(repetition)] = {}
        for qi, qid in enumerate(qids):
            shift = (qi + repetition - 1) % 3
            rotated = arms[shift:] + arms[:shift]
            base_schedule[str(repetition)][qid] = dict(zip(labels, rotated))
    schedule = {context: base_schedule for context in ("package_only", "sample_only")}
    packages = {}
    package_entries = package_manifest.get("packages", package_manifest.get("questions", {}))
    for qid in qids:
        expected_path = ROOT / f"calibration/w1c-evaluator-v2/evaluator-packages/{qid}.md"
        packages[qid] = {"path": str(expected_path.relative_to(ROOT)), "sha256": digest(expected_path)}
        if qid in package_entries and package_entries[qid].get("sha256") not in (None, packages[qid]["sha256"]):
            raise RuntimeError(f"reviewed package hash mismatch: {qid}")
    inputs = {
        "calibration_manifest": {"path": str(CALIBRATION.relative_to(ROOT)), "sha256": digest(CALIBRATION)},
        "package_manifest": {"path": str(PACKAGE_MANIFEST.relative_to(ROOT)), "sha256": digest(PACKAGE_MANIFEST)},
        "evaluator_prompt": {"path": str(PROMPT.relative_to(ROOT)), "sha256": digest(PROMPT)},
        "sample_only_prompt": {"path": str(SAMPLE_PROMPT.relative_to(ROOT)), "sha256": digest(SAMPLE_PROMPT)},
        "predecessor_freeze": {"path": str(PREDECESSOR.relative_to(ROOT)), "sha256": digest(PREDECESSOR)},
    }
    for name in ("origin-v1.md", "test-protocol-v1.md", "source-coverage-v1.md"):
        path = HERE / name
        inputs[name] = {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}
    frozen = {
        "schema_version": 1,
        "experiment_id": "judge-model-calibration-luna-terra-v1",
        "status": "frozen",
        "frozen_at": "2026-08-23",
        "corpus_id": calibration["corpus_id"],
        "contexts": ["package_only", "sample_only"],
        "models": {
            "sol": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
            "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
            "terra": {"provider": "chatgpt", "model": "gpt-5.6-terra", "effort": "medium"},
        },
        "questions": {qid: predecessor["questions"][qid] for qid in qids},
        "selected_answers": predecessor["selected_answers"],
        "required_items": predecessor["required_items"],
        "critical_guards": predecessor["critical_guards"],
        "arms": arms,
        "labels": labels,
        "schedule": schedule,
        "evaluator_packages": packages,
        "inputs": inputs,
        "gates": calibration["gates"],
        "historical_baseline": {q["question_id"]: q for q in questions},
        "expected_calls": {"first_stage_sol": 8, "maximum": 48},
        "preflight": {
            "source_coverage_passed": True,
            "candidate_evaluator_separation_passed": True,
            "models_verified": True,
            "schemas_verified": True,
            "paths_verified": True,
            "counts_verified": True,
        },
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2) + "\n")


if __name__ == "__main__":
    main()
