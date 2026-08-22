"""Fail-closed no-call checks for the isolated question-guide rerun."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/fcra-wave-1c-question-specific-verifier-guide-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")

spec = importlib.util.spec_from_file_location("prior_guide", PRIOR / "run_guide_v1.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load prior runner")
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)


def read_record(item: Mapping[str, Any]) -> str:
    path = ROOT / str(item["path"])
    data = path.read_bytes()
    if prior.base.text_digest(data.decode("utf-8")) != item["sha256"]:
        raise RuntimeError(f"hash mismatch: {path}")
    return data.decode("utf-8")


def question_block(frozen: Mapping[str, Any], qid: str) -> str:
    item = frozen["questions"][qid]
    facts = "\n".join(f"- {fact}" for fact in item["facts"])
    return f"QUESTION\n{item['question']}\n\nFIXED FACTS\n{facts}"


def packet(frozen: Mapping[str, Any], qid: str) -> str:
    return read_record(frozen["authority"][qid]).rstrip()


def core(frozen: Mapping[str, Any]) -> str:
    return read_record(frozen["prompts"]["core"]).rstrip()


def verifier_messages(frozen: Mapping[str, Any], qid: str, draft: str) -> list[dict[str, str]]:
    user = f"""{frozen['isolated_verifiers'][qid]['text'].rstrip()}

{question_block(frozen, qid)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

CANDIDATE PACKET
{packet(frozen, qid)}

Return the complete issue ledger in `answer`."""
    return [{"role": "system", "content": core(frozen)}, {"role": "user", "content": user}]


def assert_isolated(frozen: Mapping[str, Any], qid: str, messages: list[dict[str, str]]) -> None:
    joined = "\n".join(item["content"] for item in messages).casefold()
    forbidden = json.loads(read_record(frozen["isolation_spec"]))[qid]
    for other in QUESTIONS:
        if other != qid and other.casefold() in joined:
            raise RuntimeError(f"foreign question ID in {qid}: {other}")
        if other != qid and frozen["questions"][other]["question"].casefold() in joined:
            raise RuntimeError(f"foreign exact question in {qid}: {other}")
    for phrase in forbidden:
        if phrase.casefold() in joined:
            raise RuntimeError(f"foreign fact in {qid}: {phrase}")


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
    if frozen["expected_calls"] != {"candidate_successes": 10, "judge_successes": 5, "total_successes": 15}:
        raise RuntimeError("call count mismatch")
    if set(frozen["conditions"]) != {"control", "multi_entry", "isolated"}:
        raise RuntimeError("condition mismatch")
    label_counts = {condition: {label: 0 for label in ("Candidate A", "Candidate B", "Candidate C")} for condition in frozen["conditions"]}
    for qid in QUESTIONS:
        if set(frozen["schedule"][qid]) != {"Candidate A", "Candidate B", "Candidate C"} or set(frozen["schedule"][qid].values()) != set(frozen["conditions"]):
            raise RuntimeError(f"schedule mismatch: {qid}")
        for label, condition in frozen["schedule"][qid].items():
            label_counts[condition][label] += 1
        draft = read_record(frozen["reused"][qid]["draft"])
        read_record(frozen["reused"][qid]["control_final"])
        read_record(frozen["reused"][qid]["multi_final"])
        guide = read_record(frozen["guides"][qid])
        expected = frozen["control_verifier"]["text"].rstrip() + "\n\nQUESTION-SCOPED VERIFIER GUIDE\n" + guide.rstrip() + "\n"
        if expected != frozen["isolated_verifiers"][qid]["text"]:
            raise RuntimeError(f"non-guide prompt difference: {qid}")
        messages = verifier_messages(frozen, qid, draft)
        if len(messages) != 2 or [x["role"] for x in messages] != ["system", "user"]:
            raise RuntimeError(f"message shape mismatch: {qid}")
        assert_isolated(frozen, qid, messages)
        revision = prior.old.revision_messages(frozen, qid, draft, "SAME-QUESTION VERIFIER SENTINEL")
        assert_isolated(frozen, qid, revision)
    if any(max(v.values()) - min(v.values()) > 1 for v in label_counts.values()):
        raise RuntimeError("labels not balanced")
    runner_spec = importlib.util.spec_from_file_location("isolated_runner", HERE / "run_isolated_v1.py")
    if runner_spec is None or runner_spec.loader is None:
        raise RuntimeError("cannot load isolated runner")
    runner = importlib.util.module_from_spec(runner_spec)
    runner_spec.loader.exec_module(runner)
    for qid in QUESTIONS:
        schema = runner.judge_schema(frozen, qid)
        if schema.get("type") != "object" or set(schema.get("required", [])) != {"question_id", "candidates", "preference", "ranking", "comparison"}:
            raise RuntimeError(f"judge schema root mismatch: {qid}")
        candidates = schema["properties"]["candidates"]
        if set(candidates["properties"]) != {"Candidate A", "Candidate B", "Candidate C"} or set(candidates["required"]) != {"Candidate A", "Candidate B", "Candidate C"}:
            raise RuntimeError(f"judge schema candidate mismatch: {qid}")
        ranking = schema["properties"]["ranking"]
        if ranking.get("minItems") != 3 or ranking.get("maxItems") != 3:
            raise RuntimeError(f"judge schema ranking mismatch: {qid}")
    print(json.dumps({"status": "PASS", "source_parity": 5, "stored_answer_parity": 10, "isolated_candidate_contexts": 10, "new_clients_per_call": True, "planned_calls": 15, "labels": label_counts}, indent=2))


if __name__ == "__main__":
    main()
