#!/usr/bin/env python3
"""Analyze frozen retrieval outputs against private exact-span qrels."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from statistics import mean
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = Path(__file__).resolve().parent
RAW_PATH = EXPERIMENT / "raw-results-v1.json"
ANALYSIS_PATH = EXPERIMENT / "analysis-v1.json"
QRELS_PATH = EXPERIMENT / "private/qrels-v1.json"
CUTOFFS = (1, 3, 5, 10)
CHARACTER_BUDGET = 8_000


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def interval_coverage(intervals: Iterable[tuple[int, int]], start: int, end: int) -> int:
    clipped = sorted((max(left, start), min(right, end)) for left, right in intervals if max(left, start) < min(right, end))
    total = 0
    cursor = start
    for left, right in clipped:
        if right <= cursor:
            continue
        left = max(left, cursor)
        total += right - left
        cursor = right
    return total


def budgeted_candidates(candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    remaining = CHARACTER_BUDGET
    result: list[dict[str, Any]] = []
    for candidate in candidates:
        if remaining <= 0:
            break
        length = min(remaining, candidate["end"] - candidate["start"])
        item = dict(candidate)
        item["end"] = item["start"] + length
        item["text"] = item["text"][:length]
        result.append(item)
        remaining -= length
    return result


def retrieved(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> bool:
    intervals = [
        (candidate["start"], candidate["end"])
        for candidate in candidates
        if candidate["source_id"] == qrel["source_id"]
    ]
    covered = interval_coverage(intervals, qrel["start"], qrel["end"])
    return covered / (qrel["end"] - qrel["start"]) >= 0.8


def relevant(candidate: dict[str, Any], qrels: list[dict[str, Any]]) -> bool:
    for qrel in qrels:
        if candidate["source_id"] != qrel["source_id"]:
            continue
        overlap = max(0, min(candidate["end"], qrel["end"]) - max(candidate["start"], qrel["start"]))
        if overlap >= min(200, (qrel["end"] - qrel["start"]) * 0.5):
            return True
    return False


def metric_cell(cell: dict[str, Any], qrels: list[dict[str, Any]], source_text: dict[str, str]) -> dict[str, Any]:
    candidates = cell["candidates"]
    provenance_valid = all(
        candidate["text"] == source_text[candidate["source_id"]][candidate["start"] : candidate["end"]]
        and candidate["text_sha256"] == hashlib.sha256(candidate["text"].encode("utf-8")).hexdigest()
        for candidate in candidates
    )
    budgeted = budgeted_candidates(candidates)
    budget_hits = [qrel["id"] for qrel in qrels if retrieved(qrel, budgeted)]
    recalls: dict[str, float] = {}
    precisions: dict[str, float] = {}
    for cutoff in CUTOFFS:
        selected = candidates[:cutoff]
        recalls[str(cutoff)] = round(sum(retrieved(qrel, selected) for qrel in qrels) / len(qrels), 6)
        precisions[str(cutoff)] = round(sum(relevant(candidate, qrels) for candidate in selected) / len(selected), 6) if selected else 0.0
    ranks = [index for index, candidate in enumerate(candidates, 1) if relevant(candidate, qrels)]
    relevant_candidates = [candidate for candidate in candidates if relevant(candidate, qrels)]
    return {
        "cell_id": cell["cell_id"],
        "question_id": cell["question_id"],
        "arm": cell["arm"],
        "qrel_count": len(qrels),
        "budget_retrieved_qrel_ids": budget_hits,
        "required_authority_recall_at_8000_chars": round(len(budget_hits) / len(qrels), 6),
        "recall_at_k": recalls,
        "precision_at_k": precisions,
        "mrr": round(1 / ranks[0], 6) if ranks else 0.0,
        "unrelated_chunk_rate": round(1 - (len(relevant_candidates) / len(candidates)), 6) if candidates else 0.0,
        "distinct_relevant_source_count": len({candidate["source_id"] for candidate in relevant_candidates}),
        "provenance_valid": provenance_valid,
        "returned_characters": cell["returned_characters"],
        "plugin_process_latency_ms": cell["plugin_process_latency_ms"],
        "elapsed_ms": cell["elapsed_ms"],
        "chunks_indexed": cell["chunks_indexed"],
    }


def build_analysis() -> dict[str, Any]:
    raw = read_json(RAW_PATH)
    if raw.get("status") != "raw outputs frozen" or len(raw.get("cells", [])) != 12:
        raise ValueError("raw outputs are not frozen and complete")
    qrel_record = read_json(QRELS_PATH)
    source_manifest = read_json(EXPERIMENT / "sources-v1.json")
    source_text = {
        item["id"]: (ROOT / item["path"]).read_text(encoding="utf-8")
        for item in source_manifest["sources"]
    }
    cells = [
        metric_cell(cell, qrel_record["questions"][cell["question_id"]], source_text)
        for cell in raw["cells"]
    ]
    arms = read_json(EXPERIMENT / "schedule-v1.json")["arms"]
    arm_summary = []
    for arm in arms:
        selected = [cell for cell in cells if cell["arm"] == arm]
        arm_summary.append(
            {
                "arm": arm,
                "questions": len(selected),
                "mean_required_authority_recall_at_8000_chars": round(mean(cell["required_authority_recall_at_8000_chars"] for cell in selected), 6),
                "mean_recall_at_k": {str(k): round(mean(cell["recall_at_k"][str(k)] for cell in selected), 6) for k in CUTOFFS},
                "mean_precision_at_k": {str(k): round(mean(cell["precision_at_k"][str(k)] for cell in selected), 6) for k in CUTOFFS},
                "mean_mrr": round(mean(cell["mrr"] for cell in selected), 6),
                "mean_unrelated_chunk_rate": round(mean(cell["unrelated_chunk_rate"] for cell in selected), 6),
                "mean_distinct_relevant_source_count": round(mean(cell["distinct_relevant_source_count"] for cell in selected), 6),
                "mean_returned_characters": round(mean(cell["returned_characters"] for cell in selected), 3),
                "total_plugin_process_latency_ms": round(sum(cell["plugin_process_latency_ms"] or 0 for cell in selected), 3),
                "mean_chunks_indexed": round(mean(cell["chunks_indexed"] for cell in selected if cell["chunks_indexed"] is not None), 3) if any(cell["chunks_indexed"] is not None for cell in selected) else None,
                "all_provenance_valid": all(cell["provenance_valid"] for cell in selected),
            }
        )
    by_arm = {item["arm"]: item for item in arm_summary}
    contrasts = []
    for name, treatment, control in (
        ("S0-L0", "S0-sqlite-plugin-global", "L0-current-lexical-global"),
        ("S1-S0", "S1-sqlite-plugin-known-law", "S0-sqlite-plugin-global"),
    ):
        paired = []
        for question_id in read_json(EXPERIMENT / "schedule-v1.json")["question_order"]:
            t = next(cell for cell in cells if cell["question_id"] == question_id and cell["arm"] == treatment)
            c = next(cell for cell in cells if cell["question_id"] == question_id and cell["arm"] == control)
            paired.append({"question_id": question_id, "recall_delta": round(t["required_authority_recall_at_8000_chars"] - c["required_authority_recall_at_8000_chars"], 6)})
        contrasts.append(
            {
                "contrast": name,
                "treatment": treatment,
                "control": control,
                "mean_recall_delta": round(by_arm[treatment]["mean_required_authority_recall_at_8000_chars"] - by_arm[control]["mean_required_authority_recall_at_8000_chars"], 6),
                "positive_cells": sum(item["recall_delta"] > 0 for item in paired),
                "negative_cells": sum(item["recall_delta"] < 0 for item in paired),
                "zero_cells": sum(item["recall_delta"] == 0 for item in paired),
                "paired": paired,
            }
        )
    ranking = sorted(
        arm_summary,
        key=lambda item: (
            -item["mean_required_authority_recall_at_8000_chars"],
            -item["mean_recall_at_k"]["10"],
            -item["mean_precision_at_k"]["10"],
            item["arm"],
        ),
    )
    return {
        "schema_version": 1,
        "experiment_id": "sqlite-law-level-retrieval-v1",
        "status": "complete",
        "primary_endpoint": "mean binary required-authority-unit recall within first 8000 returned source characters",
        "absolute_ranking": [item["arm"] for item in ranking],
        "observed_leader": ranking[0]["arm"],
        "arm_summary": arm_summary,
        "cells": cells,
        "contrasts": contrasts,
        "integrity": {
            "valid": len(cells) == 12 and all(cell["provenance_valid"] for cell in cells),
            "result_sets": len(cells),
            "all_provenance_valid": all(cell["provenance_valid"] for cell in cells),
            "model_calls": 0,
            "network_calls": 0,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    built = build_analysis()
    if args.check:
        if not ANALYSIS_PATH.exists() or read_json(ANALYSIS_PATH) != built:
            raise ValueError("stored analysis differs from frozen recomputation")
        print("CHECK PASS: stored analysis matches frozen recomputation")
        return
    ANALYSIS_PATH.write_text(json.dumps(built, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"ANALYSIS PASS: {len(built['cells'])} cells; observed leader {built['observed_leader']}")


if __name__ == "__main__":
    main()
