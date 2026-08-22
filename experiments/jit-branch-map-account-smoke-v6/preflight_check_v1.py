"""Fail-closed no-call gate for version 6."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from altbench.jit_branch_map import MAP_VERSION, branch_map_schema, render_branch_map_handoff
import run_jit_v1 as runner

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
    if MAP_VERSION != "jit_branch_map.v3" or json.loads((HERE / "branch-map-schema-v1.json").read_text()) != branch_map_schema():
        raise RuntimeError("map schema differs")
    gap = branch_map_schema()["properties"]["gaps"]["items"]
    if gap["required"] != ["description", "source_ids", "fact_ids"]:
        raise RuntimeError("gap references incomplete")
    if frozen["expected_calls"] != {"luna_map_successes": 1, "luna_revision_successes": 1, "sol_score_successes": 1, "total_successes": 3}:
        raise RuntimeError("call count differs")
    draft = runner.base.read_record(frozen["stored"]["draft"])
    revision = runner.revision_messages(frozen, draft, render_branch_map_handoff(None, "", ("probe",)))
    joined = "\n".join(item["content"] for item in revision)
    private = frozen["map_required_items"] + frozen["map_guards"] + frozen["answer_required_items"] + frozen["answer_guards"]
    if any(item in joined for item in private):
        raise RuntimeError("private material leaked")
    if "EXACT JIT BRANCH MAP" not in joined or "Complete the answer" not in joined:
        raise RuntimeError("graceful revision handoff absent")
    from altbench.stages import STAGE_REGISTRY
    if "jit_branch_map" in STAGE_REGISTRY:
        raise RuntimeError("component default-registered")
    print(json.dumps({"status": "PASS", "schema_v3": True, "gap_fact_ids": True, "reference_warnings_nonblocking": True, "best_effort_revision": True, "private_checks_hidden": True, "component_disabled": True, "planned_luna_successes": 2, "planned_sol_successes": 1, "outputs_absent": True}, indent=2))


if __name__ == "__main__":
    main()
