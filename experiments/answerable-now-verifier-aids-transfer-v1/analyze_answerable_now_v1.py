"""Compute absolute rankings, dimensions, contrasts, items, and resources."""

from __future__ import annotations

from collections import Counter, defaultdict
from statistics import mean, median
import json
from pathlib import Path
from typing import Any, Iterable, Mapping


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = REPO / "experiments/narrow-authority-verifier-aids-factorial-v1"
LANES = ("luna", "gemini")
QUESTIONS = tuple(f"RB-0{i}" for i in range(1, 6))
DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)
ARMS = ("V", "VR", "VC", "VP", "VALL")
DOSES = ("clean", "oracle")
CONDITIONS = tuple(f"{dose}:{arm}" for dose in DOSES for arm in ARMS)


def records(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for item in records(path):
        result[item["cell_key"]] = item
    return result


def average(values: Iterable[float]) -> float:
    data = list(values)
    return round(mean(data), 3) if data else 0.0


def profile_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "n": len(rows),
        "aggregate": average(row["aggregate"] for row in rows),
        "headroom": round(100 - average(row["aggregate"] for row in rows), 3),
        "dimensions": {name: average(row["dimensions"][name]["score"] for row in rows) for name in DIMENSIONS},
    }


def ranking(profiles: Mapping[str, dict[str, Any]]) -> list[dict[str, Any]]:
    ordered = sorted(profiles, key=lambda key: (-profiles[key]["aggregate"], key))
    return [{"rank": index, "configuration": key, **profiles[key]} for index, key in enumerate(ordered, 1)]


def contrast(pairs: list[tuple[float, float]]) -> dict[str, Any]:
    deltas = [left - right for left, right in pairs]
    return {
        "n": len(deltas),
        "mean_delta": average(deltas),
        "positive": sum(value > 0 for value in deltas),
        "negative": sum(value < 0 for value in deltas),
        "ties": sum(value == 0 for value in deltas),
        "minimum": round(min(deltas), 3) if deltas else None,
        "maximum": round(max(deltas), 3) if deltas else None,
    }


