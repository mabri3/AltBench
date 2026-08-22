"""Freeze the two-call prompt-change JIT rerun."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil

from altbench.jit_branch_map import branch_map_schema

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1 = ROOT / "experiments/jit-branch-map-account-smoke-v1"
V2 = ROOT / "experiments/jit-branch-map-account-smoke-v2"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    old = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if old.get("status") == "frozen" or any((HERE / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl")):
        raise RuntimeError("freeze or run output already exists")
    input_path = HERE / "resolved-input-v1.json"
    schema_path = HERE / "branch-map-schema-v1.json"
    if input_path.exists() or schema_path.exists():
        raise RuntimeError("prepared input path exists")
    shutil.copyfile(V1 / "resolved-input-v1.json", input_path)
    schema_path.write_text(json.dumps(branch_map_schema(), indent=2) + "\n")
    prior = json.loads((V2 / "freeze-manifest-v1.json").read_text())
    paths = [
        ROOT / "src/altbench/jit_branch_map.py", ROOT / "prompts/jit-branch-map.md",
        input_path, schema_path, HERE / "origin-v1.md", HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md", HERE / "prepare_freeze_v1.py",
        HERE / "preflight_check_v1.py", HERE / "run_jit_v1.py",
        ROOT / prior["prompts"]["core"]["path"], ROOT / prior["prompts"]["revision"]["path"],
        ROOT / prior["prompts"]["answer_schema"]["path"], ROOT / prior["packet"]["path"],
        ROOT / "experiments/jit-branch-map-account-smoke-v2/run_comparison_v1.py",
    ]
    manifest = {
        "schema_version": 1, "experiment_id": HERE.name, "status": "frozen", "frozen_at": "2026-08-21",
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "question": prior["question"], "packet": prior["packet"],
        "prompts": {"map": record(ROOT / "prompts/jit-branch-map.md"), "core": prior["prompts"]["core"],
                    "revision": prior["prompts"]["revision"], "answer_schema": prior["prompts"]["answer_schema"]},
        "resolved_input": record(input_path), "map_schema": record(schema_path),
        "stored": {"draft": prior["stored"]["draft"]},
        "map_required_items": prior["map_required_items"], "map_guards": prior["map_guards"],
        "answer_required_items": prior["answer_required_items"], "answer_guards": prior["answer_guards"],
        "expected_calls": {"luna_map_successes": 1, "luna_revision_successes": 1, "sol_successes": 0, "total_successes": 2},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
        "exclusions": ["sol_judgment", "comparators", "other_questions", "other_models", "repetitions", "application_change", "default_change", "commit", "push", "deployment"]
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "FROZEN", "prompt_sha256": manifest["prompts"]["map"]["sha256"], "planned_successes": 2}, indent=2))


if __name__ == "__main__":
    main()
