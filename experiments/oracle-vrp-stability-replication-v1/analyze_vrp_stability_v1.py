"""Analyze primary or optional second judgments for the stability replication."""

from collections import Counter
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = ("RB-21", "RB-22", "RB-23", "RB-24", "RB-25")
LANES = ("luna", "gemini")
DIMS = ("legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")


def latest(path):
    output = {}
    for line in path.read_text().splitlines():
        if line.strip():
            value = json.loads(line)
            output[value["cell_key"]] = value
    return output


def mean(values):
    return round(statistics.fmean(values), 3) if values else None


def profile(records, conditions):
    output = []
    for condition in conditions:
        profiles = [record["profiles"][condition] for record in records]
        aggregate = mean([item["aggregate"] for item in profiles])
        output.append({"condition": condition, "aggregate": aggregate, "dimensions": {dimension: mean([item["dimensions"][dimension]["score"] for item in profiles]) for dimension in DIMS}, "n": len(profiles), "headroom": round(100 - aggregate, 3)})
    return sorted(output, key=lambda item: item["aggregate"], reverse=True)


def paired(records, arm_a, arm_b):
    deltas = [record["profiles"][arm_a]["aggregate"] - record["profiles"][arm_b]["aggregate"] for record in records]
    average = statistics.fmean(deltas)
    standard_error = statistics.stdev(deltas) / math.sqrt(len(deltas)) if len(deltas) > 1 else 0
    return {"contrast": f"{arm_a} - {arm_b}", "n": len(deltas), "mean_delta": round(average, 3), "standard_error": round(standard_error, 3), "approx_95_ci": [round(average - 1.96 * standard_error, 3), round(average + 1.96 * standard_error, 3)], "positive": sum(value > 0 for value in deltas), "zero": sum(value == 0 for value in deltas), "negative": sum(value < 0 for value in deltas), "cell_deltas": [round(value, 3) for value in deltas]}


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
            material += [{"lane": record["lane"], "question": record["question"], "finding": finding} for finding in item["material_findings"]]
        states[condition] = dict(counts)
        findings[condition] = material
    for condition in conditions:
        if condition == "oracle:V":
            continue
        counts = Counter()
        losses = []
        for record in records:
            baseline_items = record["profiles"]["oracle:V"]["required_issues"]
            arm_items = record["profiles"][condition]["required_issues"]
            for before, after in zip(baseline_items, arm_items, strict=True):
                counts[f"{before['status']}_to_{after['status']}"] += 1
                if before["status"] == "correct" and after["status"] != "correct":
                    losses.append({"lane": record["lane"], "question": record["question"], "index": after["index"], "to": after["status"], "explanation": after["explanation"]})
        transitions[condition] = {"counts": dict(counts), "correct_to_noncorrect": losses}
    return states, findings, transitions


