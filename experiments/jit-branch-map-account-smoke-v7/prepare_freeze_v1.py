"""Freeze the version 7 prompt-only revision rerun."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V6 = ROOT / "experiments/jit-branch-map-account-smoke-v6"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    old = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if old.get("status") == "frozen" or any((HERE / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "sol-score-v1")):
        raise RuntimeError("freeze or output exists")
    prior = json.loads((V6 / "freeze-manifest-v1.json").read_text())
    map_path = V6 / "run-v1/luna/W1C-ACCOUNT/map/attempt-1/branch-map.json"
    revision = ROOT / "prompts/jit-branch-map-revision-v3.md"
    paths = [
        revision, map_path, ROOT / "src/altbench/jit_branch_map.py",
        HERE / "origin-v1.md", HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        HERE / "prepare_freeze_v1.py", HERE / "preflight_check_v1.py", HERE / "run_revision_v1.py", HERE / "score_final_v1.py",
        ROOT / prior["prompts"]["core"]["path"], ROOT / prior["prompts"]["answer_schema"]["path"], ROOT / prior["packet"]["path"],
        ROOT / prior["stored"]["draft"]["path"], ROOT / "experiments/jit-branch-map-account-smoke-v6/run_jit_v1.py",
    ]
    manifest = {
        "schema_version": 1, "experiment_id": HERE.name, "status": "frozen", "frozen_at": "2026-08-22",
        "candidate": prior["candidate"], "judge": prior["judge"], "question": prior["question"], "packet": prior["packet"],
        "prompts": {"revision": record(revision), "core": prior["prompts"]["core"], "answer_schema": prior["prompts"]["answer_schema"]},
        "stored": {"draft": prior["stored"]["draft"], "map": record(map_path), "map_artifact_dir": str(map_path.parent.relative_to(ROOT)), "v6_final": record(V6 / "run-v1/luna/W1C-ACCOUNT/exact/jit/revision/attempt-1/answer.md")},
        "answer_required_items": prior["answer_required_items"], "answer_guards": prior["answer_guards"],
        "expected_calls": {"luna_map_successes": 0, "luna_revision_successes": 1, "sol_score_successes": 1, "total_successes": 2},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
        "exclusions": ["new_map", "comparators", "other_answers", "other_questions", "other_models", "repetitions", "application_change", "default_change", "commit", "push", "deployment"]
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "FROZEN", "revision_prompt_sha256": manifest["prompts"]["revision"]["sha256"], "map_sha256": manifest["stored"]["map"]["sha256"], "planned_successes": 2}, indent=2))


if __name__ == "__main__":
    main()

