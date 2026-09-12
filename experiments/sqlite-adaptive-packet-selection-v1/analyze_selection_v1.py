#!/usr/bin/env python3
"""Evaluate frozen B0, A1, and S1 packets with separate private qrels."""

from __future__ import annotations

import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RAW = HERE / "raw-results-v1.json"
TRACE = HERE / "model-trace-v1.json"
QRELS = ROOT / "experiments/sqlite-law-level-retrieval-v1/private/qrels-v1.json"
OUTPUT = HERE / "analysis-v1.json"
REVIEW = HERE / "qrel-review-v1.json"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
ARMS = ("B0", "A1", "S1")
SPLIT = {"W1C-DENIAL:RB-ADVERSE-CONTENT", "W1C-COUNTEROFFER:RBP-SCORE-CONTENT", "RB-02:RB-ADVERSE-CONTENT"}
STAGED = "RB-02:RB-STAGED-SYSTEM"


def read(path: Path) -> dict:
    return json.loads(path.read_text())


def union_length(spans: list[dict], start: int, end: int, source_id: str) -> int:
    clipped = sorted((max(span["start"], start), min(span["end"], end)) for span in spans
                     if span["source_id"] == source_id and max(span["start"], start) < min(span["end"], end))
    total = 0
    cursor = start
    for left, right in clipped:
        if right <= cursor:
            continue
        left = max(left, cursor)
        total += right - left
        cursor = right
    return total


def qcoverage(qrel: dict, spans: list[dict]) -> float:
    return union_length(spans, qrel["start"], qrel["end"], qrel["source_id"]) / (qrel["end"] - qrel["start"])


def relevant_characters(spans: list[dict], qrels: list[dict]) -> int:
    total = 0
    for span in spans:
        clipped = sorted((max(span["start"], qrel["start"]), min(span["end"], qrel["end"])) for qrel in qrels
                         if qrel["source_id"] == span["source_id"] and max(span["start"], qrel["start"]) < min(span["end"], qrel["end"]))
        cursor = span["start"]
        for left, right in clipped:
            if right <= cursor:
                continue
            left = max(left, cursor)
            total += right - left
            cursor = right
    return total


def transition(before: bool, after: bool) -> str:
    if before and after:
        return "recovered_to_recovered"
    if before:
        return "recovered_to_missed"
    if after:
        return "missed_to_recovered"
    return "missed_to_missed"


def metric_sum(calls: list[dict], names: tuple[str, ...]):
    values = []
    for call in calls:
        for name in names:
            value = (call.get("metrics") or {}).get(name)
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                values.append(value)
                break
    return sum(values) if values else None


