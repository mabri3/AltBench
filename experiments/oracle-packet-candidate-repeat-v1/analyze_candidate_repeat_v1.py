"""Analyze two fresh repetitions and the frozen prior R1 comparison."""

from collections import Counter
import json
import math
from pathlib import Path
import statistics


HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "oracle-vrp-stability-replication-v1"
REPETITIONS = (2, 3)
LANES = ("luna", "gemini")
QUESTIONS = ("RB-21", "RB-22", "RB-23", "RB-24", "RB-25")
DIMS = (
    "legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability",
    "source_support_traceability", "communication_quality",
)


def latest(path: Path) -> dict:
    state = {}
    for line in path.read_text().splitlines():
        if line.strip():
            item = json.loads(line)
            state[item["cell_key"]] = item
    return state


def mean(values):
    return round(statistics.fmean(values), 3) if values else None


def profile(records, conditions):
    output = []
    for condition in conditions:
        items = [record["profiles"][condition] for record in records]
        aggregate = mean([item["aggregate"] for item in items])
        output.append({
            "condition": condition,
            "aggregate": aggregate,
            "dimensions": {dimension: mean([item["dimensions"][dimension]["score"] for item in items]) for dimension in DIMS},
            "n": len(items),
            "headroom": round(100 - aggregate, 3),
        })
    return sorted(output, key=lambda item: item["aggregate"], reverse=True)


def paired(records, arm_a, arm_b):
    deltas = [record["profiles"][arm_a]["aggregate"] - record["profiles"][arm_b]["aggregate"] for record in records]
    average = statistics.fmean(deltas)
    standard_error = statistics.stdev(deltas) / math.sqrt(len(deltas)) if len(deltas) > 1 else 0
    return {
        "contrast": f"{arm_a} - {arm_b}",
        "n": len(deltas),
        "mean_delta": round(average, 3),
        "standard_error": round(standard_error, 3),
        "approx_95_ci": [round(average - 1.96 * standard_error, 3), round(average + 1.96 * standard_error, 3)],
        "positive": sum(value > 0 for value in deltas),
        "zero": sum(value == 0 for value in deltas),
        "negative": sum(value < 0 for value in deltas),
        "cell_deltas": [round(value, 3) for value in deltas],
    }


def issue_summary(records, conditions):
    states = {}
    findings = {}
    transitions = {}
    for condition in conditions:
        counts = Counter()
        material = []
        for record in records:
            item = record["profiles"][condition]
            counts.update(issue["status"] for issue in item["required_issues"])
            material.extend({
                "repetition": record["repetition"], "lane": record["lane"],
                "question": record["question"], "finding": finding,
            } for finding in item["material_findings"])
        states[condition] = dict(counts)
        findings[condition] = material
    for condition in conditions:
        if condition == "oracle:V":
            continue
        counts = Counter()
        losses = []
        for record in records:
            base_items = record["profiles"]["oracle:V"]["required_issues"]
            arm_items = record["profiles"][condition]["required_issues"]
            for before, after in zip(base_items, arm_items, strict=True):
                counts[f"{before['status']}_to_{after['status']}"] += 1
                if before["status"] == "correct" and after["status"] != "correct":
                    losses.append({
                        "repetition": record["repetition"], "lane": record["lane"],
                        "question": record["question"], "index": after["index"],
                        "to": after["status"], "explanation": after["explanation"],
                    })
        transitions[condition] = {"counts": dict(counts), "correct_to_noncorrect": losses}
    return states, findings, transitions


def completed_records(frozen):
    records = []
    for repetition in REPETITIONS:
        for lane in LANES:
            data = latest(HERE / f"judge-manifest-r{repetition}-{lane}-v1.jsonl")
            for question in QUESTIONS:
                item = data[f"{lane}:{question}:judge"]
                if item["status"] != "complete":
                    raise RuntimeError("incomplete judgment")
                records.append({
                    "repetition": repetition, "lane": lane, "question": question,
                    "preference": item["preference"], "ranking": item["ranking"],
                    "profiles": item["profiles"], "comparison": item["comparison"],
                })
    return records


def resources():
    output = {}
    total_answered = total_errors = total_retries = total_wrappers = 0
    for repetition in REPETITIONS:
        for lane in LANES:
            lines = [json.loads(line) for line in (HERE / f"candidate-manifest-r{repetition}-{lane}-v1.jsonl").read_text().splitlines() if line]
            answered = {item["cell_key"]: item for item in lines if item["status"] == "answered"}
            tokens = Counter()
            for item in answered.values():
                for key, value in item.get("metrics", {}).items():
                    if key.endswith("tokens") and isinstance(value, (int, float)):
                        tokens[key] += value
            judges = [json.loads(line) for line in (HERE / f"judge-manifest-r{repetition}-{lane}-v1.jsonl").read_text().splitlines() if line]
            completed = {item["cell_key"]: item for item in judges if item["status"] == "complete"}
            cell = {
                "answered": len(answered),
                "provider_errors": sum(item["status"] == "provider_error" for item in lines),
                "retries": sum(item["status"] == "answered" and item.get("attempt", 1) > 1 for item in lines),
                "schema_valid": sum(bool(item.get("schema_valid")) for item in answered.values()),
                "wrapper_deviations": sum(bool(item.get("parse_errors")) for item in answered.values()),
                "words": sum(item.get("words", 0) for item in answered.values()),
                "candidate_latency_ms": round(sum(item.get("latency_ms", 0) for item in answered.values()), 3),
                "judge_calls": len(completed),
                "judge_latency_ms": round(sum(item.get("latency_ms", 0) for item in completed.values()), 3),
                "tokens": dict(tokens),
            }
            output[f"r{repetition}:{lane}"] = cell
            total_answered += cell["answered"]
            total_errors += cell["provider_errors"]
            total_retries += cell["retries"]
            total_wrappers += cell["wrapper_deviations"]
    return output, total_answered, total_errors, total_retries, total_wrappers


