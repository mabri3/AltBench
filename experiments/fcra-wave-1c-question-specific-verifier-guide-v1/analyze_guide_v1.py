"""Analyze the frozen question-specific verifier guide experiment."""
from __future__ import annotations

from collections import Counter
import importlib.util
import json
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("guide_run", HERE / "run_guide_v1.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load runner")
run = importlib.util.module_from_spec(spec); spec.loader.exec_module(run)
DIMENSIONS = tuple(run.old.WEIGHTS)


def avg(values):
    return round(mean(list(values)), 3)


def main() -> None:
    candidates = run.base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    judges = run.base.latest(HERE / "judge-manifest-luna-v1.jsonl")
    complete = {q: judges[f"luna:{q}:judge"] for q in run.QUESTIONS if judges.get(f"luna:{q}:judge", {}).get("status") == "complete"}
    if len(complete) != 5:
        raise RuntimeError(f"expected five judgments, found {len(complete)}")
    per_question = {}; transitions = Counter(); item_counts = {c: Counter() for c in run.CONDITIONS}; guard_counts = {c: Counter() for c in run.CONDITIONS}; material = []
    for q, judgment in complete.items():
        profiles = judgment["profiles"]
        per_question[q] = {"control": profiles["control"]["aggregate"], "guide": profiles["guide"]["aggregate"], "delta": round(profiles["guide"]["aggregate"] - profiles["control"]["aggregate"], 3), "preference": judgment["preference"], "dimensions": {c: {d: float(profiles[c]["dimensions"][d]["score"]) for d in DIMENSIONS} for c in run.CONDITIONS}}
        for left, right in zip(profiles["control"]["required_items"], profiles["guide"]["required_items"], strict=True): transitions[f"{left['status']}->{right['status']}"] += 1
        for c in run.CONDITIONS:
            item_counts[c].update(x["status"] for x in profiles[c]["required_items"]); guard_counts[c].update(x["status"] for x in profiles[c]["critical_guards"])
            for kind, key in (("error", "material_legal_errors"), ("omission", "material_omissions")):
                material.extend({"question": q, "condition": c, "type": kind, "finding": finding} for finding in profiles[c][key])
    absolute = {c: {"n": 5, "aggregate": avg(complete[q]["profiles"][c]["aggregate"] for q in run.QUESTIONS), "dimensions": {d: avg(complete[q]["profiles"][c]["dimensions"][d]["score"] for q in run.QUESTIONS) for d in DIMENSIONS}} for c in run.CONDITIONS}
    for c in run.CONDITIONS: absolute[c]["headroom"] = round(100 - absolute[c]["aggregate"], 3)
    deltas = [per_question[q]["delta"] for q in run.QUESTIONS]
    groups = {}
    for name, qs in (("combined", run.COMBINED), ("single_law", run.QUESTIONS[3:])):
        groups[name] = {c: avg(per_question[q][c] for q in qs) for c in run.CONDITIONS}; groups[name]["mean_delta"] = round(groups[name]["guide"] - groups[name]["control"], 3)
    answered = [x for x in candidates.values() if x.get("status") == "answered"]
    analysis = {"schema_version": 1, "experiment_id": HERE.name, "status": "complete", "integrity": {"valid": len(answered) == 10, "candidate_successes": len(answered), "judge_successes": 5, "total_successes": len(answered) + 5, "candidate_retries": sum(x.get("attempt", 1) > 1 for x in answered), "judge_retries": sum(x.get("attempt", 1) > 1 for x in complete.values()), "protocol_deviations": 0}, "absolute_quality": absolute, "observed_quality_leader": max(absolute, key=lambda c: absolute[c]["aggregate"]), "per_question": per_question, "groups": groups, "paired_guide_minus_control": {"n": 5, "mean_delta": avg(deltas), "positive": sum(x > 0 for x in deltas), "negative": sum(x < 0 for x in deltas), "ties": sum(x == 0 for x in deltas), "sample_sd": round(stdev(deltas), 3), "deltas": deltas}, "required_item_counts": {c: dict(v) for c, v in item_counts.items()}, "critical_guard_counts": {c: dict(v) for c, v in guard_counts.items()}, "required_item_transitions": dict(transitions), "material_findings": material, "resources": {"new_candidate_calls": len(answered), "reused_control_finals": 5, "judge_calls": 5, "candidate_latency_ms": round(sum(float(x.get("latency_ms", 0)) for x in answered), 3), "judge_latency_ms": round(sum(float(x.get("latency_ms", 0)) for x in complete.values()), 3), "reported_tokens": "not reported", "monetary_cost": "not reported", "new_final_words": sum(int(x.get("words", 0)) for x in answered if x.get("stage") == "revision")}}
    (HERE / "analysis-v1.json").write_text(json.dumps(analysis, indent=2) + "\n")
    print(json.dumps(analysis, indent=2))


if __name__ == "__main__":
    main()
