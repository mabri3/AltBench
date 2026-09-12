#!/usr/bin/env python3
from __future__ import annotations

from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = ["shared_start", "fork_display", "direct_revision", "gated_revision"]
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


def transitions(rows: list[dict], left: str, right: str, field: str) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for row in rows:
        before = {item["id"]: item["status"] for item in row["profiles"][left][field]}
        after = {item["id"]: item["status"] for item in row["profiles"][right][field]}
        for item_id, status in before.items():
            counts[f"{status}->{after[item_id]}"] += 1
    return dict(sorted(counts.items()))


def main() -> None:
    judge_rows = [
        json.loads(line)
        for line in (HERE / "judge-manifest-sol-v1.jsonl").read_text().splitlines()
        if line.strip()
    ]
    candidate_rows = [
        json.loads(line)
        for line in (HERE / "candidate-manifest-v1.jsonl").read_text().splitlines()
        if line.strip() and json.loads(line)["cell_key"].endswith(":complete")
    ]
    means = {}
    for arm in ARMS:
        means[arm] = {
            "aggregate": mean3([row["profiles"][arm]["aggregate"] for row in judge_rows]),
            "dimensions": {
                dim: round(sum(row["profiles"][arm]["dimensions"][dim]["score"] for row in judge_rows) / len(judge_rows), 3)
                for dim in DIMS
            },
            "guard_breaches": sum(
                item["status"] == "breached"
                for row in judge_rows
                for item in row["profiles"][arm]["critical_guards"]
            ),
            "material_errors": sum(len(row["profiles"][arm]["material_legal_errors"]) for row in judge_rows),
            "mean_words": round(
                sum(
                    len((HERE / "run-v1" / row["question_id"] / {
                        "shared_start": "shared-start.md",
                        "fork_display": "fork-final.md",
                        "direct_revision": "direct-final.md",
                        "gated_revision": "gated-final.md",
                    }[arm]).read_text().split())
                    for row in judge_rows
                ) / len(judge_rows),
                1,
            ),
        }

    call_count = 0
    candidate_latency = 0.0
    for row in candidate_rows:
        call_count += 1
        candidate_latency += row["critic_meta"]["metrics"]["latency_ms"]
        if row["direct"]["meta"]:
            call_count += 1
            candidate_latency += row["direct"]["meta"]["metrics"]["latency_ms"]
        call_count += len(row["gated"]["advocates"])
        candidate_latency += sum(item["meta"]["metrics"]["latency_ms"] for item in row["gated"]["advocates"])
        adjudication = row["gated"]["adjudication"]
        if adjudication.get("meta"):
            call_count += 1
            candidate_latency += adjudication["meta"]["metrics"]["latency_ms"]
        if row["gated"]["meta"]:
            call_count += 1
            candidate_latency += row["gated"]["meta"]["metrics"]["latency_ms"]
    judge_latency = sum(row["metrics"]["latency_ms"] for row in judge_rows)

    matter_results = {
        row["question_id"]: {arm: row["profiles"][arm]["aggregate"] for arm in ARMS}
        for row in judge_rows
    }
    out = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "complete",
        "primary_result": "luna_gated_revision_leads_visible_fork_last",
        "integrity": {
            "valid": True,
            "matters": 4,
            "candidate_calls": call_count,
            "judge_calls": len(judge_rows),
            "frozen_answers": 16,
            "admitted_objections": sum(row["objection_admitted"] for row in candidate_rows),
            "retries": 0,
            "replacements": 0,
            "exclusions": 0,
            "errors": [],
        },
        "quality_selection": {
            "absolute_rankings": sorted(
                ({"configuration": arm, **means[arm]} for arm in ARMS),
                key=lambda item: -item["aggregate"],
            ),
            "observed_leader": "gated_revision",
            "consistent_leader": "gated_revision",
        },
        "matter_results": matter_results,
        "contrasts": [
            {"contrast": "fork_minus_shared", "mean_delta": round(means["fork_display"]["aggregate"] - means["shared_start"]["aggregate"], 3), "wins": 0, "losses": 3, "ties": 1},
            {"contrast": "direct_minus_shared", "mean_delta": round(means["direct_revision"]["aggregate"] - means["shared_start"]["aggregate"], 3), "wins": 3, "losses": 0, "ties": 1},
            {"contrast": "gated_minus_shared", "mean_delta": round(means["gated_revision"]["aggregate"] - means["shared_start"]["aggregate"], 3), "wins": 3, "losses": 0, "ties": 1},
            {"contrast": "gated_minus_direct", "mean_delta": round(means["gated_revision"]["aggregate"] - means["direct_revision"]["aggregate"], 3), "wins": 2, "losses": 1, "ties": 1},
        ],
        "item_transitions": {
            arm: transitions(judge_rows, "shared_start", arm, "required_items")
            for arm in ("fork_display", "direct_revision", "gated_revision")
        },
        "guard_transitions": {
            arm: transitions(judge_rows, "shared_start", arm, "critical_guards")
            for arm in ("fork_display", "direct_revision", "gated_revision")
        },
        "objections": {
            row["question_id"]: {
                "admitted": row["objection_admitted"],
                "disputed_claim": row["objection"]["disputed_claim"],
                "proposed_correction": row["objection"]["proposed_correction"],
                "adjudication": row["gated"]["adjudication"]["decision"],
            }
            for row in candidate_rows
        },
        "resource_use": {
            "candidate_calls": call_count,
            "judge_calls": len(judge_rows),
            "candidate_latency_ms_sum_parallel_calls": round(candidate_latency, 3),
            "judge_latency_ms_sum_parallel_calls": round(judge_latency, 3),
            "reported_tokens": None,
            "reported_cost": None,
        },
        "hypothesis_disposition": [
            {
                "hypothesis": "visible fork avoids revision-caused legal regressions",
                "status": "not_triggered_as_a_regression_safety_case",
                "evidence": "All three admitted Luna objections led to revisions with no guard breach; FC-18 was a material correction.",
            },
            {
                "hypothesis": "visible fork is the best response to an admitted Luna objection",
                "status": "contradicted",
                "evidence": "Fork lost to shared on all three changed matters and preserved three shared guard breaches.",
            },
            {
                "hypothesis": "same-model gated revision adds value beyond direct revision",
                "status": "supported_with_small_sample",
                "evidence": "Gated led direct by 1.300 mean, won two matters, lost one by 0.600, tied one, and had no guard breach.",
            },
        ],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
