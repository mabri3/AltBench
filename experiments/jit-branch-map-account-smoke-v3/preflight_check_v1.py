"""No-call gate for the prompt-change JIT-only rerun."""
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


def read_record(item: dict[str, str]) -> str:
    path = ROOT / item["path"]
    if digest(path) != item["sha256"]:
        raise RuntimeError(f"artifact changed: {path}")
    return path.read_text()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("manifest not frozen")
    if any((HERE / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "judge-manifest-sol-v1.jsonl")):
        raise RuntimeError("output path exists")
    expected = {
        "src/altbench/jit_branch_map.py": "96f63edeba13fa5fbfb02a21b578aff40535d064ad85dcdff63df3a0a36ec34a",
        "prompts/jit-branch-map.md": "b9ff6460c2274f94503169a3e2bd007fc8aa1609892b9932ebeedccc250a031c",
        "experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json": "2efbdea96ac948753d10331fed27fe11060c1304ee0c8afcce4cbf761225ce29",
    }
    for path, value in expected.items():
        if digest(ROOT / path) != value:
            raise RuntimeError(f"starting hash mismatch: {path}")
    if (HERE / "resolved-input-v1.json").read_bytes() != (ROOT / "experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json").read_bytes():
        raise RuntimeError("input is not byte-identical")
    if frozen["candidate"] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate mismatch")
    if frozen["expected_calls"] != {"luna_map_successes": 1, "luna_revision_successes": 1, "sol_successes": 0, "total_successes": 2}:
        raise RuntimeError("call-count mismatch")
    for relative, value in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != value:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if json.loads((HERE / "branch-map-schema-v1.json").read_text()) != branch_map_schema() or MAP_VERSION != "jit_branch_map.v2":
        raise RuntimeError("schema mismatch")
    raw = json.loads((HERE / "resolved-input-v1.json").read_text())
    request = BranchMapInput(raw["question"], tuple(BranchMapFact(**x) for x in raw["facts"]), tuple(BranchMapSource(**x) for x in raw["sources"]), raw["source_boundary"])
    prompt = read_record(frozen["prompts"]["map"])
    forbidden = ("W1C-ACCOUNT", "FCRA", "Regulation B", "Regulation V", "1681", "permissible purpose", "60-day", "private checklist")
    if any(term.casefold() in prompt.casefold() for term in forbidden):
        raise RuntimeError("prompt is benchmark-specific")
    draft = read_record(frozen["stored"]["draft"])
    messages = [{"role": "system", "content": prompt.strip()}, {"role": "user", "content": render_branch_map_input(request)}]
    messages += runner.base.revision_messages(frozen, draft, "JIT MAP SENTINEL")
    candidate_text = "\n".join(x["content"] for x in messages)
    private = frozen["map_required_items"] + frozen["map_guards"] + frozen["answer_required_items"] + frozen["answer_guards"]
    if any(item in candidate_text for item in private):
        raise RuntimeError("private review material leaked")
    required = ("30 days after taking adverse action on an existing account", "review or collection of an account of, the consumer", "to review an account to determine whether the consumer continues to meet the terms of the account", "increases the annual percentage rate")
    if any(text not in candidate_text for text in required):
        raise RuntimeError("source coverage missing")
    from altbench.stages import STAGE_REGISTRY
    if "jit_branch_map" in STAGE_REGISTRY:
        raise RuntimeError("component is default-registered")
    print(json.dumps({"status": "PASS", "prompt_change_only": True, "input_byte_identical": True, "schema_v2": True, "private_checks_hidden": True, "source_coverage": True, "component_disabled": True, "planned_luna_successes": 2, "planned_sol_successes": 0, "outputs_absent": True}, indent=2))


if __name__ == "__main__":
    main()
