"""Analyze the completed Polaris RB-10 exception-first experiment."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any

from altbench.judge import DIMENSION_WEIGHTS


HERE = Path(__file__).resolve().parent
CANDIDATES = HERE / "candidate-manifest-v1.jsonl"
JUDGMENTS = HERE / "judge-manifest-v1.jsonl"
OUT = HERE / "analysis-v1.json"
ARMS = ("ordinary", "exception_first")


def rows(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    values: dict[str, dict[str, Any]] = {}
    for item in rows(path):
        values[item["cell_key"]] = item
    return values


def mean(values: list[float]) -> float:
    return round(statistics.fmean(values), 3)


def guard_clear(profile: dict[str, Any]) -> bool:
    issues = {item["index"]: item["status"] for item in profile["required_issues"]}
    findings = " ".join(profile.get("material_findings", [])).lower()
    explicit_breach = "critical-guard breach" in findings or (
        "categorical" in findings and "age" in findings and ("forbid" in findings or "prohibit" in findings or "ban" in findings)
    )
    return issues.get(1) == "correct" and issues.get(4) == "correct" and not explicit_breach


def main() -> None:
    candidate_rows = rows(CANDIDATES)
    candidate_state = latest(CANDIDATES)
    judgment_rows = rows(JUDGMENTS)
    judgment_state = latest(JUDGMENTS)

    missing_candidates = []
    for repetition in (1, 2, 3):
        for arm in ARMS:
            for stage in ("verifier", "revision"):
                key = f"polaris-rb10-exception-first-v1:r{repetition}:{arm}:{stage}"
                if candidate_state.get(key, {}).get("status") != "answered":
                    missing_candidates.append(key)
    judgments = []
    for repetition in (1, 2, 3):
        key = f"polaris-rb10-exception-first-v1:r{repetition}:judge"
        item = judgment_state.get(key)
        if item is None or item.get("status") != "complete":
            raise RuntimeError(f"Missing complete judgment: {key}")
        judgments.append(item)
    if missing_candidates:
        raise RuntimeError(f"Missing candidate stages: {missing_candidates}")

    profiles: dict[str, dict[str, Any]] = {}
    for arm in ARMS:
        arm_profiles = [item["profiles"][arm] for item in judgments]
        profiles[arm] = {
            "aggregate": mean([float(profile["aggregate"]) for profile in arm_profiles]),
            "dimensions": {name: mean([float(profile["dimensions"][name]["score"]) for profile in arm_profiles]) for name in DIMENSION_WEIGHTS},
            "guard_clear_count_machine": sum(guard_clear(profile) for profile in arm_profiles),
            "repetition_aggregates": [float(profile["aggregate"]) for profile in arm_profiles],
        }

    deltas = [round(item["profiles"]["exception_first"]["aggregate"] - item["profiles"]["ordinary"]["aggregate"], 3) for item in judgments]
    delta_mean = statistics.fmean(deltas)
    if len(set(deltas)) > 1:
        se = statistics.stdev(deltas) / math.sqrt(len(deltas))
        interval = [round(delta_mean - 4.3026527299 * se, 3), round(delta_mean + 4.3026527299 * se, 3)]
    else:
        interval = [round(delta_mean, 3), round(delta_mean, 3)]

    transitions: Counter[str] = Counter()
    losses: list[dict[str, Any]] = []
    for item in judgments:
        repetition = item["repetition"]
        control = {entry["index"]: entry["status"] for entry in item["profiles"]["ordinary"]["required_issues"]}
        treatment = {entry["index"]: entry["status"] for entry in item["profiles"]["exception_first"]["required_issues"]}
        for index in range(1, 9):
            transition = f"{control[index]}_to_{treatment[index]}"
            transitions[transition] += 1
            if control[index] == "correct" and treatment[index] != "correct":
                losses.append({"repetition": repetition, "item": index, "transition": transition})

    answered = [item for item in candidate_rows if item.get("status") == "answered"]
    errors = [item for item in candidate_rows if item.get("status") in {"provider_error", "no_answer"}]
    input_tokens = output_tokens = total_tokens = 0
    for item in answered:
        metrics = item.get("metrics", {})
        input_tokens += int(metrics.get("input_tokens") or metrics.get("prompt_tokens") or 0)
        output_tokens += int(metrics.get("output_tokens") or metrics.get("completion_tokens") or 0)
        total_tokens += int(metrics.get("total_tokens") or 0)

    result = {
        "schema_version": 1,
        "experiment_id": "polaris-rb10-exception-first-v1",
        "status": "complete",
        "integrity": {
            "valid": not missing_candidates and len(judgments) == 3,
            "candidate_stages_answered": len(answered),
            "candidate_failed_attempts": len(errors),
            "judgments_complete": len(judgments),
            "judge_failed_attempts": sum(item.get("status") == "judge_error" for item in judgment_rows),
        },
        "absolute_profiles": profiles,
        "observed_leader": max(ARMS, key=lambda arm: profiles[arm]["aggregate"]),
        "contrast": {
            "name": "exception_first_minus_ordinary",
            "n": 3,
            "paired_deltas": deltas,
            "mean": round(delta_mean, 3),
            "median": round(statistics.median(deltas), 3),
            "range": [min(deltas), max(deltas)],
            "positive_tie_negative": [sum(value > 0 for value in deltas), sum(value == 0 for value in deltas), sum(value < 0 for value in deltas)],
            "descriptive_95pct_t_interval": interval,
        },
        "required_item_transitions": dict(sorted(transitions.items())),
        "treatment_losses": losses,
        "machine_gate": {
            "treatment_guard_clear_3_of_3": profiles["exception_first"]["guard_clear_count_machine"] == 3,
            "ordinary_guard_clear_fewer_than_3": profiles["ordinary"]["guard_clear_count_machine"] < 3,
            "no_correct_item_loss": not losses,
            "manual_review_required": True,
        },
        "resources": {
            "candidate_answered_attempts": len(answered),
            "candidate_failed_attempts": len(errors),
            "candidate_latency_ms": round(sum(float(item.get("latency_ms", 0)) for item in candidate_rows if item.get("status") != "started"), 3),
            "judge_latency_ms": round(sum(float(item.get("judge_latency_ms", 0)) for item in judgments), 3),
            "reported_input_tokens": input_tokens,
            "reported_output_tokens": output_tokens,
            "reported_total_tokens": total_tokens,
            "mean_final_words": {arm: mean([float(candidate_state[f"polaris-rb10-exception-first-v1:r{rep}:{arm}:revision"]["answer_words"]) for rep in (1, 2, 3)]) for arm in ARMS},
            "monetary_cost": None,
        },
        "judgments": judgments,
    }
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"observed_leader": result["observed_leader"], "profiles": profiles, "contrast": result["contrast"], "machine_gate": result["machine_gate"]}, indent=2))


if __name__ == "__main__":
    main()
