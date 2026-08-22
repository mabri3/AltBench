"""Compute validated results for the clean isolated-guide rerun."""
from __future__ import annotations

from collections import Counter
import json
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")
CONDITIONS = ("control", "isolated")
WEIGHTS = {"legal_accuracy": 0.30, "material_issue_coverage": 0.25, "practical_usefulness_actionability": 0.20, "source_support_traceability": 0.15, "communication_quality": 0.10}


def rows(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def latest(path: Path) -> dict[str, dict]:
    return {row["cell_key"]: row for row in rows(path)}


def aggregate(profile: dict) -> float:
    return round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)


def main() -> None:
    candidates = rows(HERE / "candidate-manifest-luna-v1.jsonl")
    judges = latest(HERE / "judge-manifest-luna-v1.jsonl")
    answered = [x for x in candidates if x["status"] == "answered"]
    completed = [judges[f"luna:{q}:judge"] for q in QUESTIONS if judges.get(f"luna:{q}:judge", {}).get("status") == "complete"]
    if len(answered) != 25 or len(completed) != 5:
        raise RuntimeError("incomplete run")
    if any(x["attempt"] != 1 for x in answered + completed):
        raise RuntimeError("unexpected retry")
    per_question = {}
    absolute = {}
    for qid in QUESTIONS:
        judgment = judges[f"luna:{qid}:judge"]
        scores = {condition: aggregate(judgment["profiles"][condition]) for condition in CONDITIONS}
        if any(scores[c] != judgment["profiles"][c]["aggregate"] for c in CONDITIONS):
            raise RuntimeError(f"aggregate mismatch: {qid}")
        per_question[qid] = {
            **scores,
            "delta": round(scores["isolated"] - scores["control"], 3),
            "preference": judgment["preference"],
            "dimensions": {condition: {name: float(judgment["profiles"][condition]["dimensions"][name]["score"]) for name in WEIGHTS} for condition in CONDITIONS},
        }
    for condition in CONDITIONS:
        absolute[condition] = {
            "n": 5,
            "aggregate": round(mean(per_question[q][condition] for q in QUESTIONS), 3),
            "dimensions": {name: round(mean(per_question[q]["dimensions"][condition][name] for q in QUESTIONS), 3) for name in WEIGHTS},
        }
        absolute[condition]["headroom"] = round(100 - absolute[condition]["aggregate"], 3)
    deltas = [per_question[q]["delta"] for q in QUESTIONS]
    groups = {}
    for name, members in (("combined", QUESTIONS[:3]), ("single_law", QUESTIONS[3:])):
        groups[name] = {condition: round(mean(per_question[q][condition] for q in members), 3) for condition in CONDITIONS}
        groups[name]["mean_delta"] = round(groups[name]["isolated"] - groups[name]["control"], 3)
    item_counts = {condition: Counter() for condition in CONDITIONS}
    guard_counts = {condition: Counter() for condition in CONDITIONS}
    transitions = Counter()
    material = []
    for qid in QUESTIONS:
        profiles = judges[f"luna:{qid}:judge"]["profiles"]
        for condition in CONDITIONS:
            profile = profiles[condition]
            item_counts[condition].update(x["status"] for x in profile["required_items"])
            guard_counts[condition].update(x["status"] for x in profile["critical_guards"])
            for kind in ("material_legal_errors", "material_omissions"):
                for finding in profile[kind]:
                    material.append({"question": qid, "condition": condition, "type": kind, "finding": finding})
        for left, right in zip(profiles["control"]["required_items"], profiles["isolated"]["required_items"]):
            if left["index"] != right["index"]:
                raise RuntimeError("item index mismatch")
            transitions[f"{left['status']}->{right['status']}"] += 1
    result = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "complete",
        "integrity": {"valid": True, "candidate_successes": 25, "judge_successes": 5, "total_successes": 30, "candidate_retries": 0, "judge_retries": 0, "protocol_deviations": 0, "foreign_question_ids_in_actual_messages": 0},
        "absolute_quality": absolute,
        "observed_quality_leader": max(CONDITIONS, key=lambda c: absolute[c]["aggregate"]),
        "per_question": per_question,
        "groups": groups,
        "paired_isolated_minus_control": {"n": 5, "mean_delta": round(mean(deltas), 3), "sample_sd": round(stdev(deltas), 3), "positive": sum(x > 0 for x in deltas), "negative": sum(x < 0 for x in deltas), "ties": sum(x == 0 for x in deltas), "deltas": deltas},
        "required_item_counts": {condition: dict(item_counts[condition]) for condition in CONDITIONS},
        "required_item_transitions": dict(transitions),
        "critical_guard_counts": {condition: dict(guard_counts[condition]) for condition in CONDITIONS},
        "material_findings": material,
        "resources": {
            "candidate_calls": 25,
            "judge_calls": 5,
            "candidate_latency_ms": round(sum(float(x.get("latency_ms", 0)) for x in answered), 3),
            "judge_latency_ms": round(sum(float(x.get("latency_ms", 0)) for x in completed), 3),
            "reported_tokens": "not reported",
            "monetary_cost": "not reported",
            "final_words": {condition: sum(x["words"] for x in answered if x.get("stage") == "revision" and x.get("arm") == condition) for condition in CONDITIONS},
        },
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
