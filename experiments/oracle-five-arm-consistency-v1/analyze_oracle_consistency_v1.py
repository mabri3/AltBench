"""Compute primary and triggered-judge quality rankings and consistency evidence."""

from __future__ import annotations

from collections import Counter, defaultdict
import json
from pathlib import Path
from statistics import mean, median, stdev
from typing import Any, Iterable, Mapping


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR_TRANSFER = REPO / "experiments/answerable-now-verifier-aids-transfer-v1"
PRIOR_FACTORIAL = REPO / "experiments/narrow-authority-verifier-aids-factorial-v1"
LANES = ("luna", "gemini")
QUESTIONS = tuple(f"RB-{number:02d}" for number in range(6, 11))
DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)
ARMS = ("V", "VR", "VC", "VP", "VALL")
CONDITIONS = tuple(f"oracle:{arm}" for arm in ARMS)


def records(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for item in records(path):
        result[item["cell_key"]] = item
    return result


def average(values: Iterable[float]) -> float:
    data = list(values)
    return round(mean(data), 3) if data else 0.0


def profile_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    aggregate = average(row["aggregate"] for row in rows)
    return {
        "n": len(rows),
        "aggregate": aggregate,
        "headroom": round(100 - aggregate, 3),
        "dimensions": {
            name: average(row["dimensions"][name]["score"] for row in rows)
            for name in DIMENSIONS
        },
    }


def ranking(profiles: Mapping[str, dict[str, Any]]) -> list[dict[str, Any]]:
    ordered = sorted(profiles, key=lambda key: (-profiles[key]["aggregate"], key))
    return [
        {"rank": index, "configuration": key, **profiles[key]}
        for index, key in enumerate(ordered, 1)
    ]


def contrast(pairs: list[tuple[float, float]]) -> dict[str, Any]:
    deltas = [left - right for left, right in pairs]
    deviation = stdev(deltas) if len(deltas) > 1 else 0.0
    standard_error = deviation / (len(deltas) ** 0.5) if deltas else 0.0
    critical = 2.262 if len(deltas) == 10 else 1.96
    center = mean(deltas) if deltas else 0.0
    return {
        "n": len(deltas),
        "mean_delta": round(center, 3),
        "positive": sum(value > 0 for value in deltas),
        "negative": sum(value < 0 for value in deltas),
        "ties": sum(value == 0 for value in deltas),
        "minimum": round(min(deltas), 3) if deltas else None,
        "maximum": round(max(deltas), 3) if deltas else None,
        "sample_sd": round(deviation, 3),
        "effect_size_dz": round(center / deviation, 3) if deviation else None,
        "ci95": [
            round(center - critical * standard_error, 3),
            round(center + critical * standard_error, 3),
        ] if deltas else None,
    }


def metric_sum(metrics: Mapping[str, Any], names: tuple[str, ...]) -> float:
    for name in names:
        value = metrics.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return 0.0


def load_judgments(prefix: str) -> dict[tuple[str, str], dict[str, Any]]:
    judgments: dict[tuple[str, str], dict[str, Any]] = {}
    for lane in LANES:
        state = latest(HERE / f"judge-manifest-{prefix}{lane}-v1.jsonl")
        for question in QUESTIONS:
            item = state.get(f"{lane}:{question}:judge")
            if item and item.get("status") == "complete":
                judgments[(lane, question)] = item
    return judgments


def summarize_judgments(judgments: Mapping[tuple[str, str], dict[str, Any]]) -> dict[str, Any]:
    if len(judgments) != 10:
        raise RuntimeError(f"expected 10 complete judgments, found {len(judgments)}")
    rows_by_condition: dict[str, list[dict[str, Any]]] = defaultdict(list)
    rows_by_model_condition: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    rows_by_question_condition: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    cell_ranks: dict[str, list[int]] = defaultdict(list)
    item_counts = {condition: Counter() for condition in CONDITIONS}
    transitions = {condition: Counter() for condition in CONDITIONS[1:]}

    for (lane, question), judgment in judgments.items():
        ranks = {condition: index for index, condition in enumerate(judgment["ranking"], 1)}
        baseline = judgment["profiles"]["oracle:V"]["required_issues"]
        for condition in CONDITIONS:
            profile = judgment["profiles"][condition]
            row = {"lane": lane, "question": question, "condition": condition, **profile}
            rows_by_condition[condition].append(row)
            rows_by_model_condition[(lane, condition)].append(row)
            rows_by_question_condition[(question, condition)].append(row)
            cell_ranks[condition].append(ranks[condition])
            item_counts[condition].update(item["status"] for item in profile["required_issues"])
            if condition != "oracle:V":
                for before, after in zip(baseline, profile["required_issues"], strict=True):
                    transitions[condition][f"{before['status']}->{after['status']}"] += 1

    profiles = {
        condition: profile_summary(rows_by_condition[condition]) for condition in CONDITIONS
    }
    exact_ranking = ranking(profiles)
    by_model = {
        lane: ranking(
            {
                condition: profile_summary(rows_by_model_condition[(lane, condition)])
                for condition in CONDITIONS
            }
        )
        for lane in LANES
    }
    by_question = {
        question: ranking(
            {
                condition: profile_summary(rows_by_question_condition[(question, condition)])
                for condition in CONDITIONS
            }
        )
        for question in QUESTIONS
    }
    paired = {
        f"oracle:{arm}-V": contrast(
            [
                (
                    judgments[(lane, question)]["profiles"][f"oracle:{arm}"]["aggregate"],
                    judgments[(lane, question)]["profiles"]["oracle:V"]["aggregate"],
                )
                for lane in LANES
                for question in QUESTIONS
            ]
        )
        for arm in ARMS[1:]
    }
    observed = exact_ranking[0]["configuration"]
    vall_model_ranks = {
        lane: next(
            row["rank"] for row in by_model[lane] if row["configuration"] == "oracle:VALL"
        )
        for lane in LANES
    }
    vall_ranks = cell_ranks["oracle:VALL"]
    top_gap = round(exact_ranking[0]["aggregate"] - exact_ranking[1]["aggregate"], 3)
    return {
        "absolute_ranking": exact_ranking,
        "by_model": by_model,
        "by_question": by_question,
        "cell_ranks": {condition: value for condition, value in cell_ranks.items()},
        "required_item_counts": {condition: dict(value) for condition, value in item_counts.items()},
        "required_item_transitions_vs_v": {
            condition: dict(value) for condition, value in transitions.items()
        },
        "paired_contrasts": paired,
        "consistency": {
            "observed_leader": observed,
            "vall_is_observed_leader": observed == "oracle:VALL",
            "vall_model_ranks": vall_model_ranks,
            "vall_top_two_each_model": all(value <= 2 for value in vall_model_ranks.values()),
            "vall_median_cell_rank": median(vall_ranks),
            "vall_top_two_cells": sum(value <= 2 for value in vall_ranks),
            "vall_repeated_material_error_check": "pending_manual_review",
            "working_hypothesis_machine_support": observed == "oracle:VALL"
            and all(value <= 2 for value in vall_model_ranks.values()),
        },
        "top_two_gap": top_gap,
        "second_judge_triggered": top_gap <= 0.5,
    }


def resource_summary() -> dict[str, Any]:
    resources: dict[str, Any] = {
        "draft": Counter(),
        "conditions": {condition: Counter() for condition in CONDITIONS},
        "attempt_status": Counter(),
    }
    for lane in LANES:
        for item in records(HERE / f"candidate-manifest-{lane}-v1.jsonl"):
            resources["attempt_status"][item["status"]] += 1
            if item.get("status") != "answered":
                continue
            metrics = item.get("metrics", {})
            target = (
                resources["draft"]
                if item["stage"] == "draft"
                else resources["conditions"][f"{item['dose']}:{item['arm']}"]
            )
            target["calls"] += 1
            target["latency_ms"] += float(item.get("latency_ms", 0))
            target["input_tokens"] += metric_sum(metrics, ("input_tokens", "prompt_tokens"))
            target["output_tokens"] += metric_sum(metrics, ("output_tokens", "completion_tokens"))
            if item["stage"] == "revision":
                target["final_words"] += int(item.get("words", 0))
    return {
        "draft": dict(resources["draft"]),
        "conditions": {
            condition: dict(value) for condition, value in resources["conditions"].items()
        },
        "attempt_status": dict(resources["attempt_status"]),
        "primary_judge_calls": 10,
        "monetary_cost": "not reported by the selected transports",
        "artifact_effort": "reported qualitatively in results-v1.md",
    }


def combined_ranking(primary: Mapping[tuple[str, str], dict[str, Any]]) -> list[dict[str, Any]]:
    combined: dict[str, list[dict[str, Any]]] = {condition: [] for condition in CONDITIONS}
    for (lane, question), judgment in primary.items():
        for condition in CONDITIONS:
            combined[condition].append(
                {"lane": lane, "question": question, **judgment["profiles"][condition]}
            )

    for lane in LANES:
        state = latest(PRIOR_TRANSFER / f"judge-manifest-{lane}-v1.jsonl")
        for question in tuple(f"RB-0{number}" for number in range(1, 6)):
            judgment = state[f"{lane}:{question}:judge"]
            if judgment.get("status") != "complete":
                raise RuntimeError(f"invalid prior transfer judgment: {lane}:{question}")
            for condition in CONDITIONS:
                combined[condition].append(
                    {"lane": lane, "question": question, **judgment["profiles"][condition]}
                )

    prior_factorial: dict[tuple[str, str], dict[str, Any]] = {}
    for lane in LANES:
        for item in records(PRIOR_FACTORIAL / f"judge-manifest-{lane}-v1.jsonl"):
            if item.get("status") == "complete" and item.get("blind_environment") == "neutral_temp":
                prior_factorial[(lane, item["question"])] = item
    if len(prior_factorial) != 8:
        raise RuntimeError(f"expected 8 prior factorial judgments, found {len(prior_factorial)}")
    for (lane, question), judgment in prior_factorial.items():
        for condition in CONDITIONS:
            combined[condition].append(
                {"lane": lane, "question": question, **judgment["profiles"][condition]}
            )

    return ranking(
        {condition: profile_summary(combined[condition]) for condition in CONDITIONS}
    )


def main() -> None:
    primary_judgments = load_judgments("")
    primary = summarize_judgments(primary_judgments)
    second_judgments = load_judgments("second-")
    second = summarize_judgments(second_judgments) if second_judgments else None
    if primary["second_judge_triggered"] and second is None:
        second_status = "required_pending"
    elif not primary["second_judge_triggered"] and second is None:
        second_status = "not_triggered"
    else:
        second_status = "complete"
    result = {
        "schema_version": 1,
        "integrity": {
            "primary_judgments": len(primary_judgments),
            "primary_profiles": len(primary_judgments) * len(CONDITIONS),
            "second_judgments": len(second_judgments),
            "second_judge_status": second_status,
        },
        "primary": primary,
        "second_judge": second,
        "resources": resource_summary(),
        "cross_experiment_luna_gemini_fourteen_matter_ranking": combined_ranking(
            primary_judgments
        ),
        "cross_experiment_note": "Equal weight per Luna/Gemini model-question cell across 4 prior factorial matters, 5 prior transfer matters, and 5 new matters; 28 cells; oracle arms only; DeepSeek excluded; no rejudging.",
    }
    (HERE / "analysis-v1.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "status": "complete" if second_status != "required_pending" else "second_judge_required",
                "observed_leader": primary["consistency"]["observed_leader"],
                "top_two_gap": primary["top_two_gap"],
                "second_judge_status": second_status,
                "combined_leader": result[
                    "cross_experiment_luna_gemini_fourteen_matter_ranking"
                ][0]["configuration"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
