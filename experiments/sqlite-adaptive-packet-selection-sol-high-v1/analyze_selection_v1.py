#!/usr/bin/env python3
"""Evaluate frozen B0, A1, L1, and H1 packets with exact private qrels."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-adaptive-packet-selection-v1"
QRELS = ROOT / "experiments/sqlite-law-level-retrieval-v1/private/qrels-v1.json"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
ARMS = ("B0", "A1", "L1", "H1")
SPLIT = {"W1C-DENIAL:RB-ADVERSE-CONTENT", "W1C-COUNTEROFFER:RBP-SCORE-CONTENT", "RB-02:RB-ADVERSE-CONTENT"}
STAGED = "RB-02:RB-STAGED-SYSTEM"


def load_prior_analyzer():
    path = PRIOR / "analyze_selection_v1.py"
    spec = importlib.util.spec_from_file_location("prior_packet_analyzer", path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


PA = load_prior_analyzer()
qcoverage = PA.qcoverage
relevant_characters = PA.relevant_characters
transition = PA.transition
metric_sum = PA.metric_sum


def main() -> None:
    output, review = HERE / "analysis-v1.json", HERE / "qrel-review-v1.json"
    if output.exists() or review.exists():
        raise FileExistsError("analysis output already exists")
    raw = json.loads((HERE / "raw-results-v1.json").read_text())
    qrels = json.loads(QRELS.read_text())["questions"]
    trace = json.loads((HERE / "model-trace-v1.json").read_text())
    cells, review_rows = [], []
    for raw_cell in raw["cells"]:
        qid, spans = raw_cell["question_id"], raw_cell["spans"]
        details = []
        for qrel in qrels[qid]:
            value = qcoverage(qrel, spans)
            row = {"qrel_id": qrel["id"], "label": qrel["label"], "coverage": round(value, 6), "recovered": value >= 0.8, "named_split": qrel["id"] in SPLIT, "staged_system": qrel["id"] == STAGED}
            details.append(row)
            review_rows.append({"question_id": qid, "arm": raw_cell["arm"], **row})
        relevant, total = relevant_characters(spans, qrels[qid]), raw_cell["packet_characters"]
        cells.append({"question_id": qid, "arm": raw_cell["arm"], "valid_packet": raw_cell["status"] == "valid_packet", "qrel_count": len(details), "recall": round(sum(r["recovered"] for r in details) / len(details), 6), "packet_characters": total, "relevant_characters": relevant, "span_precision": round(relevant / total, 6) if total else 0.0, "unrelated_text_rate": round(1 - relevant / total, 6) if total else 1.0, "source_diversity": len({span["source_id"] for span in spans}), "qrels": details})
    by_cell = {(row["question_id"], row["arm"]): row for row in cells}
    transitions = {}
    for before_arm in ("B0", "A1", "L1"):
        key = f"{before_arm}_to_H1"
        transitions[key] = []
        for qid in ORDER:
            before, after = by_cell[(qid, before_arm)], by_cell[(qid, "H1")]
            for left, right in zip(before["qrels"], after["qrels"], strict=True):
                transitions[key].append({"question_id": qid, "qrel_id": left["qrel_id"], "label": left["label"], "transition": transition(left["recovered"], right["recovered"]), "before_coverage": left["coverage"], "h1_coverage": right["coverage"], "named_split": left["named_split"], "staged_system": left["staged_system"]})
    summaries = {}
    for arm in ARMS:
        rows = [row for row in cells if row["arm"] == arm]
        summaries[arm] = {"mean_recall": round(mean(r["recall"] for r in rows), 6), "mean_precision": round(mean(r["span_precision"] for r in rows), 6), "mean_unrelated_text_rate": round(mean(r["unrelated_text_rate"] for r in rows), 6), "mean_packet_characters": round(mean(r["packet_characters"] for r in rows), 3)}
    paired = []
    for qid in ORDER:
        row = {"question_id": qid}
        for arm in ARMS:
            row[f"{arm}_recall"] = by_cell[(qid, arm)]["recall"]
        for arm in ("B0", "A1", "L1"):
            row[f"H1_minus_{arm}"] = round(row["H1_recall"] - row[f"{arm}_recall"], 6)
        paired.append(row)
    calls = [call for attempt in trace["attempts"] for call in attempt["calls"]]
    h1_cells = [row for row in cells if row["arm"] == "H1"]
    staged = next(row for row in transitions["A1_to_H1"] if row["qrel_id"] == STAGED)
    numeric_gate = all(row["H1_recall"] >= row["A1_recall"] for row in paired) and staged["h1_coverage"] >= 0.8 and summaries["H1"]["mean_recall"] > summaries["B0"]["mean_recall"] and all(row["valid_packet"] for row in h1_cells)
    best = max(row["mean_recall"] for row in summaries.values())
    leaders = [arm for arm in ARMS if summaries[arm]["mean_recall"] == best]
    result = {
        "schema_version": 1, "status": "complete numeric analysis; manual loss review pending", "cell_count": len(cells), "qrel_cell_evaluations": len(review_rows), "cells": cells, "summaries": summaries, "paired": paired, "transitions": transitions,
        "gains": {key: [r["qrel_id"] for r in rows if r["transition"] == "missed_to_recovered"] for key, rows in transitions.items()},
        "losses": {key: [r["qrel_id"] for r in rows if r["transition"] == "recovered_to_missed"] for key, rows in transitions.items()},
        "named_split_units": [r for r in transitions["A1_to_H1"] if r["named_split"]], "staged_system": staged,
        "resources": {"model_calls": len(calls), "attempts": len(trace["attempts"]), "call_latency_ms": round(sum(c["latency_ms"] for c in calls), 3), "session_latency_ms": round(sum(a["session_latency_ms"] for a in trace["attempts"]), 3), "reported_input_tokens": metric_sum(calls, ("input_tokens", "prompt_tokens")), "reported_output_tokens": metric_sum(calls, ("output_tokens", "completion_tokens")), "reported_total_tokens": metric_sum(calls, ("total_tokens",)), "reported_cost": metric_sum(calls, ("cost", "reported_cost")), "errors": [c["error"] for c in calls if c.get("error")]},
        "numeric_advancement_gate": numeric_gate, "manual_no_material_loss_gate": "pending", "observed_recall_leader": leaders,
    }
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    review.write_text(json.dumps({"schema_version": 1, "status": "complete qrel-cell review", "row_count": len(review_rows), "rows": review_rows}, indent=2, ensure_ascii=False) + "\n")
    print(f"ANALYSIS PASS: leader={','.join(leaders)} H1={summaries['H1']['mean_recall']:.6f}; {len(review_rows)} qrel-cell evaluations")


if __name__ == "__main__":
    main()
