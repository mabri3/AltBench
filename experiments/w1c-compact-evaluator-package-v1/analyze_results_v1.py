"""Analyze agreement, repeatability, and resources for compact judging."""
from __future__ import annotations

from collections import defaultdict
import json
from pathlib import Path
from statistics import mean
from typing import Any, Iterable, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def latest(path: Path) -> dict[str, dict[str, Any]]:
    values: dict[str, dict[str, Any]] = {}
    for line in path.read_text().splitlines():
        if line.strip():
            value = json.loads(line)
            values[value["cell_key"]] = value
    return values


def item_states(record: Mapping[str, Any]) -> dict[tuple[str, int], str]:
    return {
        (arm, item["index"]): item["status"]
        for arm, profile in record["profiles"].items()
        for item in profile["required_items"]
    }


def guard_states(record: Mapping[str, Any]) -> dict[tuple[str, int], str]:
    return {
        (arm, guard["index"]): guard["status"]
        for arm, profile in record["profiles"].items()
        for guard in profile["critical_guards"]
    }


def agreement(left: Mapping[Any, Any], right: Mapping[Any, Any]) -> dict[str, Any]:
    keys = sorted(set(left) | set(right), key=str)
    matched = sum(left.get(key) == right.get(key) for key in keys)
    return {"matched": matched, "total": len(keys),
            "rate": round(matched / len(keys), 6) if keys else None}


def rank_pair_agreement(left: list[str], right: list[str]) -> float:
    arms = sorted(set(left) | set(right))
    left_pos = {arm: index for index, arm in enumerate(left)}
    right_pos = {arm: index for index, arm in enumerate(right)}
    pairs = 0
    matched = 0
    for index, first in enumerate(arms):
        for second in arms[index + 1:]:
            pairs += 1
            matched += ((left_pos[first] < left_pos[second]) ==
                        (right_pos[first] < right_pos[second]))
    return round(matched / pairs, 6) if pairs else 1.0


