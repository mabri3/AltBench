"""Compute the frozen five-question Statement A result."""
from __future__ import annotations

from collections import Counter
import importlib.util
import json
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RUNNER = HERE / "run_independent_law_v1.py"
spec = importlib.util.spec_from_file_location("statement_a_runner", RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load runner")
run = importlib.util.module_from_spec(spec); spec.loader.exec_module(run)
DIMENSIONS = tuple(run.WEIGHTS)


def avg(values):
    values = list(values)
    return round(mean(values), 3)


def main() -> None:
    frozen = run.load_frozen()
    candidates = run.base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    judgments = run.base.latest(HERE / "judge-manifest-luna-v1.jsonl")
    complete = {q: judgments[f"luna:{q}:judge"] for q in run.QUESTIONS if judgments.get(f"luna:{q}:judge", {}).get("status") == "complete"}
    if len(complete) != 5:
        raise RuntimeError(f"expected five judgments, found {len(complete)}")
    per_question = {}
    transitions = Counter()
    item_counts = {c: Counter() for c in run.CONDITIONS}
    guard_counts = {c: Counter() for c in run.CONDITIONS}
    material = []
    for q, judgment in complete.items():
        profiles = judgment["profiles"]
        delta = profiles["statement_a"]["aggregate"] - profiles["control"]["aggregate"]
        per_question[q] = {"control": profiles["control"]["aggregate"], "statement_a": profiles["statement_a"]["aggregate"], "delta": round(delta, 3), "preference": judgment["preference"], "dimensions": {c: {d: float(profiles[c]["dimensions"][d]["score"]) for d in DIMENSIONS} for c in run.CONDITIONS}}
        for left, right in zip(profiles["control"]["required_items"], profiles["statement_a"]["required_items"], strict=True):
            transitions[f"{left['status']}->{right['status']}"] += 1
        for condition in run.CONDITIONS:
            item_counts[condition].update(x["status"] for x in profiles[condition]["required_items"])
            guard_counts[condition].update(x["status"] for x in profiles[condition]["critical_guards"])
            for finding in profiles[condition]["material_legal_errors"]:
                material.append({"question": q, "condition": condition, "type": "error", "finding": finding})
            for finding in profiles[condition]["material_omissions"]:
                material.append({"question": q, "condition": condition, "type": "omission", "finding": finding})
    absolute = {}
    for condition in run.CONDITIONS:
        absolute[condition] = {"n": 5, "aggregate": avg(complete[q]["profiles"][condition]["aggregate"] for q in run.QUESTIONS), "dimensions": {d: avg(complete[q]["profiles"][condition]["dimensions"][d]["score"] for q in run.QUESTIONS) for d in DIMENSIONS}}
        absolute[condition]["headroom"] = round(100 - absolute[condition]["aggregate"], 3)
    deltas = [per_question[q]["delta"] for q in run.QUESTIONS]
    group = {}
    for name, questions in (("combined", run.COMBINED), ("single_law", run.SINGLE)):
        group[name] = {c: avg(per_question[q][c] for q in questions) for c in run.CONDITIONS}
        group[name]["mean_delta"] = round(group[name]["statement_a"] - group[name]["control"], 3)
    answered = [v for v in candidates.values() if v.get("status") == "answered"]
    analysis = {"schema_version": 1, "experiment_id": HERE.name, "status": "complete", "integrity": {"valid": True, "candidate_successes": len(answered), "judge_successes": 5, "total_successes": len(answered) + 5, "candidate_retries": sum(v.get("attempt", 1) > 1 for v in answered), "judge_retries": sum(v.get("attempt", 1) > 1 for v in complete.values()), "protocol_deviations": 0}, "absolute_quality": absolute, "observed_quality_leader": max(absolute, key=lambda c: absolute[c]["aggregate"]), "per_question": per_question, "groups": group, "paired_statement_a_minus_control": {"n": 5, "mean_delta": avg(deltas), "positive": sum(x > 0 for x in deltas), "negative": sum(x < 0 for x in deltas), "ties": sum(x == 0 for x in deltas), "sample_sd": round(stdev(deltas), 3), "deltas": deltas}, "required_item_counts": {c: dict(v) for c, v in item_counts.items()}, "critical_guard_counts": {c: dict(v) for c, v in guard_counts.items()}, "required_item_transitions": dict(transitions), "material_findings": material, "resources": {"new_candidate_calls": len(answered), "reused_combined_control_finals": 3, "judge_calls": 5, "candidate_latency_ms": round(sum(float(v.get("latency_ms", 0)) for v in answered), 3), "judge_latency_ms": round(sum(float(v.get("latency_ms", 0)) for v in complete.values()), 3), "reported_tokens": "not reported", "monetary_cost": "not reported", "new_final_words": sum(int(v.get("words", 0)) for v in answered if v.get("stage") == "revision")}}
    (HERE / "analysis-v1.json").write_text(json.dumps(analysis, indent=2) + "\n")
    print(json.dumps(analysis, indent=2))


if __name__ == "__main__":
    main()