def main():
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    conditions = frozen["conditions"]
    records = completed_records(frozen)
    pooled = profile(records, conditions)
    by_rep = {f"R{rep}": profile([record for record in records if record["repetition"] == rep], conditions) for rep in REPETITIONS}
    by_model = {lane: profile([record for record in records if record["lane"] == lane], conditions) for lane in LANES}
    by_matter = {question: profile([record for record in records if record["question"] == question], conditions) for question in QUESTIONS}
    by_rep_model = {
        f"R{rep}:{lane}": profile([record for record in records if record["repetition"] == rep and record["lane"] == lane], conditions)
        for rep in REPETITIONS for lane in LANES
    }
    by_rep_matter = {
        f"R{rep}:{question}": profile([record for record in records if record["repetition"] == rep and record["question"] == question], conditions)
        for rep in REPETITIONS for question in QUESTIONS
    }
    states, findings, transitions = issue_summary(records, conditions)
    resource_use, answered, errors, retries, wrappers = resources()

    prior = json.loads((PRIOR / "analysis-v1.json").read_text())
    prior_cells = [{**item, "repetition": 1} for item in prior["primary"]["cells"]]
    prior_winners = {question: prior["primary"]["by_matter"][question][0]["condition"] for question in QUESTIONS}
    stable_prior = ("RB-21", "RB-23", "RB-24", "RB-25")
    recurrence = {}
    supported_count = 0
    for question in stable_prior:
        target = prior_winners[question]
        result = {"R1_winner": target}
        passes = []
        for rep in REPETITIONS:
            table = by_rep_matter[f"R{rep}:{question}"]
            winner = table[0]
            target_score = next(item["aggregate"] for item in table if item["condition"] == target)
            gap = round(winner["aggregate"] - target_score, 3)
            qualifies = gap <= 0.5
            result[f"R{rep}"] = {"winner": winner["condition"], "winner_score": winner["aggregate"], "prior_winner_score": target_score, "gap_from_winner": gap, "qualifies": qualifies}
            passes.append(qualifies)
        result["qualifies_both"] = all(passes)
        supported_count += int(all(passes))
        recurrence[question] = result

    rep_differences = {}
    for condition in conditions:
        r2 = next(item for item in by_rep["R2"] if item["condition"] == condition)
        r3 = next(item for item in by_rep["R3"] if item["condition"] == condition)
        rep_differences[condition] = {
            "R2": r2["aggregate"], "R3": r3["aggregate"],
            "R3_minus_R2": round(r3["aggregate"] - r2["aggregate"], 3),
            "absolute_difference": round(abs(r3["aggregate"] - r2["aggregate"]), 3),
        }

    combined = prior_cells + records
    result = {
        "schema_version": 1,
        "experiment_id": "oracle-packet-candidate-repeat-v1",
        "status": "complete",
        "integrity": {
            "candidate_successes": answered, "expected_candidate_successes": 260,
            "judgments": len(records), "expected_judgments": 20,
            "other_judgments": 0, "provider_errors": errors, "retries": retries,
            "wrapper_deviations": wrappers,
            "valid": answered == 260 and len(records) == 20 and errors == 0,
        },
        "fresh": {
            "pooled": pooled, "by_repetition": by_rep, "by_model": by_model,
            "by_matter": by_matter, "by_repetition_model": by_rep_model,
            "by_repetition_matter": by_rep_matter, "cells": records,
            "contrasts": [paired(records, condition, "oracle:V") for condition in conditions if condition != "oracle:V"] + [paired(records, "oracle:VRP", "oracle:VR"), paired(records, "oracle:VALL", "oracle:VRP")],
            "required_item_states": states,
            "required_item_transitions_from_v": transitions,
            "material_findings": findings,
            "repetition_differences": rep_differences,
        },
        "stability": {
            "registered_prior_stable_matters": list(stable_prior),
            "matter_recurrence": recurrence,
            "qualifying_matters": supported_count,
            "required_qualifying_matters": 3,
            "primary_hypothesis_supported": supported_count >= 3,
            "R1_primary_pooled": prior["primary"]["pooled"],
            "R1_R2_R3_combined_pooled": profile(combined, conditions),
            "R1_R2_R3_by_model": {lane: profile([record for record in combined if record["lane"] == lane], conditions) for lane in LANES},
        },
        "resource_use": resource_use,
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "fresh_pooled": pooled,
        "by_repetition": {key: value[:2] for key, value in by_rep.items()},
        "by_model": {key: value[:2] for key, value in by_model.items()},
        "matter_recurrence": recurrence,
        "primary_hypothesis_supported": result["stability"]["primary_hypothesis_supported"],
        "integrity": result["integrity"],
    }, indent=2))


if __name__ == "__main__":
    main()
