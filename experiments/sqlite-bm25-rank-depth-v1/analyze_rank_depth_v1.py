#!/usr/bin/env python3
"""Analyze frozen candidate rankings against the separate private qrels."""

from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
from statistics import mean
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
INPUTS = ROOT / "experiments/sqlite-law-level-retrieval-v1"
RAW_PATH = HERE / "raw-results-v1.json"
PARITY_PATH = HERE / "top10-parity-v1.json"
ANALYSIS_PATH = HERE / "analysis-v1.json"
QRELS_PATH = INPUTS / "private/qrels-v1.json"
DEPTHS = (10, 20, 50)
NAMED_SPLIT = {
    "W1C-DENIAL:RB-ADVERSE-CONTENT",
    "W1C-COUNTEROFFER:RBP-SCORE-CONTENT",
    "RB-02:RB-ADVERSE-CONTENT",
}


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


def coverage(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> float:
    intervals = [(item["start"], item["end"]) for item in candidates
                 if item["source_id"] == qrel["source_id"]]
    return interval_coverage(intervals, qrel["start"], qrel["end"]) / (qrel["end"] - qrel["start"])


def first_overlap(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> int | None:
    for item in candidates:
        if item["source_id"] == qrel["source_id"] and max(
            item["start"], qrel["start"]
        ) < min(item["end"], qrel["end"]):
            return item["rank"]
    return None


def first_satisfied(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> int | None:
    for index in range(1, len(candidates) + 1):
        if coverage(qrel, candidates[:index]) >= 0.8:
            return index
    return None


def miss_class(first_80_rank: int | None, first_overlap_rank: int | None,
               overlap_by_50: bool) -> str:
    if first_80_rank is not None and first_80_rank <= 50:
        return "rankable_late"
    if first_80_rank is not None:
        return "beyond_50"
    if overlap_by_50:
        return "partial_only"
    return "absent_from_pool"


def decide(misses: int, classes: dict[str, int], rankable_questions: int) -> dict[str, Any]:
    rankable = classes.get("rankable_late", 0)
    absent_partial = classes.get("absent_from_pool", 0) + classes.get("partial_only", 0)
    rankable_share = rankable / misses if misses else 0.0
    absent_partial_share = absent_partial / misses if misses else 0.0
    if misses and rankable_share >= 0.5 and rankable_questions >= 3:
        recommendation = "reranking"
    elif misses and absent_partial_share > 0.5:
        recommendation = "query_construction"
    else:
        recommendation = "mixed"
    return {"recommendation": recommendation, "top10_misses": misses,
            "rankable_late_count": rankable, "rankable_late_share": round(rankable_share, 6),
            "rankable_late_question_count": rankable_questions,
            "absent_or_partial_count": absent_partial,
            "absent_or_partial_share": round(absent_partial_share, 6)}


def detail(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> dict[str, Any]:
    first_overlap_rank = first_overlap(qrel, candidates)
    first_80_rank = first_satisfied(qrel, candidates)
    coverages = {str(depth): round(coverage(qrel, candidates[:depth]), 6) for depth in DEPTHS}
    coverages["full"] = round(coverage(qrel, candidates), 6)
    recovered = {key: value >= 0.8 for key, value in coverages.items()}
    missed_at_10 = not recovered["10"]
    classification = miss_class(first_80_rank, first_overlap_rank, coverages["50"] > 0) if missed_at_10 else None
    never_reason = None
    if not recovered["full"]:
        never_reason = ("no_returned_chunk_overlaps" if first_overlap_rank is None
                        else "fragments_overlap_but_never_reach_80_percent")
    return {"qrel_id": qrel["id"], "label": qrel["label"], "source_id": qrel["source_id"],
            "first_overlap_rank": first_overlap_rank, "first_80_percent_rank": first_80_rank,
            "coverage": coverages, "recovered": recovered, "top10_miss": missed_at_10,
            "miss_class": classification, "never_satisfied_reason": never_reason,
            "named_split_unit": qrel["id"] in NAMED_SPLIT}


def build_analysis() -> dict[str, Any]:
    parity = read_json(PARITY_PATH)
    if parity.get("status") != "pass" or not all(row["exact_match"] for row in parity.get("rows", [])):
        raise ValueError("FAILED SETUP: top-10 parity is not valid")
    raw = read_json(RAW_PATH)
    qrels = read_json(QRELS_PATH)
    cells = []
    all_details = []
    for cell in raw["cells"]:
        details = [detail(item, cell["candidates"]) for item in qrels["questions"][cell["question_id"]]]
        all_details.extend(details)
        recall = {str(depth): round(sum(d["recovered"][str(depth)] for d in details) / len(details), 6)
                  for depth in DEPTHS}
        recall["full"] = round(sum(d["recovered"]["full"] for d in details) / len(details), 6)
        cells.append({"question_id": cell["question_id"], "candidate_count": len(cell["candidates"]),
                      "qrel_count": len(details), "recall": recall, "qrel_details": details})
    total = len(all_details)
    aggregate_micro = {key: round(sum(d["recovered"][key] for d in all_details) / total, 6)
                       for key in ("10", "20", "50", "full")}
    aggregate_macro = {key: round(mean(cell["recall"][key] for cell in cells), 6)
                       for key in ("10", "20", "50", "full")}
    misses = [item for item in all_details if item["top10_miss"]]
    classes = Counter(item["miss_class"] for item in misses)
    rankable_questions = len({cell["question_id"] for cell in cells
                              if any(d["miss_class"] == "rankable_late" for d in cell["qrel_details"])})
    named = [item for item in all_details if item["named_split_unit"]]
    return {"schema_version": 1, "status": "complete",
            "integrity": {"top10_parity": True, "qrel_count": total,
                          "candidate_evaluator_separation": True},
            "cells": cells, "aggregate_micro_recall": aggregate_micro,
            "aggregate_macro_mean_recall": aggregate_macro,
            "top10_miss_classes": dict(sorted(classes.items())),
            "decision": decide(len(misses), classes, rankable_questions),
            "named_split_units": named}


def validate_analysis(path: Path = ANALYSIS_PATH) -> int:
    data = read_json(path)
    if not data.get("integrity", {}).get("top10_parity"):
        raise ValueError("parity missing")
    details = [item for cell in data.get("cells", []) for item in cell.get("qrel_details", [])]
    if len(details) != 47 or any(item["top10_miss"] and not item["miss_class"] for item in details):
        raise ValueError("qrel analysis incomplete")
    return len(details)


def main() -> None:
    if ANALYSIS_PATH.exists() and ANALYSIS_PATH.stat().st_size > 200:
        raise FileExistsError("analysis-v1.json already contains output")
    analysis = build_analysis()
    ANALYSIS_PATH.write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    validate_analysis()
    print(f"ANALYSIS PASS: 47 qrels; recommend {analysis['decision']['recommendation']}")


if __name__ == "__main__":
    main()