def main() -> None:
    if OUTPUT.exists() or REVIEW.exists():
        raise FileExistsError("analysis output already exists")
    raw = read(RAW)
    qrels = read(QRELS)["questions"]
    trace = read(TRACE)
    cells = []
    review_rows = []
    for raw_cell in raw["cells"]:
        qid = raw_cell["question_id"]
        spans = raw_cell["spans"]
        details = []
        for qrel in qrels[qid]:
            value = qcoverage(qrel, spans)
            detail = {"qrel_id": qrel["id"], "label": qrel["label"], "coverage": round(value, 6),
                      "recovered": value >= 0.8, "named_split": qrel["id"] in SPLIT,
                      "staged_system": qrel["id"] == STAGED}
            details.append(detail)
            review_rows.append({"question_id": qid, "arm": raw_cell["arm"], **detail})
        relevant = relevant_characters(spans, qrels[qid])
        total = raw_cell["packet_characters"]
        cells.append({
            "question_id": qid,
            "arm": raw_cell["arm"],
            "valid_packet": raw_cell["status"] == "valid_packet",
            "qrel_count": len(details),
            "recall": round(sum(row["recovered"] for row in details) / len(details), 6),
            "packet_characters": total,
            "relevant_characters": relevant,
            "span_precision": round(relevant / total, 6) if total else 0.0,
            "unrelated_text_rate": round(1 - relevant / total, 6) if total else 1.0,
            "source_diversity": len({span["source_id"] for span in spans}),
            "qrels": details,
        })
    by_cell = {(cell["question_id"], cell["arm"]): cell for cell in cells}
    transitions = {"B0_to_S1": [], "A1_to_S1": []}
    for qid in ORDER:
        for before_arm, key in (("B0", "B0_to_S1"), ("A1", "A1_to_S1")):
            before = by_cell[(qid, before_arm)]
            after = by_cell[(qid, "S1")]
            for before_qrel, after_qrel in zip(before["qrels"], after["qrels"], strict=True):
                transitions[key].append({
                    "question_id": qid,
                    "qrel_id": before_qrel["qrel_id"],
                    "label": before_qrel["label"],
                    "transition": transition(before_qrel["recovered"], after_qrel["recovered"]),
                    "before_coverage": before_qrel["coverage"],
                    "s1_coverage": after_qrel["coverage"],
                    "named_split": before_qrel["named_split"],
                    "staged_system": before_qrel["staged_system"],
                })
    summaries = {}
    for arm in ARMS:
        arm_cells = [cell for cell in cells if cell["arm"] == arm]
        summaries[arm] = {
            "mean_recall": round(mean(cell["recall"] for cell in arm_cells), 6),
            "mean_precision": round(mean(cell["span_precision"] for cell in arm_cells), 6),
            "mean_unrelated_text_rate": round(mean(cell["unrelated_text_rate"] for cell in arm_cells), 6),
            "mean_packet_characters": round(mean(cell["packet_characters"] for cell in arm_cells), 3),
        }
    paired = []
    for qid in ORDER:
        row = {"question_id": qid}
        for arm in ARMS:
            row[f"{arm}_recall"] = by_cell[(qid, arm)]["recall"]
        row["S1_minus_B0"] = round(row["S1_recall"] - row["B0_recall"], 6)
        row["S1_minus_A1"] = round(row["S1_recall"] - row["A1_recall"], 6)
        paired.append(row)
    calls = [call for attempt in trace["attempts"] for call in attempt["calls"]]
    s1_cells = [cell for cell in cells if cell["arm"] == "S1"]
    a1_losses = [row for row in transitions["A1_to_S1"] if row["transition"] == "recovered_to_missed"]
    b0_losses = [row for row in transitions["B0_to_S1"] if row["transition"] == "recovered_to_missed"]
    staged = next(row for row in transitions["A1_to_S1"] if row["qrel_id"] == STAGED)
    numeric_gate = (
        all(row["S1_recall"] >= row["A1_recall"] for row in paired)
        and staged["s1_coverage"] >= 0.8
        and summaries["S1"]["mean_recall"] > summaries["B0"]["mean_recall"]
        and all(cell["valid_packet"] for cell in s1_cells)
    )
    leaders = [arm for arm in ARMS if summaries[arm]["mean_recall"] == max(summary["mean_recall"] for summary in summaries.values())]
    result = {
        "schema_version": 1,
        "status": "complete numeric analysis; manual loss review pending",
        "cell_count": len(cells),
        "qrel_cell_evaluations": len(review_rows),
        "cells": cells,
        "summaries": summaries,
        "paired": paired,
        "transitions": transitions,
        "gains": {key: [row["qrel_id"] for row in values if row["transition"] == "missed_to_recovered"] for key, values in transitions.items()},
        "losses": {"B0_to_S1": [row["qrel_id"] for row in b0_losses], "A1_to_S1": [row["qrel_id"] for row in a1_losses]},
        "named_split_units": [row for row in transitions["A1_to_S1"] if row["named_split"]],
        "staged_system": staged,
        "resources": {
            "model_calls": len(calls),
            "attempts": len(trace["attempts"]),
            "call_latency_ms": round(sum(call["latency_ms"] for call in calls), 3),
            "session_latency_ms": round(sum(attempt["session_latency_ms"] for attempt in trace["attempts"]), 3),
            "reported_input_tokens": metric_sum(calls, ("input_tokens", "prompt_tokens")),
            "reported_output_tokens": metric_sum(calls, ("output_tokens", "completion_tokens")),
            "reported_total_tokens": metric_sum(calls, ("total_tokens",)),
            "reported_cost": metric_sum(calls, ("cost", "reported_cost")),
            "errors": [call["error"] for call in calls if call.get("error")],
        },
        "numeric_advancement_gate": numeric_gate,
        "manual_no_material_loss_gate": "pending",
        "observed_recall_leader": leaders,
    }
    OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    REVIEW.write_text(json.dumps({
        "schema_version": 1,
        "status": "complete qrel-cell review",
        "row_count": len(review_rows),
        "rows": review_rows,
    }, indent=2, ensure_ascii=False) + "\n")
    print(f"ANALYSIS PASS: leader={','.join(leaders)} S1={summaries['S1']['mean_recall']:.6f}; {len(review_rows)} qrel-cell evaluations")


if __name__ == "__main__":
    main()
