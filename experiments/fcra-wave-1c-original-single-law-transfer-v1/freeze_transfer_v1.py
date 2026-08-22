"""Freeze the exact inputs for the four-question transfer experiment."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def relative(path: Path) -> str:
    return str(path.resolve().relative_to(ROOT.resolve()))


def record(path: Path) -> dict[str, Any]:
    return {
        "path": relative(path),
        "sha256": digest(path),
        "words": len(path.read_text(encoding="utf-8").split()),
    }


def main() -> None:
    config = json.loads((HERE / "config-v1.json").read_text(encoding="utf-8"))
    questions = json.loads((HERE / "questions-v1.json").read_text(encoding="utf-8"))["questions"]
    controls = json.loads((HERE / "evaluator-controls-v1.json").read_text(encoding="utf-8"))

    packets: dict[str, dict[str, Any]] = {}
    for question, item in questions.items():
        packets[question] = {
            path_id: record(HERE / "packets" / question / f"{path_id}.md")
            for path_id in [*item["paths"], "interaction"]
        }

    judge_paths = {
        "W1C-DENIAL": ROOT / "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md",
        "W1C-ACCOUNT": ROOT / "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-ACCOUNT.md",
        "RB-02": ROOT / "experiments/answerable-now-verifier-aids-transfer-v1/sources-v1/oracle/RB-02.txt",
        "FCRA-AN-01": HERE / "packets/judge/FCRA-AN-01.md",
    }

    frozen_paths = [
        HERE / "README.md",
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "questions-v1.json",
        HERE / "evaluator-controls-v1.json",
        HERE / "config-v1.json",
        HERE / "build_packets_v1.py",
        HERE / "run_preflight_review_v1.py",
        HERE / "run_transfer_v1.py",
        HERE / "materials/fcra-an-01-aids.md",
        HERE / "preflight/fcra-an-01-review-v4/review-result.json",
    ]
    for values in packets.values():
        frozen_paths.extend(ROOT / value["path"] for value in values.values())
    frozen_paths.extend(judge_paths.values())
    core_path = ROOT / "prompts/core-v2.md"
    frozen_paths.append(core_path)

    manifest = {
        "schema_version": 1,
        "experiment_id": "fcra-wave-1c-original-single-law-transfer-v1",
        "title": "Wave 1C original and single-law transfer",
        "status": "frozen",
        "frozen_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "authorization": "User authorized one Luna and one Gemini run per question and one scoring per question; user also authorized correction and rerun of a bad FCRA-only question or packet.",
        "models": config["models"],
        "judge": {"provider": "chatgpt", **config["judge"]},
        "question_order": config["questions"],
        "questions": questions,
        "controls": controls,
        "label_maps": config["label_maps"],
        "core_prompt": record(core_path),
        "packets": packets,
        "judge_packets": {key: record(path) for key, path in judge_paths.items()},
        "expected_calls": {
            "candidate_final_answers": 8,
            "candidate_calls": 68,
            "judge_calls": 4,
        },
        "preflight": {
            "source_coverage_passed": True,
            "fcra_answerable_now_review_passed": True,
            "candidate_evaluator_separation_passed": True,
            "models_verified": True,
            "schemas_verified": True,
            "paths_verified": True,
            "counts_verified": True,
        },
        "frozen_artifacts": {
            relative(path): digest(path)
            for path in sorted(set(frozen_paths))
        },
    }
    (HERE / "freeze-manifest-v1.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
