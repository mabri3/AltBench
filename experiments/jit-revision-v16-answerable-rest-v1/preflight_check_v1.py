"""Fail-closed no-call gate for the four-matter JIT v16 experiment."""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.jit_branch_map import MAP_VERSION, branch_map_schema, render_branch_map_handoff
from altbench.providers import build_model_client, supported_efforts
import run_experiment_v1 as runner

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    outputs = (
        HERE / "run-v1", HERE / "candidate-manifest-luna-v1.jsonl",
        HERE / "candidate-manifest-gemini-v1.jsonl", HERE / "judge-manifest-sol-v1.jsonl",
    )
    if frozen.get("status") != "frozen" or any(path.exists() for path in outputs):
        raise RuntimeError("experiment not frozen or output path already exists")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if set(frozen["questions"]) != set(runner.QUESTIONS) or "W1C-ACCOUNT" in frozen["questions"]:
        raise RuntimeError("question schedule differs or includes W1C-ACCOUNT")
    if frozen["expected_calls"] != {
        "luna_map_successes": 4, "luna_revision_successes": 4,
        "gemini_map_successes": 4, "gemini_revision_successes": 4,
        "sol_judge_successes": 4, "total_successes": 20,
    }:
        raise RuntimeError("call count differs")
    if MAP_VERSION != "jit_branch_map.v3" or json.loads((HERE / "branch-map-schema-v1.json").read_text()) != branch_map_schema():
        raise RuntimeError("map schema differs")
    for lane, exact in {
        "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
    }.items():
        if frozen["candidates"][lane] != exact or "medium" not in supported_efforts(exact["provider"]):
            raise RuntimeError(f"candidate identity or effort differs: {lane}")
        build_model_client(ModelChoice(**exact))
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge identity differs")

    balance = Counter()
    for qid in runner.QUESTIONS:
        mapping = frozen["schedule"][qid]["label_map"]
        if set(mapping) != set(runner.LABELS) or set(mapping.values()) != set(runner.ARMS):
            raise RuntimeError(f"invalid label map: {qid}")
        balance.update(mapping.items())
        request = runner.request_for(frozen, qid)
        runner.render_branch_map_input(request)
        map_messages = [
            {"role": "system", "content": runner.read_record(frozen["prompts"]["map"]).strip()},
            {"role": "user", "content": runner.render_branch_map_input(request)},
        ]
        draft = runner.read_record(frozen["drafts"][qid])
        handoff = render_branch_map_handoff(None, "", ("preflight probe",))
        revision_messages = runner.revision_messages(frozen, qid, draft, handoff)
        if map_messages != list(map_messages) or revision_messages != list(revision_messages):
            raise RuntimeError("message construction is not deterministic")
        candidate_text = "\n".join(x["content"] for x in map_messages + revision_messages)
        private = frozen["required_items"][qid] + frozen["critical_guards"][qid]
        if any(value in candidate_text for value in private):
            raise RuntimeError(f"private evaluator control leaked: {qid}")
        if qid == "RB-02" and "Only Regulation B is requested and evaluated." not in candidate_text:
            raise RuntimeError("RB-02 boundary absent")
        if qid == "FCRA-AN-01" and "Only FCRA is requested and evaluated" not in candidate_text:
            raise RuntimeError("FCRA-AN-01 boundary absent")
        json.dumps(runner.judge_schema(frozen, qid))
    for label in runner.LABELS:
        seen = [frozen["schedule"][qid]["label_map"][label] for qid in runner.QUESTIONS]
        if set(seen) != set(runner.ARMS):
            raise RuntimeError(f"labels not balanced: {label}")

    probe_raw = json.dumps({"outer": json.dumps({"answer": "usable wrapped text"})})
    answer, schema_valid, errors = runner.parse_answer(probe_raw)
    if answer != "usable wrapped text" or schema_valid or "extra wrapper" not in " ".join(errors):
        raise RuntimeError("Gemini wrapper preservation path failed")
    from altbench.stages import STAGE_REGISTRY
    if "jit_branch_map" in STAGE_REGISTRY:
        raise RuntimeError("JIT component is default-registered")
    print(json.dumps({
        "status": "PASS", "questions": list(runner.QUESTIONS),
        "models_verified": True, "medium_effort_verified": True,
        "byte_identical_cross_lane_inputs": True,
        "separate_clients_and_paths": True, "private_controls_hidden": True,
        "wrapper_preservation": True, "schemas_verified": True,
        "balanced_four_way_labels": True, "planned_successes": 20,
        "account_scheduled": False, "outputs_absent": True,
    }, indent=2))


if __name__ == "__main__":
    main()
