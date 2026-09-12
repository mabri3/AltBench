#!/usr/bin/env python3
from __future__ import annotations

from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = ["shared_start", "old_fork", "direct_revision", "gated_revision", "comparative_resolution"]
DIMS = [
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
]


def mean3(values: list[float]) -> float:
    value = sum(Decimal(str(item)) for item in values) / Decimal(len(values))
    return float(value.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP))


def profile(rows: list[dict], arm: str) -> dict:
    return {
        "aggregate": mean3([row["profiles"][arm]["aggregate"] for row in rows]),
        "dimensions": {
            dim: mean3([row["profiles"][arm]["dimensions"][dim]["score"] for row in rows])
            for dim in DIMS
        },
        "guard_breaches": sum(
            item["status"] == "breached"
            for row in rows
            for item in row["profiles"][arm]["critical_guards"]
        ),
        "material_errors": sum(len(row["profiles"][arm]["material_legal_errors"]) for row in rows),
    }


def transitions(rows: list[dict], left: str, right: str, field: str) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for row in rows:
        before = {item["id"]: item["status"] for item in row["profiles"][left][field]}
        after = {item["id"]: item["status"] for item in row["profiles"][right][field]}
        for item_id, status in before.items():
            counts[f"{status}->{after[item_id]}"] += 1
    return dict(sorted(counts.items()))


def contrast(rows: list[dict], left: str, right: str) -> dict:
    deltas = [row["profiles"][left]["aggregate"] - row["profiles"][right]["aggregate"] for row in rows]
    return {
        "contrast": f"{left}_minus_{right}",
        "mean_delta": mean3(deltas),
        "wins": sum(delta > 0 for delta in deltas),
        "losses": sum(delta < 0 for delta in deltas),
        "ties": sum(delta == 0 for delta in deltas),
        "range": [min(deltas), max(deltas)],
    }


def main() -> None:
    judge_rows = [
        json.loads(line)
        for line in (HERE / "judge-manifest-sol-v1.jsonl").read_text().splitlines()
        if line.strip()
    ]
    candidate_all = [
        json.loads(line)
        for line in (HERE / "candidate-manifest-v1.jsonl").read_text().splitlines()
        if line.strip()
    ]
    candidate_rows = [row for row in candidate_all if row["status"] == "complete"]
    lanes = sorted({row["lane"] for row in judge_rows})
    lane_profiles = {
        lane: {
            arm: profile([row for row in judge_rows if row["lane"] == lane], arm)
            for arm in ARMS
        }
        for lane in lanes
    }
    pooled = {arm: profile(judge_rows, arm) for arm in ARMS}

    candidate_freeze = json.loads((HERE / "candidate-freeze-v1.json").read_text())
    exact_direct = {}
    for lane in lanes:
        exact_direct[lane] = {}
        for qid, answers in candidate_freeze["answers"][lane].items():
            same = answers["comparative_resolution"]["sha256"] == answers["direct_revision"]["sha256"]
            exact_direct[lane][qid] = same
            if not same:
                raise RuntimeError(f"comparative final not direct answer: {lane}:{qid}")

    best_stored_deltas = []
    for row in judge_rows:
        best_stored = max(row["profiles"][arm]["aggregate"] for arm in ARMS if arm != "comparative_resolution")
        best_stored_deltas.append(row["profiles"]["comparative_resolution"]["aggregate"] - best_stored)

    successful_candidate_latency = 0.0
    for row in candidate_rows:
        if row["comparison_meta"]:
            successful_candidate_latency += row["comparison_meta"]["metrics"]["latency_ms"]
        if row["synthesis_meta"]:
            successful_candidate_latency += row["synthesis_meta"]["metrics"]["latency_ms"]
    judge_latency = sum(row["metrics"]["latency_ms"] for row in judge_rows)

    out = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "complete",
        "primary_result": "comparative_rule_collapsed_to_direct_revision_and_failed_terra_safety_case",
        "integrity": {
            "valid": True,
            "model_matter_cells": 8,
            "frozen_answers": 40,
            "successful_comparisons": 4,
            "evidence_invalid_comparison_attempts": 2,
            "syntheses": 0,
            "candidate_calls": 6,
            "judge_calls": 8,
            "judge_retries": 0,
            "replacements": 0,
            "exclusions": 0,
            "setup_corrections_before_calls": ["initial label schedule replaced by frozen Latin rotation"],
        },
        "quality_selection": {
            "pooled_rankings": sorted(
                ({"configuration": arm, **pooled[arm]} for arm in ARMS),
                key=lambda item: -item["aggregate"],
            ),
            "lane_profiles": lane_profiles,
            "observed_pooled_leader": "shared_start",
            "terra_leader": "shared_start",
            "luna_leader": "gated_revision",
            "consistent_leader": None,
        },
        "matter_results": {
            f"{row['lane']}:{row['question_id']}": {
                arm: row["profiles"][arm]["aggregate"] for arm in ARMS
            }
            for row in judge_rows
        },
        "comparative_dispositions": {
            f"{row['lane']}:{row['question_id']}": row["classification"]["disposition"]
            for row in candidate_rows
        },
        "comparative_exact_direct_hash": exact_direct,
        "contrasts": [
            contrast(judge_rows, "comparative_resolution", "old_fork"),
            contrast(judge_rows, "comparative_resolution", "shared_start"),
            contrast(judge_rows, "comparative_resolution", "gated_revision"),
            {
                "contrast": "comparative_resolution_minus_best_stored_per_cell",
                "mean_delta": mean3(best_stored_deltas),
                "wins": sum(delta > 0 for delta in best_stored_deltas),
                "losses": sum(delta < 0 for delta in best_stored_deltas),
                "ties": sum(delta == 0 for delta in best_stored_deltas),
                "range": [min(best_stored_deltas), max(best_stored_deltas)],
            },
        ],
        "adaptive_item_transitions": {
            arm: transitions(judge_rows, arm, "comparative_resolution", "required_items")
            for arm in ("shared_start", "old_fork", "gated_revision")
        },
        "adaptive_guard_transitions": {
            arm: transitions(judge_rows, arm, "comparative_resolution", "critical_guards")
            for arm in ("shared_start", "old_fork", "gated_revision")
        },
        "resource_use": {
            "candidate_calls": 6,
            "successful_candidate_latency_ms_sum": round(successful_candidate_latency, 3),
            "invalid_attempt_latency": "not reported by runner manifest",
            "judge_calls": 8,
            "judge_latency_ms_sum": round(judge_latency, 3),
            "reported_tokens": None,
            "reported_cost": None,
        },
        "hypothesis_disposition": [
            {
                "hypothesis": "whole-answer comparison retains Terra shared and uses Luna corrections",
                "status": "contradicted",
                "evidence": "Terra selected the known-wrong direct FC18-N2 answer; Luna selected direct in all three disputed cells.",
            },
            {
                "hypothesis": "four-outcome rule distinguishes genuine ambiguity or two flawed answers",
                "status": "contradicted",
                "evidence": "No both_supportable or neither_passes decision occurred; every dispute was alternative_wins.",
            },
            {
                "hypothesis": "revised rule improves on unconditional fork without new critical harm",
                "status": "contradicted",
                "evidence": "Pooled comparative beat old fork by 0.938 but repeated the Terra FC18-N2 critical guard breach and lost 22.3 points there.",
            },
        ],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
