"""Correct the analyzer's verifier-integrity check without changing results."""

from __future__ import annotations

import importlib.util
import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any

from altbench.judge import DIMENSION_WEIGHTS


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("frozen_analysis", HERE / "analyze_experiment_v1.py")
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Cannot load frozen analyzer")
base = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)


def main() -> None:
    candidate_rows = base.rows(base.CANDIDATES)
    candidate_state = base.latest(base.CANDIDATES)
    judgment_rows = base.rows(base.JUDGMENTS)
    judgment_state = base.latest(base.JUDGMENTS)

    verifier_usable = 0
    verifier_degraded: list[str] = []
    missing_revisions: list[str] = []
    for repetition in (1, 2, 3):
        for arm in base.ARMS:
            verifier_key = f"polaris-rb10-exception-first-v1:r{repetition}:{arm}:verifier"
            revision_key = f"polaris-rb10-exception-first-v1:r{repetition}:{arm}:revision"
            if candidate_state.get(verifier_key, {}).get("status") == "answered":
                verifier_usable += 1
            else:
                verifier_degraded.append(verifier_key)
            if candidate_state.get(revision_key, {}).get("status") != "answered":
                missing_revisions.append(revision_key)
    if missing_revisions:
        raise RuntimeError(f"Missing final revisions: {missing_revisions}")

    judgments = []
    for repetition in (1, 2, 3):
        key = f"polaris-rb10-exception-first-v1:r{repetition}:judge"
        item = judgment_state.get(key)
        if item is None or item.get("status") != "complete":
            raise RuntimeError(f"Missing complete judgment: {key}")
        judgments.append(item)

    profiles: dict[str, dict[str, Any]] = {}
    for arm in base.ARMS:
        arm_profiles = [item["profiles"][arm] for item in judgments]
        profiles[arm] = {
            "aggregate": base.mean([float(profile["aggregate"]) for profile in arm_profiles]),
            "dimensions": {name: base.mean([float(profile["dimensions"][name]["score"]) for profile in arm_profiles]) for name in DIMENSION_WEIGHTS},
            "guard_clear_count_machine": sum(base.guard_clear(profile) for profile in arm_profiles),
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
        "status": "complete_with_degraded_verifier_cells_and_analysis_integrity_correction",
        "integrity": {
            "valid_under_frozen_degraded_verifier_rule": not missing_revisions and len(judgments) == 3,
            "candidate_final_revisions_answered": 6,
            "verifier_ledgers_usable": verifier_usable,
            "degraded_verifier_cells": verifier_degraded,
            "candidate_failed_attempts": len(errors),
            "judgments_complete": len(judgments),
            "judge_failed_attempts": sum(item.get("status") == "judge_error" for item in judgment_rows),
            "correction": "The frozen analyzer incorrectly required a usable verifier in all six cells. The protocol permits final revision after exhausted verifier retries. This correction changes integrity classification only.",
        },
        "absolute_profiles": profiles,
        "observed_leader": max(base.ARMS, key=lambda arm: profiles[arm]["aggregate"]),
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
        "manual_gate": {
            "passed": False,
            "treatment_guard_clear_count": 0,
            "ordinary_guard_clear_count": 0,
            "new_treatment_material_errors": 0,
            "decision": "Do not keep or integrate the generic exception-first verifier instruction.",
        },
        "resources": {
            "candidate_answered_attempts": len(answered),
            "candidate_failed_attempts": len(errors),
            "candidate_latency_ms": round(sum(float(item.get("latency_ms", 0)) for item in candidate_rows if item.get("status") != "started"), 3),
            "judge_latency_ms": round(sum(float(item.get("judge_latency_ms", 0)) for item in judgments), 3),
            "reported_input_tokens": input_tokens,
            "reported_output_tokens": output_tokens,
            "reported_total_tokens": total_tokens,
            "mean_final_words": {arm: base.mean([float(candidate_state[f"polaris-rb10-exception-first-v1:r{rep}:{arm}:revision"]["answer_words"]) for rep in (1, 2, 3)]) for arm in base.ARMS},
            "monetary_cost": None,
        },
        "judgments": judgments,
    }
    base.OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"observed_leader": result["observed_leader"], "profiles": profiles, "contrast": result["contrast"], "machine_gate": result["machine_gate"], "integrity": result["integrity"]}, indent=2))


if __name__ == "__main__":
    main()
