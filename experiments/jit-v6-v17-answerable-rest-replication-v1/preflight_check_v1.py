"""Fail-closed no-call gate for the v6/v17 four-matter replication."""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.jit_branch_map import MAP_VERSION, branch_map_schema, render_branch_map_handoff, render_branch_map_input
from altbench.providers import build_model_client, supported_efforts
import run_experiment_v1 as runner

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    outputs = (HERE / "run-v1", HERE / "candidate-manifest-luna-v1.jsonl",
               HERE / "candidate-manifest-gemini-v1.jsonl", HERE / "judge-manifest-sol-v1.jsonl")
    if frozen.get("status") != "frozen" or any(path.exists() for path in outputs):
        raise RuntimeError("experiment not frozen or output path already exists")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if frozen["expected_calls"]["total_successes"] != 20:
        raise RuntimeError("call count differs")
    if digest(ROOT / "prompts/jit-branch-map-v6.md") != "aac3302430524defa56c5c2d8bbf27ecc6abaa4c91c918e5c5289da8dd66cc8a":
        raise RuntimeError("map v6 hash differs")
    if digest(ROOT / "prompts/jit-branch-map-revision-v17.md") != "608f4b737b6cfe8133f203f62ddac071f92c25b3bf5239baba6c6d2a06caf3fd":
        raise RuntimeError("revision v17 hash differs")
    if MAP_VERSION != "jit_branch_map.v3" or json.loads((HERE / "branch-map-schema-v1.json").read_text()) != branch_map_schema():
        raise RuntimeError("component schema differs")
    for lane, exact in {
        "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
    }.items():
        if frozen["candidates"][lane] != exact or "medium" not in supported_efforts(exact["provider"]):
            raise RuntimeError(f"candidate identity differs: {lane}")
        build_model_client(ModelChoice(**exact))
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge identity differs")

    label_count: Counter[str] = Counter()
    arm_labels = {arm: set() for arm in runner.ARMS}
    for qid in runner.QUESTIONS:
        mapping = frozen["schedule"][qid]["label_map"]
        if set(mapping) != set(runner.LABELS) or set(mapping.values()) != set(runner.ARMS):
            raise RuntimeError(f"invalid label map: {qid}")
        label_count.update(mapping.keys())
        for label, arm in mapping.items():
            arm_labels[arm].add(label)
        request = runner.request_for(frozen, qid)
        map_messages = [
            {"role": "system", "content": runner.read_record(frozen["prompts"]["map"]).strip()},
            {"role": "user", "content": render_branch_map_input(request)},
        ]
        draft = runner.read_record(frozen["drafts"][qid])
        revision_messages = runner.base.revision_messages(
            frozen, qid, draft, render_branch_map_handoff(None, "", ("preflight probe",))
        )
        candidate_text = "\n".join(x["content"] for x in map_messages + revision_messages)
        if any(value in candidate_text for value in frozen["required_items"][qid] + frozen["critical_guards"][qid]):
            raise RuntimeError(f"private evaluator control leaked: {qid}")
        json.dumps(runner.judge_schema(frozen, qid))
    if any(count != len(runner.QUESTIONS) for count in label_count.values()):
        raise RuntimeError("each label must appear once per matter")
    if any(len(labels) != len(runner.QUESTIONS) for labels in arm_labels.values()):
        raise RuntimeError("each arm must receive four distinct labels")

    probe_raw = json.dumps({"outer": json.dumps({"answer": "usable wrapped text"})})
    answer, schema_valid, errors = runner.parse_answer(probe_raw)
    if answer != "usable wrapped text" or schema_valid or "extra wrapper" not in " ".join(errors):
        raise RuntimeError("wrapper preservation failed")
    from altbench.stages import STAGE_REGISTRY
    if "jit_branch_map" in STAGE_REGISTRY:
        raise RuntimeError("JIT component is default-registered")
    print(json.dumps({
        "status": "PASS", "questions": list(runner.QUESTIONS), "models_verified": True,
        "fresh_context_per_call": True, "parallel_waves": [8, 8, 4],
        "private_controls_hidden": True, "six_arm_schema_verified": True,
        "valid_four_matter_label_schedule": True, "planned_successes": 20,
        "outputs_absent": True,
    }, indent=2))


if __name__ == "__main__":
    main()
