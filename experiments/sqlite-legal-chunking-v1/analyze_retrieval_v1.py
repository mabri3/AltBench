#!/usr/bin/env python3
"""Analyze frozen legal-chunking retrieval outputs against exact qrels."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from statistics import mean
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-law-level-retrieval-v1"
RAW_PATH = EXPERIMENT / "raw-results-v1.json"
ANALYSIS_PATH = EXPERIMENT / "analysis-v1.json"
QRELS_PATH = PRIOR / "private/qrels-v1.json"
CUTOFFS = (1, 3, 5, 10)
CHARACTER_BUDGET = 8_000
CONTROL = "C0-current-1800"
TREATMENTS = ("P1-legal-paragraph", "S1-legal-subparagraph")
NAMED_SPLIT = frozenset(
    {
        "W1C-DENIAL:RB-ADVERSE-CONTENT",
        "W1C-COUNTEROFFER:RBP-SCORE-CONTENT",
        "RB-02:RB-ADVERSE-CONTENT",
    }
)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def interval_coverage(intervals: Iterable[tuple[int, int]], start: int, end: int) -> int:
    clipped = sorted(
        (max(left, start), min(right, end))
        for left, right in intervals
        if max(left, start) < min(right, end)
    )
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
    selected: list[dict[str, Any]] = []
    for candidate in candidates:
        if remaining <= 0:
            break
        length = min(remaining, candidate["end"] - candidate["start"])
        item = dict(candidate)
        item["end"] = item["start"] + length
        item["text"] = item["text"][:length]
        selected.append(item)
        remaining -= length
    return selected


def coverage(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> float:
    intervals = [
        (candidate["start"], candidate["end"])
        for candidate in candidates
        if candidate["source_id"] == qrel["source_id"]
    ]
    return interval_coverage(intervals, qrel["start"], qrel["end"]) / (
        qrel["end"] - qrel["start"]
    )


def retrieved(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> bool:
    return coverage(qrel, candidates) >= 0.8


def relevant(candidate: dict[str, Any], qrels: list[dict[str, Any]]) -> bool:
    for qrel in qrels:
        if candidate["source_id"] != qrel["source_id"]:
            continue
        overlap = max(
            0,
            min(candidate["end"], qrel["end"])
            - max(candidate["start"], qrel["start"]),
        )
        if overlap >= min(200, (qrel["end"] - qrel["start"]) * 0.5):
            return True
    return False


def qrel_detail(qrel: dict[str, Any], candidates: list[dict[str, Any]]) -> dict[str, Any]:
    budgeted = budgeted_candidates(candidates)
    overlap_ranks = [
        index
        for index, candidate in enumerate(candidates, 1)
        if candidate["source_id"] == qrel["source_id"]
        and max(
            0,
            min(candidate["end"], qrel["end"])
            - max(candidate["start"], qrel["start"]),
        )
        > 0
    ]
    return {
        "qrel_id": qrel["id"],
        "source_id": qrel["source_id"],
        "start": qrel["start"],
        "end": qrel["end"],
        "coverage_within_8000": round(coverage(qrel, budgeted), 6),
        "recovered_within_8000": retrieved(qrel, budgeted),
        "coverage_at_10": round(coverage(qrel, candidates[:10]), 6),
        "recovered_at_10": retrieved(qrel, candidates[:10]),
        "overlap_ranks": overlap_ranks,
    }


def metric_cell(
    cell: dict[str, Any], qrels: list[dict[str, Any]], source_text: dict[str, str]
) -> dict[str, Any]:
    candidates = cell["candidates"]
    provenance_valid = all(
        candidate["text"]
        == source_text[candidate["source_id"]][candidate["start"] : candidate["end"]]
        and candidate["text_sha256"]
        == hashlib.sha256(candidate["text"].encode("utf-8")).hexdigest()
        for candidate in candidates
    )
    budgeted = budgeted_candidates(candidates)
    details = [qrel_detail(qrel, candidates) for qrel in qrels]
    hits = [item["qrel_id"] for item in details if item["recovered_within_8000"]]
    recalls: dict[str, float] = {}
    precisions: dict[str, float] = {}
    for cutoff in CUTOFFS:
        selected = candidates[:cutoff]
        recalls[str(cutoff)] = round(
            sum(retrieved(qrel, selected) for qrel in qrels) / len(qrels), 6
        )
        precisions[str(cutoff)] = (
            round(
                sum(relevant(candidate, qrels) for candidate in selected)
                / len(selected),
                6,
            )
            if selected
            else 0.0
        )
    relevant_rows = [candidate for candidate in candidates if relevant(candidate, qrels)]
    ranks = [index for index, candidate in enumerate(candidates, 1) if relevant(candidate, qrels)]
    return {
        "cell_id": cell["cell_id"],
        "question_id": cell["question_id"],
        "arm": cell["arm"],
        "qrel_count": len(qrels),
        "budget_retrieved_qrel_ids": hits,
        "required_authority_recall_at_8000_chars": round(len(hits) / len(qrels), 6),
        "recall_at_k": recalls,
        "precision_at_k": precisions,
        "mrr": round(1 / ranks[0], 6) if ranks else 0.0,
        "unrelated_chunk_rate": round(1 - len(relevant_rows) / len(candidates), 6)
        if candidates
        else 0.0,
        "distinct_relevant_source_count": len(
            {candidate["source_id"] for candidate in relevant_rows}
        ),
        "provenance_valid": provenance_valid,
        "returned_characters": cell["returned_characters"],
        "plugin_process_latency_ms": cell["plugin_process_latency_ms"],
        "elapsed_ms": cell["elapsed_ms"],
        "chunks_indexed": cell["chunks_indexed"],
        "qrel_details": details,
    }


def summarize_arm(arm: str, cells: list[dict[str, Any]]) -> dict[str, Any]:
    selected = [cell for cell in cells if cell["arm"] == arm]
    return {
        "arm": arm,
        "questions": len(selected),
        "mean_required_authority_recall_at_8000_chars": round(
            mean(cell["required_authority_recall_at_8000_chars"] for cell in selected), 6
        ),
        "mean_recall_at_k": {
            str(k): round(mean(cell["recall_at_k"][str(k)] for cell in selected), 6)
            for k in CUTOFFS
        },
        "mean_precision_at_k": {
            str(k): round(mean(cell["precision_at_k"][str(k)] for cell in selected), 6)
            for k in CUTOFFS
        },
        "mean_mrr": round(mean(cell["mrr"] for cell in selected), 6),
        "mean_unrelated_chunk_rate": round(
            mean(cell["unrelated_chunk_rate"] for cell in selected), 6
        ),
        "mean_returned_characters": round(mean(cell["returned_characters"] for cell in selected), 3),
        "total_plugin_process_latency_ms": round(
            sum(cell["plugin_process_latency_ms"] for cell in selected), 3
        ),
        "mean_chunks_indexed": round(mean(cell["chunks_indexed"] for cell in selected), 3),
        "all_provenance_valid": all(cell["provenance_valid"] for cell in selected),
    }


def build_contrast(
    treatment: str,
    control: str,
    cells: list[dict[str, Any]],
    summaries: dict[str, dict[str, Any]],
    question_order: list[str],
) -> dict[str, Any]:
    paired: list[dict[str, Any]] = []
    gains: list[str] = []
    losses: list[str] = []
    for question_id in question_order:
        t = next(cell for cell in cells if cell["question_id"] == question_id and cell["arm"] == treatment)
        c = next(cell for cell in cells if cell["question_id"] == question_id and cell["arm"] == control)
        t_hits = set(t["budget_retrieved_qrel_ids"])
        c_hits = set(c["budget_retrieved_qrel_ids"])
        gains.extend(sorted(t_hits - c_hits))
        losses.extend(sorted(c_hits - t_hits))
        paired.append(
            {
                "question_id": question_id,
                "recall_delta": round(
                    t["required_authority_recall_at_8000_chars"]
                    - c["required_authority_recall_at_8000_chars"],
                    6,
                ),
                "gained_qrels": sorted(t_hits - c_hits),
                "lost_qrels": sorted(c_hits - t_hits),
            }
        )
    mean_delta = round(
        summaries[treatment]["mean_required_authority_recall_at_8000_chars"]
        - summaries[control]["mean_required_authority_recall_at_8000_chars"],
        6,
    )
    broad = (
        mean_delta >= 0.10
        and sum(item["recall_delta"] > 0 for item in paired) >= 3
        and not any(item["recall_delta"] < 0 for item in paired)
        and any(item not in NAMED_SPLIT for item in gains)
    )
    secondary = (
        not broad
        and any(item in NAMED_SPLIT for item in gains)
        and not losses
        and bool(gains)
        and all(item in NAMED_SPLIT for item in gains)
    )
    return {
        "contrast": f"{treatment}-minus-{control}",
        "treatment": treatment,
        "control": control,
        "mean_recall_delta": mean_delta,
        "positive_cells": sum(item["recall_delta"] > 0 for item in paired),
        "negative_cells": sum(item["recall_delta"] < 0 for item in paired),
        "zero_cells": sum(item["recall_delta"] == 0 for item in paired),
        "gained_qrels": gains,
        "lost_qrels": losses,
        "named_split_gains": [item for item in gains if item in NAMED_SPLIT],
        "non_split_gains": [item for item in gains if item not in NAMED_SPLIT],
        "broad_material_improvement": broad,
        "secondary_chunking_problem": secondary,
        "paired": paired,
    }


def build_analysis() -> dict[str, Any]:
    raw = read_json(RAW_PATH)
    if raw.get("status") != "raw outputs frozen" or len(raw.get("cells", [])) != 12:
        raise ValueError("raw outputs are incomplete")
    qrels = read_json(QRELS_PATH)
    source_manifest = prior_json = read_json(PRIOR / "sources-v1.json")
    source_text = {
        item["id"]: (ROOT / item["path"]).read_text(encoding="utf-8")
        for item in source_manifest["sources"]
    }
    cells = [
        metric_cell(cell, qrels["questions"][cell["question_id"]], source_text)
        for cell in raw["cells"]
    ]
    schedule = read_json(EXPERIMENT / "schedule-v1.json")
    arm_summary = [summarize_arm(arm, cells) for arm in schedule["arms"]]
    summaries = {item["arm"]: item for item in arm_summary}
    contrasts = [
        build_contrast(treatment, CONTROL, cells, summaries, schedule["question_order"])
        for treatment in TREATMENTS
    ]
    ranking = sorted(
        arm_summary,
        key=lambda item: (
            -item["mean_required_authority_recall_at_8000_chars"],
            -item["mean_recall_at_k"]["10"],
            -item["mean_precision_at_k"]["10"],
            item["arm"],
        ),
    )
    structured_ranking = [item for item in ranking if item["arm"] in TREATMENTS]
    best = structured_ranking[0]["arm"]
    best_contrast = next(item for item in contrasts if item["treatment"] == best)
    if best_contrast["broad_material_improvement"]:
        decision = "broad material improvement"
    elif best_contrast["secondary_chunking_problem"]:
        decision = "secondary chunking problem"
    else:
        decision = "no useful chunking improvement"
    named_details = [
        {
            "qrel_id": qrel_id,
            "cells": [
                {
                    "arm": cell["arm"],
                    **next(item for item in cell["qrel_details"] if item["qrel_id"] == qrel_id),
                }
                for cell in cells
                if any(item["qrel_id"] == qrel_id for item in cell["qrel_details"])
            ],
        }
        for qrel_id in sorted(NAMED_SPLIT)
    ]
    return {
        "schema_version": 1,
        "experiment_id": "sqlite-legal-chunking-v1",
        "status": "complete",
        "primary_endpoint": "mean binary required-authority recall within first 8000 returned characters",
        "absolute_ranking": [item["arm"] for item in ranking],
        "observed_leader": ranking[0]["arm"],
        "best_structured_arm": best,
        "decision_outcome": decision,
        "arm_summary": arm_summary,
        "cells": cells,
        "contrasts": contrasts,
        "named_split_evaluations": named_details,
        "integrity": {
            "valid": len(cells) == 12 and all(cell["provenance_valid"] for cell in cells),
            "result_sets": len(cells),
            "candidates": sum(len(cell["qrel_details"]) * 0 for cell in cells)
            + sum(len(raw_cell["candidates"]) for raw_cell in raw["cells"]),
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
            raise ValueError("stored analysis differs from recomputation")
        print("CHECK PASS: stored analysis matches recomputation")
    else:
        ANALYSIS_PATH.write_text(
            json.dumps(built, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(
            f"ANALYSIS PASS: leader {built['observed_leader']}; "
            f"decision {built['decision_outcome']}"
        )


if __name__ == "__main__":
    main()
