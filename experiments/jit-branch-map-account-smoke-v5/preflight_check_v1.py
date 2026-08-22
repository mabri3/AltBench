"""Fail-closed gate for the JIT revision v2 rerun."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from altbench.jit_branch_map import BranchMapFact, BranchMapInput, BranchMapSource, MAP_VERSION, branch_map_schema, render_branch_map_input
import run_jit_v1 as runner

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen" or any((HERE / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "sol-score-v1")):
        raise RuntimeError("not frozen or output exists")
    expected = {
        "src/altbench/jit_branch_map.py": "96f63edeba13fa5fbfb02a21b578aff40535d064ad85dcdff63df3a0a36ec34a",
        "prompts/jit-branch-map.md": "b9ff6460c2274f94503169a3e2bd007fc8aa1609892b9932ebeedccc250a031c",
        "prompts/jit-branch-map-revision-v2.md": "69a40bef7c78de9132df1cbef18cdd19df0e5ef5bf30b1d817eb738ba5f3a544",
        "experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json": "2efbdea96ac948753d10331fed27fe11060c1304ee0c8afcce4cbf761225ce29",
    }
    for path, value in expected.items():
        if digest(ROOT / path) != value:
            raise RuntimeError(f"starting hash mismatch: {path}")
    if (HERE / "resolved-input-v1.json").read_bytes() != (ROOT / "experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json").read_bytes():
        raise RuntimeError("input differs")
    if frozen["expected_calls"] != {"luna_map_successes": 1, "luna_revision_successes": 1, "sol_score_successes": 1, "total_successes": 3}:
        raise RuntimeError("call count differs")
    for relative, value in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != value:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if json.loads((HERE / "branch-map-schema-v1.json").read_text()) != branch_map_schema() or MAP_VERSION != "jit_branch_map.v2":
        raise RuntimeError("schema differs")
    raw = json.loads((HERE / "resolved-input-v1.json").read_text())
    request = BranchMapInput(raw["question"], tuple(BranchMapFact(**x) for x in raw["facts"]), tuple(BranchMapSource(**x) for x in raw["sources"]), raw["source_boundary"])
    draft = runner.base.read_record(frozen["stored"]["draft"])
    map_prompt = runner.base.read_record(frozen["prompts"]["map"])
    revision_prompt = runner.base.read_record(frozen["prompts"]["revision"])
    messages = [{"role": "system", "content": map_prompt.strip()}, {"role": "user", "content": render_branch_map_input(request)}]
    revision = runner.revision_messages(frozen, draft, "JIT MAP SENTINEL")
    joined = "\n".join(x["content"] for x in messages + revision)
    private = frozen["map_required_items"] + frozen["map_guards"] + frozen["answer_required_items"] + frozen["answer_guards"]
    if any(x in joined for x in private):
        raise RuntimeError("private material leaked")
    for required in ("JIT branch map", "every issue", "every branch", "answer_checks", "not authority", "complete final answer", "affects the analysis or recommendation"):
        if required not in revision_prompt:
            raise RuntimeError(f"revision contract missing {required}")
    if "material" in revision_prompt.casefold():
        raise RuntimeError("revision contract contains ambiguous importance test")
    if "EXACT JIT BRANCH MAP" not in revision[1]["content"] or "EXACT VERIFIER LEDGER" in revision[1]["content"]:
        raise RuntimeError("map handoff label mismatch")
    from altbench.stages import STAGE_REGISTRY
    if "jit_branch_map" in STAGE_REGISTRY:
        raise RuntimeError("component default-registered")
    print(json.dumps({"status": "PASS", "revision_v2_only": True, "input_exact": True, "schema_v2": True, "private_checks_hidden": True, "complete_map_contract": True, "ambiguous_importance_test_absent": True, "jit_map_label": True, "component_disabled": True, "planned_luna_successes": 2, "planned_sol_successes": 1, "outputs_absent": True}, indent=2))


if __name__ == "__main__":
    main()