def main():
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    conditions = frozen["conditions"]
    judgments = []
    cells = []
    for lane in LANES:
        data = latest(HERE / f"judge-manifest-{lane}-v1.jsonl")
        for question in QUESTIONS:
            record = data[f"{lane}:{question}:judge"]
            if record["status"] != "complete":
                raise RuntimeError("incomplete primary")
            judgments.append(record)
            cells.append({"lane": lane, "question": question, "preference": record["preference"], "ranking": record["ranking"], "profiles": record["profiles"]})
    pooled = profile(judgments, conditions)
    gap = round(pooled[0]["aggregate"] - pooled[1]["aggregate"], 3)
    trigger = gap <= 0.5
    by_model = {lane: profile([record for record in judgments if record["lane"] == lane], conditions) for lane in LANES}
    by_matter = {question: profile([record for record in judgments if record["question"] == question], conditions) for question in QUESTIONS}
    states, findings, transitions = issue_summary(judgments, conditions)
    candidate = {}
    resources = {}
    for lane in LANES:
        lines = [json.loads(line) for line in (HERE / f"candidate-manifest-{lane}-v1.jsonl").read_text().splitlines() if line]
        answered = {line["cell_key"]: line for line in lines if line["status"] == "answered"}
        candidate[lane] = {"answered": len(answered), "provider_errors": sum(line["status"] == "provider_error" for line in lines), "retries": sum(line.get("attempt", 1) > 1 and line["status"] == "answered" for line in lines), "schema_valid": sum(bool(line.get("schema_valid")) for line in answered.values()), "wrapper_deviations": sum(bool(line.get("parse_errors")) for line in answered.values()), "words": sum(line.get("words", 0) for line in answered.values()), "latency_ms": round(sum(line.get("latency_ms", 0) for line in answered.values()), 3)}
        tokens = Counter()
        for line in answered.values():
            for key, value in line.get("metrics", {}).items():
                if key.endswith("tokens") and isinstance(value, (int, float)):
                    tokens[key] += value
        resources[lane] = {"candidate": candidate[lane], "tokens": dict(tokens)}
    second = None
    second_judgments = []
    if trigger:
        second_cells = []
        for lane in LANES:
            data = latest(HERE / f"judge-manifest-second-{lane}-v1.jsonl")
            for question in QUESTIONS:
                record = data[f"{lane}:{question}:judge"]
                if record["status"] != "complete":
                    raise RuntimeError("incomplete second judge")
                second_judgments.append(record)
                second_cells.append({"lane": lane, "question": question, "preference": record["preference"], "ranking": record["ranking"], "profiles": record["profiles"]})
        second_pooled = profile(second_judgments, conditions)
        second_states, second_findings, second_transitions = issue_summary(second_judgments, conditions)
        second = {
            "pooled": second_pooled,
            "by_model": {lane: profile([record for record in second_judgments if record["lane"] == lane], conditions) for lane in LANES},
            "by_matter": {question: profile([record for record in second_judgments if record["question"] == question], conditions) for question in QUESTIONS},
            "cells": second_cells,
            "top_two_gap": round(second_pooled[0]["aggregate"] - second_pooled[1]["aggregate"], 3),
            "required_item_states": second_states,
            "required_item_transitions_from_v": second_transitions,
            "material_findings": second_findings,
            "contrasts": [paired(second_judgments, "oracle:VRP", baseline) for baseline in ("oracle:V", "oracle:VR", "oracle:VP")] + [paired(second_judgments, "oracle:VALL", "oracle:VRP")],
        }
    prior_path = HERE.parent / "oracle-vrp-replication-v1" / "analysis-v1.json"
    prior = json.loads(prior_path.read_text())
    cumulative_cells = prior["primary"]["cells"] + cells
    comparison = {
        "basis": "equal six-arm Sol Medium cells only; ten prior plus ten current",
        "prior_experiment": "oracle-vrp-replication-v1",
        "prior_primary_leader": prior["primary"]["pooled"][0],
        "current_primary_leader": pooled[0],
        "current_second_leader": second["pooled"][0] if second else None,
        "cumulative_primary_20_cells": profile(cumulative_cells, conditions),
        "cumulative_primary_by_model": {lane: profile([record for record in cumulative_cells if record["lane"] == lane], conditions) for lane in LANES},
        "current_judge_score_delta_second_minus_primary": {condition: round(next(item["aggregate"] for item in second["pooled"] if item["condition"] == condition) - next(item["aggregate"] for item in pooled if item["condition"] == condition), 3) for condition in conditions} if second else None,
    }
    result = {
        "schema_version": 1,
        "experiment_id": "oracle-vrp-stability-replication-v1",
        "status": "complete",
        "integrity": {"candidate_successes": sum(value["answered"] for value in candidate.values()), "expected_candidate_successes": 130, "primary_judgments": len(judgments), "expected_primary_judgments": 10, "second_judgments": len(second_judgments), "expected_second_judgments": 10 if trigger else 0, "provider_errors": sum(value["provider_errors"] for value in candidate.values()), "retries": sum(value["retries"] for value in candidate.values()), "valid": sum(value["answered"] for value in candidate.values()) == 130 and len(judgments) == 10 and len(second_judgments) == (10 if trigger else 0)},
        "primary": {"pooled": pooled, "by_model": by_model, "by_matter": by_matter, "cells": cells, "top_two_gap": gap, "second_judge_triggered": trigger, "required_item_states": states, "required_item_transitions_from_v": transitions, "material_findings": findings, "contrasts": [paired(judgments, "oracle:VRP", baseline) for baseline in ("oracle:V", "oracle:VR", "oracle:VP")] + [paired(judgments, "oracle:VALL", "oracle:VRP")]},
        "second": second,
        "comparison_with_prior": comparison,
        "resource_use": resources,
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"primary_pooled": pooled, "primary_gap": gap, "trigger": trigger, "second_pooled": second["pooled"] if second else None, "integrity": result["integrity"]}, indent=2))


if __name__ == "__main__":
    main()