def combine_states(records: Iterable[Mapping[str, Any]], fn: Any) -> dict[tuple[str, str, int], str]:
    output: dict[tuple[str, str, int], str] = {}
    for record in records:
        for (arm, index), status in fn(record).items():
            output[(record["question"], arm, index)] = status
    return output


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    rows = latest(HERE / "judge-manifest-sol-v1.jsonl")
    complete = {key: value for key, value in rows.items() if value.get("status") == "complete"}
    if len(complete) != frozen["expected_calls"]["judge"]:
        raise RuntimeError(f"expected 24 complete judgments, found {len(complete)}")

    by_cell = {
        (row["condition"], int(row["repetition"]), row["question"]): row
        for row in complete.values()
    }
    pairwise: dict[str, Any] = {}
    for condition in ("compact_key", "compact_reference"):
        pairwise[condition] = {}
        for repetition in (1, 2):
            full_records = [by_cell[("full_authority", repetition, qid)] for qid in frozen["questions"]]
            treatment_records = [by_cell[(condition, repetition, qid)] for qid in frozen["questions"]]
            item = agreement(combine_states(full_records, item_states), combine_states(treatment_records, item_states))
            guard = agreement(combine_states(full_records, guard_states), combine_states(treatment_records, guard_states))
            winner_matches = sum(
                by_cell[("full_authority", repetition, qid)]["preference"] ==
                by_cell[(condition, repetition, qid)]["preference"]
                for qid in frozen["questions"]
            )
            rank_rates = [
                rank_pair_agreement(
                    by_cell[("full_authority", repetition, qid)]["ranking"],
                    by_cell[(condition, repetition, qid)]["ranking"],
                ) for qid in frozen["questions"]
            ]
            pairwise[condition][str(repetition)] = {
                "required_item_agreement": item,
                "guard_agreement": guard,
                "winner_agreement": {"matched": winner_matches, "total": 4,
                    "rate": round(winner_matches / 4, 6)},
                "mean_pairwise_rank_agreement": round(mean(rank_rates), 6),
                "rank_agreement_by_matter": dict(zip(frozen["questions"], rank_rates, strict=True)),
            }

    repeatability: dict[str, Any] = {}
    for condition in frozen["conditions"]:
        first = [by_cell[(condition, 1, qid)] for qid in frozen["questions"]]
        second = [by_cell[(condition, 2, qid)] for qid in frozen["questions"]]
        winner_matches = sum(
            by_cell[(condition, 1, qid)]["preference"] == by_cell[(condition, 2, qid)]["preference"]
            for qid in frozen["questions"]
        )
        rank_rates = [rank_pair_agreement(
            by_cell[(condition, 1, qid)]["ranking"],
            by_cell[(condition, 2, qid)]["ranking"],
        ) for qid in frozen["questions"]]
        dimension_deltas = []
        for qid in frozen["questions"]:
            for arm in frozen["arms"]:
                for dimension in WEIGHTS:
                    first_score = by_cell[(condition, 1, qid)]["profiles"][arm]["dimensions"][dimension]["score"]
                    second_score = by_cell[(condition, 2, qid)]["profiles"][arm]["dimensions"][dimension]["score"]
                    dimension_deltas.append(abs(float(first_score) - float(second_score)))
        repeatability[condition] = {
            "required_item_agreement": agreement(combine_states(first, item_states), combine_states(second, item_states)),
            "guard_agreement": agreement(combine_states(first, guard_states), combine_states(second, guard_states)),
            "winner_agreement": {"matched": winner_matches, "total": 4,
                "rate": round(winner_matches / 4, 6)},
            "mean_pairwise_rank_agreement": round(mean(rank_rates), 6),
            "mean_absolute_dimension_score_change": round(mean(dimension_deltas), 6),
        }

    resources: dict[str, Any] = {}
    quality: dict[str, Any] = {}
    for condition in frozen["conditions"]:
        condition_rows = [row for row in complete.values() if row["condition"] == condition]
        chars = [int(row["prompt_characters"]) for row in condition_rows]
        latency = [float(row["latency_ms"]) for row in condition_rows]
        outputs = [int(row["output_characters"]) for row in condition_rows]
        reported = [row["reported_total_tokens"] for row in condition_rows if row.get("reported_total_tokens") is not None]
        resources[condition] = {
            "calls": len(condition_rows),
            "total_prompt_characters": sum(chars),
            "mean_prompt_characters": round(mean(chars), 3),
            "total_output_characters": sum(outputs),
            "mean_latency_ms": round(mean(latency), 3),
            "sum_latency_ms": round(sum(latency), 3),
            "reported_total_tokens_sum": sum(reported) if reported else None,
            "reported_token_cells": len(reported),
        }
        profiles = [profile for row in condition_rows for profile in row["profiles"].values()]
        quality[condition] = {
            "mean_aggregate": round(mean(float(profile["aggregate"]) for profile in profiles), 6),
            "dimensions": {
                dimension: round(mean(float(profile["dimensions"][dimension]["score"]) for profile in profiles), 6)
                for dimension in WEIGHTS
            },
            "preferences": {
                f"r{repetition}:{qid}": by_cell[(condition, repetition, qid)]["preference"]
                for repetition in (1, 2) for qid in frozen["questions"]
            },
        }

    full_mean = resources["full_authority"]["mean_prompt_characters"]
    for condition in ("compact_key", "compact_reference"):
        resources[condition]["prompt_character_reduction_vs_full"] = round(
            1 - resources[condition]["mean_prompt_characters"] / full_mean, 6
        )

    analysis = {
        "schema_version": 1,
        "status": "complete_pending_manual_adjudication",
        "counts": {"complete_judgments": len(complete), "answers_per_condition": 12},
        "pairwise_against_full_authority": pairwise,
        "within_condition_repeatability": repeatability,
        "absolute_quality_descriptions": quality,
        "resources": resources,
        "technical_failures": [value for value in rows.values() if value.get("status") == "technical_exhausted"],
        "notes": [
            "Full-authority judgments are controls, not legal ground truth.",
            "Manual source adjudication is required for material disagreements.",
            "Raw Sol score differences do not establish legal superiority.",
        ],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(analysis, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
