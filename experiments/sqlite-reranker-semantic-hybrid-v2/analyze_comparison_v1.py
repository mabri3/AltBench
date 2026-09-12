#!/usr/bin/env python3
"""Analyze frozen comparison candidates against separate exact qrels."""

from __future__ import annotations

import json
from pathlib import Path
from statistics import mean
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RAW = HERE / "raw-results-v1.json"
ANALYSIS = HERE / "analysis-v1.json"
QRELS = ROOT / "experiments/sqlite-law-level-retrieval-v1/private/qrels-v1.json"
CHAR_BUDGET = 8_000
ARMS = ("C0-bm25", "R1-cross-encoder", "S1-semantic", "H1-rrf-hybrid")
TREATMENTS = ARMS[1:]
NAMED_SPLIT = {"W1C-DENIAL:RB-ADVERSE-CONTENT",
               "W1C-COUNTEROFFER:RBP-SCORE-CONTENT", "RB-02:RB-ADVERSE-CONTENT"}


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def interval_coverage(intervals: Iterable[tuple[int, int]], start: int, end: int) -> int:
    clipped = sorted((max(a, start), min(b, end)) for a, b in intervals
                     if max(a, start) < min(b, end))
    total, cursor = 0, start
    for left, right in clipped:
        if right <= cursor:
            continue
        left = max(left, cursor)
        total += right - left
        cursor = right
    return total


def budgeted_candidates(candidates: list[dict[str, Any]], budget: int = CHAR_BUDGET) -> list[dict[str, Any]]:
    selected = []
    remaining = budget
    for item in candidates:
        if remaining <= 0:
            break
        length = min(remaining, item["end"] - item["start"])
        selected.append({**item, "end": item["start"] + length, "text": item["text"][:length]})
        remaining -= length
    return selected


def coverage(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> float:
    intervals = [(item["start"], item["end"]) for item in candidates
                 if item["source_id"] == qrel["source_id"]]
    return interval_coverage(intervals, qrel["start"], qrel["end"]) / (qrel["end"] - qrel["start"])


def advances(mean_delta: float, question_deltas: list[float], non_split_gains: int) -> bool:
    return (mean_delta >= 0.10 and sum(value > 0 for value in question_deltas) >= 3
            and not any(value < 0 for value in question_deltas) and non_split_gains >= 1)


def build_analysis() -> dict[str, Any]:
    raw = read_json(RAW)
    qrels = read_json(QRELS)["questions"]
    if raw.get("cell_count") != 16:
        raise ValueError("16 frozen cells are required")
    cells = []
    for cell in raw["cells"]:
        items = qrels[cell["question_id"]]
        budgeted = budgeted_candidates(cell["candidates"])
        details = []
        for qrel in items:
            at10 = coverage(qrel, cell["candidates"])
            at8k = coverage(qrel, budgeted)
            details.append({"qrel_id": qrel["id"], "coverage_at_10": round(at10, 6),
                            "recovered_at_10": at10 >= 0.8,
                            "coverage_at_8000_chars": round(at8k, 6),
                            "recovered_at_8000_chars": at8k >= 0.8,
                            "named_split_unit": qrel["id"] in NAMED_SPLIT})
        cells.append({"question_id": cell["question_id"], "arm": cell["arm"],
                      "qrel_count": len(items),
                      "returned_characters": sum(item["end"] - item["start"] for item in cell["candidates"]),
                      "recall_at_10": round(sum(d["recovered_at_10"] for d in details) / len(details), 6),
                      "recall_at_8000_chars": round(sum(d["recovered_at_8000_chars"] for d in details) / len(details), 6),
                      "qrel_details": details})
    summaries = {}
    for arm in ARMS:
        selected = [cell for cell in cells if cell["arm"] == arm]
        summaries[arm] = {"arm": arm,
                          "mean_recall_at_10": round(mean(c["recall_at_10"] for c in selected), 6),
                          "mean_recall_at_8000_chars": round(mean(c["recall_at_8000_chars"] for c in selected), 6),
                          "mean_returned_characters": round(mean(c["returned_characters"] for c in selected), 3)}
    contrasts = {}
    for arm in TREATMENTS:
        paired, gains, losses = [], [], []
        for question_id in qrels:
            treatment = next(c for c in cells if c["arm"] == arm and c["question_id"] == question_id)
            control = next(c for c in cells if c["arm"] == "C0-bm25" and c["question_id"] == question_id)
            t_hits = {d["qrel_id"] for d in treatment["qrel_details"] if d["recovered_at_8000_chars"]}
            c_hits = {d["qrel_id"] for d in control["qrel_details"] if d["recovered_at_8000_chars"]}
            gains.extend(sorted(t_hits - c_hits)); losses.extend(sorted(c_hits - t_hits))
            paired.append({"question_id": question_id,
                           "recall_delta": round(treatment["recall_at_8000_chars"] - control["recall_at_8000_chars"], 6),
                           "gained_qrels": sorted(t_hits - c_hits), "lost_qrels": sorted(c_hits - t_hits)})
        mean_delta = round(summaries[arm]["mean_recall_at_8000_chars"] - summaries["C0-bm25"]["mean_recall_at_8000_chars"], 6)
        question_deltas = [row["recall_delta"] for row in paired]
        non_split_gains = sum(item not in NAMED_SPLIT for item in gains)
        contrasts[arm] = {"treatment": arm, "mean_recall_delta": mean_delta,
                          "positive_questions": sum(x > 0 for x in question_deltas),
                          "negative_questions": sum(x < 0 for x in question_deltas),
                          "equal_questions": sum(x == 0 for x in question_deltas),
                          "gained_qrels": gains, "lost_qrels": losses,
                          "non_split_gains": non_split_gains,
                          "broad_material_improvement": advances(mean_delta, question_deltas, non_split_gains),
                          "paired": paired}
    ranking = sorted(summaries.values(), key=lambda row: (-row["mean_recall_at_8000_chars"], -row["mean_recall_at_10"], ARMS.index(row["arm"])))
    leader = ranking[0]["arm"]
    named = [{"question_id": cell["question_id"], "arm": cell["arm"],
              "items": [d for d in cell["qrel_details"] if d["named_split_unit"]]}
             for cell in cells if any(d["named_split_unit"] for d in cell["qrel_details"])]
    return {"schema_version": 1, "status": "complete", "cell_count": len(cells),
            "qrel_cell_evaluations": sum(c["qrel_count"] for c in cells),
            "summaries": summaries, "absolute_ranking": ranking,
            "contrasts": contrasts, "named_split_units": named,
            "decision": {"observed_leader": leader,
                         "advances_to_answer_quality": leader in contrasts and contrasts[leader]["broad_material_improvement"]}}


def validate_analysis(path: Path = ANALYSIS) -> int:
    data = read_json(path)
    if data.get("status") != "complete" or data.get("cell_count") != 16:
        raise ValueError("analysis is incomplete")
    if data.get("qrel_cell_evaluations") != 188:
        raise ValueError("all 188 qrel-cell evaluations are required")
    return data["cell_count"]


def main() -> None:
    if ANALYSIS.exists():
        raise FileExistsError("analysis-v1.json already exists")
    value = build_analysis()
    ANALYSIS.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    validate_analysis()
    print(f"ANALYSIS PASS: observed leader {value['decision']['observed_leader']}")


if __name__ == "__main__":
    main()
