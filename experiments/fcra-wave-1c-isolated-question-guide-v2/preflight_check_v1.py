"""Fail-closed checks for the full clean isolated-guide rerun."""
from __future__ import annotations

import importlib.util
import inspect
import json
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/fcra-wave-1c-question-specific-verifier-guide-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")

spec = importlib.util.spec_from_file_location("clean_runner", HERE / "run_clean_v1.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load clean runner")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
base = runner.base


def read_record(item: Mapping[str, Any]) -> str:
    return base.read_record(item)


def assert_isolated(frozen: Mapping[str, Any], qid: str, messages: list[dict[str, str]], label: str) -> None:
    joined = "\n".join(item["content"] for item in messages).casefold()
    forbidden = json.loads(read_record(frozen["isolation_spec"]))[qid]
    for other in QUESTIONS:
        if other == qid:
            continue
        if other.casefold() in joined:
            raise RuntimeError(f"foreign question ID in {qid}:{label}: {other}")
        if frozen["questions"][other]["question"].casefold() in joined:
            raise RuntimeError(f"foreign exact question in {qid}:{label}: {other}")
    for phrase in forbidden:
        if phrase.casefold() in joined:
            raise RuntimeError(f"foreign fact in {qid}:{label}: {phrase}")


def check_schema(frozen: Mapping[str, Any], qid: str) -> None:
    schema = runner.judge_schema(frozen, qid)
    if schema.get("type") != "object" or set(schema.get("required", [])) != {"question_id", "candidates", "preference", "ranking", "comparison"}:
        raise RuntimeError(f"judge schema root mismatch: {qid}")
    candidates = schema["properties"]["candidates"]
    if set(candidates["properties"]) != {"Candidate A", "Candidate B"} or set(candidates["required"]) != {"Candidate A", "Candidate B"}:
        raise RuntimeError(f"judge schema candidate mismatch: {qid}")
    ranking = schema["properties"]["ranking"]
    if ranking.get("minItems") != 2 or ranking.get("maxItems") != 2:
        raise RuntimeError(f"judge schema ranking mismatch: {qid}")


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("manifest not frozen")
    if (HERE / "run-v1").exists() or (HERE / "candidate-manifest-luna-v1.jsonl").exists() or (HERE / "judge-manifest-luna-v1.jsonl").exists():
        raise RuntimeError("run outputs already exist")
    if frozen["candidate"] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate mismatch")
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge mismatch")
    expected = {"draft_successes": 5, "verifier_successes": 10, "revision_successes": 10, "candidate_successes": 25, "judge_successes": 5, "total_successes": 30}
    if frozen["expected_calls"] != expected or frozen["reused_candidate_outputs"]:
        raise RuntimeError("call count or reuse mismatch")
    if set(frozen["conditions"]) != {"control", "isolated"}:
        raise RuntimeError("condition mismatch")
    prior = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    if frozen["control_verifier"] != prior["control_verifier"] or frozen["prompts"] != prior["prompts"]:
        raise RuntimeError("prompt parity mismatch")
    label_counts = {condition: {"Candidate A": 0, "Candidate B": 0} for condition in frozen["conditions"]}
    for qid in QUESTIONS:
        source = read_record(frozen["packet_sources"][qid])
        packet = read_record(frozen["packets"][qid])
        correction = frozen["packet_corrections"][qid]
        if qid == "FCRA-AN-01":
            wrong = "# W1C-DENIAL — fcra analysis packet"
            right = "# FCRA-AN-01 — fcra analysis packet"
            if correction != {"line": 1, "old": wrong, "new": right}:
                raise RuntimeError("FCRA correction record mismatch")
            if not source.startswith(wrong + "\n") or not packet.startswith(right + "\n"):
                raise RuntimeError("FCRA heading correction mismatch")
            if source.splitlines()[1:] != packet.splitlines()[1:]:
                raise RuntimeError("FCRA operative text changed")
        elif correction is not None or source != packet:
            raise RuntimeError(f"unexpected packet change: {qid}")
        guide = read_record(frozen["guides"][qid])
        isolated = frozen["control_verifier"]["text"].rstrip() + "\n\nQUESTION-SCOPED VERIFIER GUIDE\n" + guide.rstrip() + "\n"
        if isolated != frozen["isolated_verifiers"][qid]["text"]:
            raise RuntimeError(f"non-guide verifier difference: {qid}")
        schedule = frozen["schedule"][qid]
        if set(schedule["arm_order"]) != {"control", "isolated"} or set(schedule["label_map"]) != {"Candidate A", "Candidate B"} or set(schedule["label_map"].values()) != {"control", "isolated"}:
            raise RuntimeError(f"schedule mismatch: {qid}")
        for label, condition in schedule["label_map"].items():
            label_counts[condition][label] += 1
        draft = runner.draft_messages(frozen, qid)
        control = runner.verifier_messages(frozen, qid, "control", "SAME-QUESTION DRAFT SENTINEL")
        treatment = runner.verifier_messages(frozen, qid, "isolated", "SAME-QUESTION DRAFT SENTINEL")
        revision = runner.revision_messages(frozen, qid, "SAME-QUESTION DRAFT SENTINEL", "SAME-QUESTION VERIFIER SENTINEL")
        judge = runner.judge_prompt(frozen, qid, schedule["label_map"], {"control": "SAME-QUESTION CONTROL SENTINEL", "isolated": "SAME-QUESTION ISOLATED SENTINEL"})
        for label, messages in (("draft", draft), ("control-verifier", control), ("isolated-verifier", treatment), ("revision", revision)):
            if len(messages) != 2 or [x["role"] for x in messages] != ["system", "user"]:
                raise RuntimeError(f"message shape mismatch: {qid}:{label}")
            assert_isolated(frozen, qid, messages, label)
        assert_isolated(frozen, qid, [{"role": "user", "content": judge}], "judge")
        check_schema(frozen, qid)
    if any(max(v.values()) - min(v.values()) > 1 for v in label_counts.values()):
        raise RuntimeError("label imbalance")
    if "model = base.build_model_client" not in inspect.getsource(runner.candidate_call):
        raise RuntimeError("candidate client is not created inside each logical call")
    json.loads(base.ANSWER_SCHEMA_PATH.read_text())
    print(json.dumps({"status": "PASS", "clean_packets": 5, "corrected_packet_lines": 1, "isolated_resolved_contexts": 25, "fresh_candidate_outputs": 25, "new_client_per_logical_call": True, "judge_processes": 5, "planned_calls": 30, "labels": label_counts}, indent=2))


if __name__ == "__main__":
    main()
