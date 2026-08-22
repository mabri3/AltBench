"""Freeze exact inputs for the JIT revision v2 rerun."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil

from altbench.jit_branch_map import branch_map_schema

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1 = ROOT / "experiments/jit-branch-map-account-smoke-v1"
V4 = ROOT / "experiments/jit-branch-map-account-smoke-v4"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    old = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if old.get("status") == "frozen" or any((HERE / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "sol-score-v1")):
        raise RuntimeError("freeze or output exists")
    input_path = HERE / "resolved-input-v1.json"
    schema_path = HERE / "branch-map-schema-v1.json"
    if input_path.exists() or schema_path.exists():
        raise RuntimeError("prepared input exists")
    shutil.copyfile(V1 / "resolved-input-v1.json", input_path)
    schema_path.write_text(json.dumps(branch_map_schema(), indent=2) + "\n")
    prior = json.loads((V4 / "freeze-manifest-v1.json").read_text())
    revision = ROOT / "prompts/jit-branch-map-revision-v2.md"
    paths = [
        ROOT / "src/altbench/jit_branch_map.py", ROOT / "prompts/jit-branch-map.md", revision,
        input_path, schema_path, HERE / "origin-v1.md", HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md", HERE / "prepare_freeze_v1.py",
        HERE / "preflight_check_v1.py", HERE / "run_jit_v1.py", HERE / "score_final_v1.py",
        ROOT / prior["prompts"]["core"]["path"], ROOT / prior["prompts"]["answer_schema"]["path"],
        ROOT / prior["packet"]["path"], ROOT / "experiments/jit-branch-map-account-smoke-v2/run_comparison_v1.py",
        ROOT / "experiments/jit-branch-map-account-smoke-v3/sol-score-v1/score_jit_v1.py",
    ]
    manifest = {
        "schema_version": 1, "experiment_id": HERE.name, "status": "frozen", "frozen_at": "2026-08-22",
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "question": prior["question"], "packet": prior["packet"],
        "prompts": {"map": prior["prompts"]["map"], "revision": record(revision), "core": prior["prompts"]["core"], "answer_schema": prior["prompts"]["answer_schema"]},
        "resolved_input": record(input_path), "map_schema": record(schema_path), "stored": {"draft": prior["stored"]["draft"]},
        "map_required_items": prior["map_required_items"], "map_guards": prior["map_guards"],
        "answer_required_items": prior["answer_required_items"], "answer_guards": prior["answer_guards"],
        "expected_calls": {"luna_map_successes": 1, "luna_revision_successes": 1, "sol_score_successes": 1, "total_successes": 3},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
        "exclusions": ["comparators", "other_answers", "other_questions", "other_models", "repetitions", "application_change", "default_change", "commit", "push", "deployment"]
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "FROZEN", "revision_prompt_sha256": manifest["prompts"]["revision"]["sha256"], "planned_successes": 3}, indent=2))


if __name__ == "__main__":
    main()

