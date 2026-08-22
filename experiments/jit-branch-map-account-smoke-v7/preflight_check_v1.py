"""No-call gate for the version 7 frozen-map revision."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import run_revision_v1 as runner

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen" or any((HERE / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "sol-score-v1")):
        raise RuntimeError("not frozen or output exists")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if frozen["expected_calls"] != {"luna_map_successes": 0, "luna_revision_successes": 1, "sol_score_successes": 1, "total_successes": 2}:
        raise RuntimeError("call count differs")
    map_value = json.loads((ROOT / frozen["stored"]["map"]["path"]).read_text())
    branch_text = json.dumps(map_value)
    if not all(item in branch_text for item in ("A24", "A25", "That fits the supplied account-review purpose branch.")):
        raise RuntimeError("frozen map lacks affirmative permissible-purpose branch")
    prompt = runner.base.base.read_record(frozen["prompts"]["revision"])
    for required in ("complete review checklist", "every map issue and branch", "do not silently weaken a supported conclusion"):
        if required not in prompt:
            raise RuntimeError(f"revision v3 missing {required}")
    draft = runner.base.base.read_record(frozen["stored"]["draft"])
    messages = runner.base.revision_messages(frozen, draft, json.dumps(map_value, indent=2))
    joined = "\n".join(item["content"] for item in messages)
    private = frozen["answer_required_items"] + frozen["answer_guards"]
    if any(item in joined for item in private):
        raise RuntimeError("private evaluation material leaked")
    if "EXACT JIT BRANCH MAP" not in joined:
        raise RuntimeError("map handoff absent")
    print(json.dumps({"status": "PASS", "prompt_v3_only_change": True, "exact_v6_map": True, "affirmative_a25_present": True, "private_checks_hidden": True, "planned_luna_successes": 1, "planned_sol_successes": 1, "outputs_absent": True}, indent=2))


if __name__ == "__main__":
    main()
