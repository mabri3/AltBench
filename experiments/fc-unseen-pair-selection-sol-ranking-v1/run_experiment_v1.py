#!/usr/bin/env python3
from __future__ import annotations

import json
import time
from hashlib import sha256
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QUESTIONS = HERE / "input/questions.json"
PACKET_RESULTS = HERE / "packet-build-results-v1.json"
LUNA = {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}
SOL = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}


def digest(value: str | bytes) -> str:
    return sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def qblock(q: dict) -> str:
    return (
        f"QUESTION ID: {q['id']}\nQUESTION: {q['matter']}\n\nFIXED FACTS:\n"
        + "\n".join(f"- {x}" for x in q["fixed_facts"])
        + f"\n\nDECISION REQUESTED: {q['decision_requested']}"
    )


def call_json(model: dict, system: str, user: str, schema: dict, artifact: Path) -> tuple[dict, dict]:
    artifact.mkdir(parents=True, exist_ok=False)
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    (artifact / "messages.json").write_text(json.dumps(messages, ensure_ascii=False, indent=2) + "\n")
    started = time.monotonic()
    client = build_model_client(ModelChoice(**model))
    response = client.call(messages, schema=schema)
    raw = response.text or ""
    (artifact / "raw-output.txt").write_text(raw, encoding="utf-8")
    value = json.loads(raw)
    row = {"model": model, "latency_ms": round((time.monotonic() - started) * 1000, 3), "metrics": dict(response.metrics), "diagnostics": list(response.diagnostics)}
    return value, row


def main() -> None:
    questions = json.loads(QUESTIONS.read_text(encoding="utf-8"))["questions"]
    packets = json.loads(PACKET_RESULTS.read_text(encoding="utf-8"))
    packet_map = {row["question_id"]: ROOT / row["packet"] for row in packets if row["status"] == "complete"}
    if set(packet_map) != {q["id"] for q in questions}:
        raise RuntimeError("packet preflight failed")
    answer_system = (HERE / "core-prompt-v1.md").read_text().strip()
    answer_instruction = (HERE / "answer-prompt-v1.md").read_text().strip()
    selector_system = (HERE / "selector-prompt-v1.md").read_text().strip()
    judge_system = (HERE / "judge-prompt-v1.md").read_text().strip()
    answer_schema = json.loads((HERE / "answer-schema-v1.json").read_text())
    selector_schema = json.loads((HERE / "selector-schema-v1.json").read_text())
    judge_schema = json.loads((HERE / "judge-schema-v1.json").read_text())
    for p in (HERE / "run-v1").glob("*"):
        if p.is_dir():
            raise RuntimeError("run-v1 already contains output")
    load_playmaker_provider_env()
    root = HERE / "run-v1"
    answers: dict[str, dict[str, str]] = {}
    answer_rows = []
    # Fresh paired answers: one without the packet and one with the packet.
    for q in questions:
        qid = q["id"]
        answers[qid] = {}
        for arm in ("no_packet", "packet"):
            packet = "" if arm == "no_packet" else ("\n\nSUPPLIED FCRA PACKET\n" + packet_map[qid].read_text().strip())
            user = f"{answer_instruction}\n\n{qblock(q)}{packet}"
            value, meta = call_json(LUNA, answer_system, user, answer_schema, root / "luna" / qid / arm / "attempt-1")
            text = str(value["answer"]).strip()
            if not text:
                raise RuntimeError(f"empty answer {qid}:{arm}")
            (root / "luna" / qid / arm / "attempt-1" / "answer.md").write_text(text + "\n")
            answers[qid][arm] = text
            answer_rows.append({"question_id": qid, "arm": arm, "status": "answered", "answer_sha256": digest(text), "words": len(text.split()), **meta})

    # Balanced blind assignment: packet is first in 3 cells and second in 2.
    label_map = {"FC-01": {"Candidate A": "no_packet", "Candidate B": "packet"}, "FC-02": {"Candidate A": "packet", "Candidate B": "no_packet"}, "FC-03": {"Candidate A": "no_packet", "Candidate B": "packet"}, "FC-04": {"Candidate A": "packet", "Candidate B": "no_packet"}, "FC-05": {"Candidate A": "no_packet", "Candidate B": "packet"}}
    selector_rows, judge_rows = [], []
    selections, rankings = {}, {}
    for q in questions:
        qid = q["id"]
        labels = label_map[qid]
        candidate_text = "\n\n".join(f"{label}\n{answers[qid][arm]}" for label, arm in labels.items())
        packet = packet_map[qid].read_text().strip()
        selector_user = f"{qblock(q)}\n\nSUPPLIED FCRA PACKET\n{packet}\n\n{candidate_text}"
        selected, meta = call_json(LUNA, selector_system, selector_user, selector_schema, root / "selector" / qid / "attempt-1")
        label = selected["selected_label"]
        selections[qid] = label
        selector_rows.append({"question_id": qid, "selected_label": label, "selected_arm": labels[label], "reasoning": selected["reasoning"], **meta})
        judge_user = f"{qblock(q)}\n\nSUPPLIED FCRA AUTHORITY\n{packet}\n\n{candidate_text}"
        ranked, meta = call_json(SOL, judge_system, judge_user, judge_schema, root / "sol-medium-judge" / qid / "attempt-1")
        ranked_label = ranked["ranked_first"]
        rankings[qid] = ranked_label
        judge_rows.append({"question_id": qid, "ranked_first": ranked_label, "ranked_arm": labels[ranked_label], "profiles": ranked["profiles"], "comparison": ranked["comparison"], **meta})
    (HERE / "answer-results-v1.json").write_text(json.dumps(answer_rows, indent=2) + "\n")
    (HERE / "selector-results-v1.json").write_text(json.dumps(selector_rows, indent=2) + "\n")
    (HERE / "sol-ranking-results-v1.json").write_text(json.dumps(judge_rows, indent=2) + "\n")
    summary = []
    for q in questions:
        qid = q["id"]
        summary.append({"question_id": qid, "luna_selected": selections[qid], "sol_ranked_first": rankings[qid], "agreement": selections[qid] == rankings[qid], "selected_arm": label_map[qid][selections[qid]], "ranked_arm": label_map[qid][rankings[qid]]})
    (HERE / "comparison-v1.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"answers": len(answer_rows), "selectors": len(selector_rows), "judges": len(judge_rows), "summary": summary}, indent=2))


if __name__ == "__main__":
    main()