def metric_sum(metrics: Mapping[str, Any], names: tuple[str, ...]) -> float:
    for name in names:
        value = metrics.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return 0.0


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    judgments: dict[tuple[str, str], dict[str, Any]] = {}
    for lane in LANES:
        state = latest(HERE / f"judge-manifest-{lane}-v1.jsonl")
        for question in QUESTIONS:
            item = state.get(f"{lane}:{question}:judge")
            if not item or item.get("status") != "complete":
                raise RuntimeError(f"missing complete judgment: {lane}:{question}")
            judgments[(lane, question)] = item

    rows_by_condition: dict[str, list[dict[str, Any]]] = defaultdict(list)
    rows_by_model_condition: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    rows_by_question_condition: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    cell_ranks: dict[str, list[int]] = defaultdict(list)
    item_counts: dict[str, Counter[str]] = {condition: Counter() for condition in CONDITIONS}
    item_transitions: dict[str, Counter[str]] = {condition: Counter() for condition in CONDITIONS if not condition.endswith(":V")}

    for (lane, question), judgment in judgments.items():
        ranks = {condition: index for index, condition in enumerate(judgment["ranking"], 1)}
        for condition in CONDITIONS:
            profile = judgment["profiles"][condition]
            row = {"lane": lane, "question": question, "condition": condition, **profile}
            rows_by_condition[condition].append(row)
            rows_by_model_condition[(lane, condition)].append(row)
            rows_by_question_condition[(question, condition)].append(row)
            cell_ranks[condition].append(ranks[condition])
            item_counts[condition].update(item["status"] for item in profile["required_issues"])
        for dose in DOSES:
            baseline = judgment["profiles"][f"{dose}:V"]["required_issues"]
            for arm in ARMS[1:]:
                condition = f"{dose}:{arm}"
                treatment = judgment["profiles"][condition]["required_issues"]
                for before, after in zip(baseline, treatment, strict=True):
                    pair = f"{before['status']}->{after['status']}"
                    item_transitions[condition][pair] += 1

    exact_profiles = {condition: profile_summary(rows_by_condition[condition]) for condition in CONDITIONS}
    exact_ranking = ranking(exact_profiles)
    aid_profiles = {
        arm: profile_summary([row for dose in DOSES for row in rows_by_condition[f"{dose}:{arm}"]])
        for arm in ARMS
    }
    dose_profiles = {
        dose: profile_summary([row for arm in ARMS for row in rows_by_condition[f"{dose}:{arm}"]])
        for dose in DOSES
    }
    by_model = {
        lane: ranking({condition: profile_summary(rows_by_model_condition[(lane, condition)]) for condition in CONDITIONS})
        for lane in LANES
    }
    by_question = {
        question: ranking({condition: profile_summary(rows_by_question_condition[(question, condition)]) for condition in CONDITIONS})
        for question in QUESTIONS
    }

    paired: dict[str, Any] = {}
    for dose in DOSES:
        for arm in ARMS[1:]:
            paired[f"{dose}:{arm}-V"] = contrast([
                (judgments[(lane, question)]["profiles"][f"{dose}:{arm}"]["aggregate"], judgments[(lane, question)]["profiles"][f"{dose}:V"]["aggregate"])
                for lane in LANES for question in QUESTIONS
            ])
    for arm in ARMS:
        paired[f"oracle-clean:{arm}"] = contrast([
            (judgments[(lane, question)]["profiles"][f"oracle:{arm}"]["aggregate"], judgments[(lane, question)]["profiles"][f"clean:{arm}"]["aggregate"])
            for lane in LANES for question in QUESTIONS
        ])

    observed = exact_ranking[0]["configuration"]
    model_ranks = {
        lane: next(item["rank"] for item in by_model[lane] if item["configuration"] == observed)
        for lane in LANES
    }
    observed_cell_ranks = cell_ranks[observed]
    consistency = {
        "observed_leader": observed,
        "top_two_in_each_model": all(value <= 2 for value in model_ranks.values()),
        "model_ranks": model_ranks,
        "median_cell_rank": median(observed_cell_ranks),
        "top_two_cells": sum(value <= 2 for value in observed_cell_ranks),
        "machine_criteria_without_material_review": all(value <= 2 for value in model_ranks.values()) and median(observed_cell_ranks) <= 2 and sum(value <= 2 for value in observed_cell_ranks) >= 6,
        "repeated_material_error_check": "pending_manual_review",
    }

    resources: dict[str, Any] = {"draft": Counter(), "conditions": {condition: Counter() for condition in CONDITIONS}, "attempt_status": Counter()}
    for lane in LANES:
        for item in records(HERE / f"candidate-manifest-{lane}-v1.jsonl"):
            resources["attempt_status"][item["status"]] += 1
            if item.get("status") != "answered":
                continue
            metrics = item.get("metrics", {})
            target = resources["draft"] if item["stage"] == "draft" else resources["conditions"][f"{item['dose']}:{item['arm']}"]
            target["calls"] += 1
            target["latency_ms"] += float(item.get("latency_ms", 0))
            target["input_tokens"] += metric_sum(metrics, ("input_tokens", "prompt_tokens"))
            target["output_tokens"] += metric_sum(metrics, ("output_tokens", "completion_tokens"))
            if item["stage"] == "revision":
                target["final_words"] += int(item.get("words", 0))
    resource_result = {
        "draft": dict(resources["draft"]),
        "conditions": {condition: dict(value) for condition, value in resources["conditions"].items()},
        "attempt_status": dict(resources["attempt_status"]),
        "judge_calls": len(judgments),
        "monetary_cost": "not reported by the selected transports",
        "artifact_effort": "reported qualitatively in results-v1.md",
    }

    prior_judgments: dict[tuple[str, str], dict[str, Any]] = {}
    for lane in LANES:
        for item in records(PRIOR / f"judge-manifest-{lane}-v1.jsonl"):
            if item.get("status") == "complete" and item.get("blind_environment") == "neutral_temp":
                prior_judgments[(lane, item["question"])] = item
    if len(prior_judgments) != 8:
        raise RuntimeError(f"expected 8 prior neutral Luna/Gemini judgments, found {len(prior_judgments)}")
    combined_rows: dict[str, list[dict[str, Any]]] = {condition: list(rows_by_condition[condition]) for condition in CONDITIONS}
    for (lane, question), judgment in prior_judgments.items():
        for condition in CONDITIONS:
            profile = judgment["profiles"][condition]
            combined_rows[condition].append({"lane": lane, "question": question, "condition": condition, **profile})
    combined_profiles = {condition: profile_summary(combined_rows[condition]) for condition in CONDITIONS}

    result = {
        "schema_version": 1,
        "integrity": {"new_judgments": 10, "new_profiles": 100, "prior_neutral_judgments": 8, "combined_profiles": 180},
        "absolute_exact_configuration_ranking": exact_ranking,
        "absolute_aid_ranking_pooled_across_doses": ranking(aid_profiles),
        "absolute_dose_ranking_pooled_across_aids": ranking(dose_profiles),
        "by_model": by_model,
        "by_question": by_question,
        "cell_ranks": {condition: values for condition, values in cell_ranks.items()},
        "consistency": consistency,
        "required_item_counts": {condition: dict(counts) for condition, counts in item_counts.items()},
        "required_item_transitions_vs_same_dose_v": {condition: dict(counts) for condition, counts in item_transitions.items()},
        "paired_contrasts": paired,
        "resources": resource_result,
        "cross_experiment_luna_gemini_nine_matter_ranking": ranking(combined_profiles),
        "cross_experiment_note": "Equal weight per Luna/Gemini model-question cell across 4 prior and 5 new matters; prior DeepSeek cells excluded; no rejudging.",
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "complete", "observed_leader": observed, "combined_leader": result["cross_experiment_luna_gemini_nine_matter_ranking"][0]["configuration"]}, indent=2))


if __name__ == "__main__":
    main()
