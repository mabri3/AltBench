#!/usr/bin/env python3
from __future__ import annotations

from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = ["shared_start", "old_fork", "direct_revision", "gated_revision", "one_shot_comparative", "cross_examination"]
DIMS = ["legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality"]


def mean3(values: list[float]) -> float:
    value = sum(Decimal(str(item)) for item in values) / Decimal(len(values))
    return float(value.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP))


def profile(rows: list[dict], arm: str) -> dict:
    return {
        "aggregate": mean3([row["profiles"][arm]["aggregate"] for row in rows]),
        "dimensions": {dim: mean3([row["profiles"][arm]["dimensions"][dim]["score"] for row in rows]) for dim in DIMS},
        "guard_breaches": sum(item["status"] == "breached" for row in rows for item in row["profiles"][arm]["critical_guards"]),
        "material_errors": sum(len(row["profiles"][arm]["material_legal_errors"]) for row in rows),
    }


def contrast(rows: list[dict], left: str, right: str) -> dict:
    deltas = [row["profiles"][left]["aggregate"] - row["profiles"][right]["aggregate"] for row in rows]
    return {"contrast": f"{left}_minus_{right}", "mean_delta": mean3(deltas), "wins": sum(x > 0 for x in deltas), "losses": sum(x < 0 for x in deltas), "ties": sum(x == 0 for x in deltas), "range": [min(deltas), max(deltas)]}


def transitions(rows: list[dict], left: str, right: str, field: str) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for row in rows:
        before = {item["id"]: item["status"] for item in row["profiles"][left][field]}
        after = {item["id"]: item["status"] for item in row["profiles"][right][field]}
        for item_id, status in before.items():
            counts[f"{status}->{after[item_id]}"] += 1
    return dict(sorted(counts.items()))


def main() -> None:
    judges = [json.loads(line) for line in (HERE / "judge-manifest-sol-v1.jsonl").read_text().splitlines() if line.strip()]
    all_candidates = [json.loads(line) for line in (HERE / "candidate-manifest-v1.jsonl").read_text().splitlines() if line.strip()]
    candidates = [row for row in all_candidates if row.get("status") == "complete"]
    lanes = sorted({row["lane"] for row in judges})
    pooled = {arm: profile(judges, arm) for arm in ARMS}
    lane_profiles = {lane: {arm: profile([row for row in judges if row["lane"] == lane], arm) for arm in ARMS} for lane in lanes}
    best_deltas = []
    for row in judges:
        best_stored = max(row["profiles"][arm]["aggregate"] for arm in ARMS if arm != "cross_examination")
        best_deltas.append(row["profiles"]["cross_examination"]["aggregate"] - best_stored)
    call_count = sum(len(row["calls"]) for row in candidates)
    candidate_latency = sum(call["metrics"]["latency_ms"] for row in candidates for call in row["calls"])
    judge_latency = sum(row["metrics"]["latency_ms"] for row in judges)
    error_attempts = [row for row in all_candidates if row.get("status") == "error"]
    output = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "complete",
        "integrity": {"valid": True, "model_matter_cells": 8, "frozen_answers": 48, "candidate_calls": call_count, "candidate_error_attempts": len(error_attempts), "judge_calls": len(judges), "replacements": 0, "exclusions": 0},
        "quality_selection": {
            "pooled_rankings": sorted(({"configuration": arm, **pooled[arm]} for arm in ARMS), key=lambda x: -x["aggregate"]),
            "lane_profiles": lane_profiles,
            "observed_pooled_leader": max(ARMS, key=lambda arm: pooled[arm]["aggregate"]),
            "lane_leaders": {lane: max(ARMS, key=lambda arm: lane_profiles[lane][arm]["aggregate"]) for lane in lanes},
        },
        "matter_results": {f"{row['lane']}:{row['question_id']}": {arm: row["profiles"][arm]["aggregate"] for arm in ARMS} for row in judges},
        "cross_examination_dispositions": {f"{row['lane']}:{row['question_id']}": {"disposition": row["classification"]["disposition"], "consensus_status": row["classification"]["consensus_status"], "selected_exact_arm": row["selected_exact_arm"], "field_repairs": len(row["field_repairs"]), "remaining_invalid_evidence_issue_ids": row["classification"].get("remaining_invalid_evidence_issue_ids", [])} for row in candidates},
        "contrasts": [
            contrast(judges, "cross_examination", "one_shot_comparative"),
            contrast(judges, "cross_examination", "shared_start"),
            contrast(judges, "cross_examination", "old_fork"),
            contrast(judges, "cross_examination", "gated_revision"),
            {"contrast": "cross_examination_minus_best_stored_per_cell", "mean_delta": mean3(best_deltas), "wins": sum(x > 0 for x in best_deltas), "losses": sum(x < 0 for x in best_deltas), "ties": sum(x == 0 for x in best_deltas), "range": [min(best_deltas), max(best_deltas)]},
        ],
        "item_transitions": {arm: transitions(judges, arm, "cross_examination", "required_items") for arm in ("shared_start", "one_shot_comparative", "gated_revision")},
        "guard_transitions": {arm: transitions(judges, arm, "cross_examination", "critical_guards") for arm in ("shared_start", "one_shot_comparative", "gated_revision")},
        "resource_use": {"candidate_calls": call_count, "candidate_error_attempts": len(error_attempts), "field_repairs_merged": sum(len(row["field_repairs"]) for row in candidates), "candidate_latency_ms_sum": round(candidate_latency, 3), "judge_calls": len(judges), "judge_latency_ms_sum": round(judge_latency, 3), "reported_tokens": None, "reported_cost": None},
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
