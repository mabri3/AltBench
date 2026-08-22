"""Fail-closed no-call checks for the JIT version 2 account comparison."""
from __future__ import annotations

import hashlib
import inspect
import json
from pathlib import Path

from altbench.jit_branch_map import BranchMapFact, BranchMapInput, BranchMapSource, MAP_VERSION, branch_map_schema, render_branch_map_input
import run_comparison_v1 as runner

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("manifest not frozen")
    if any(path.exists() for path in (HERE / "run-v1", HERE / "candidate-manifest-luna-v1.jsonl", HERE / "judge-manifest-sol-v1.jsonl")):
        raise RuntimeError("run output path exists")
    expected_start = {
        "src/altbench/jit_branch_map.py": "96f63edeba13fa5fbfb02a21b578aff40535d064ad85dcdff63df3a0a36ec34a",
        "prompts/jit-branch-map.md": "3de44f96932072c8f57cd086856e9bb987167f1ba316b1a924fb640e045ee8d2",
        "experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json": "2efbdea96ac948753d10331fed27fe11060c1304ee0c8afcce4cbf761225ce29",
    }
    for path, expected in expected_start.items():
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"starting hash mismatch: {path}")
    if (HERE / "resolved-input-v1.json").read_bytes() != (ROOT / "experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json").read_bytes():
        raise RuntimeError("resolved input is not byte-identical")
    if frozen["candidate"] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"} or frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("model or effort mismatch")
    if frozen["expected_calls"] != {"luna_map_successes": 1, "luna_revision_successes": 1, "sol_judge_successes": 1, "total_successes": 3}:
        raise RuntimeError("call-count mismatch")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    for record in [frozen["packet"], *frozen["prompts"].values(), *frozen["stored"].values()]:
        runner.read_record(record)
    if json.loads((HERE / "branch-map-schema-v1.json").read_text()) != branch_map_schema() or MAP_VERSION != "jit_branch_map.v2":
        raise RuntimeError("version 2 schema mismatch")
    raw = json.loads((HERE / "resolved-input-v1.json").read_text())
    if raw["question"] != frozen["question"]["question"] or [x["text"] for x in raw["facts"]] != frozen["question"]["facts"]:
        raise RuntimeError("question or fact parity mismatch")
    request = BranchMapInput(raw["question"], tuple(BranchMapFact(**x) for x in raw["facts"]), tuple(BranchMapSource(**x) for x in raw["sources"]), raw["source_boundary"])
    map_prompt = runner.read_record(frozen["prompts"]["map"])
    forbidden = ("W1C-ACCOUNT", "FCRA", "Regulation B", "Regulation V", "1681", "permissible purpose", "60-day", "private checklist")
    if any(term.casefold() in map_prompt.casefold() for term in forbidden):
        raise RuntimeError("generic map prompt contains forbidden benchmark text")
    draft = runner.read_record(frozen["stored"]["draft"])
    map_messages = [{"role": "system", "content": map_prompt.strip()}, {"role": "user", "content": render_branch_map_input(request)}]
    revision_messages = runner.revision_messages(frozen, draft, "JIT MAP SENTINEL")
    candidate_text = "\n".join(x["content"] for x in map_messages + revision_messages)
    private = frozen["map_required_items"] + frozen["map_guards"] + frozen["answer_required_items"] + frozen["answer_guards"]
    if any(item in candidate_text for item in private) or "PRIVATE REQUIRED ITEMS" in candidate_text or "PRIVATE CRITICAL GUARDS" in candidate_text:
        raise RuntimeError("private review material leaked into candidate messages")
    required_source_text = (
        "30 days after taking adverse action on an existing account",
        "notification given to an applicant when adverse action is taken shall be in writing",
        "review or collection of an account of, the consumer",
        "to review an account to determine whether the consumer continues to meet the terms of the account",
        "in connection with a review of an account under section 1681b(a)(3)(F)(ii)",
        "based in whole or in part on any information contained in a consumer report",
        "increases the annual percentage rate",
        "key factors that adversely affected the consumer's credit score does not satisfy the ECOA requirement",
    )
    if any(text not in candidate_text for text in required_source_text):
        raise RuntimeError("required source text missing")
    from altbench.stages import STAGE_REGISTRY
    if "jit_branch_map" in STAGE_REGISTRY:
        raise RuntimeError("JIT component is default-registered")
    if frozen["judge_rubric"] != {"text": runner.JUDGE_RUBRIC, "sha256": runner.text_digest(runner.JUDGE_RUBRIC)}:
        raise RuntimeError("judge rubric mismatch")
    if set(frozen["schedule"]["label_map"]) != set(runner.LABELS) or set(frozen["schedule"]["label_map"].values()) != set(runner.CONDITIONS):
        raise RuntimeError("blind label map mismatch")
    schema = runner.judge_schema(frozen)
    if schema["properties"]["ranking"]["minItems"] != 4 or set(schema["properties"]["candidates"]["required"]) != set(runner.LABELS):
        raise RuntimeError("four-way judge schema mismatch")
    source = inspect.getsource(runner.run_map) + inspect.getsource(runner.run_revision)
    if source.count("build_model_client") != 2:
        raise RuntimeError("fresh-client-per-logical-call check failed")
    print(json.dumps({"status": "PASS", "starting_hashes": True, "input_byte_identical": True, "models_exact": True, "planned_luna_successes": 2, "planned_sol_successes": 1, "schema_v2": True, "prompt_generic": True, "private_checks_hidden": True, "source_coverage": True, "component_disabled_by_default": True, "output_paths_absent": True, "comparators_exact": True, "four_way_blind_map_frozen": True}, indent=2))


if __name__ == "__main__":
    main()
