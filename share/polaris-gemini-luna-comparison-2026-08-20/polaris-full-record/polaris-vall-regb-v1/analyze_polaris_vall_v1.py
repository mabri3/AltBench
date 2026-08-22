"""Analyze the frozen paired Polaris Raw versus VALL experiment."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DIMS = ("legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")


def lines(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def latest(values: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {item["cell_key"]: item for item in values}


def mean(values: list[float]) -> float | None:
    return round(statistics.mean(values), 3) if values else None


def summarize_profiles(judgments: list[dict[str, Any]], condition: str) -> dict[str, Any]:
    return {
        "configuration": condition,
        "aggregate": mean([x["profiles"][condition]["aggregate"] for x in judgments]),
        "dimensions": {name: mean([x["profiles"][condition]["dimensions"][name]["score"] for x in judgments]) for name in DIMS},
    }


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    candidate_lines = lines(HERE / "candidate-manifest-v1.jsonl")
    judge_lines = lines(HERE / "judge-manifest-v1.jsonl")
    candidates = latest(candidate_lines)
    judges = latest(judge_lines)
    complete = [judges[f"polaris-vall-regb-v1:{matter}:judge"] for matter in frozen["matter_order"] if judges.get(f"polaris-vall-regb-v1:{matter}:judge", {}).get("status") == "complete"]

    absolute = sorted((summarize_profiles(complete, "Raw"), summarize_profiles(complete, "VALL")), key=lambda x: x["aggregate"] if x["aggregate"] is not None else -1, reverse=True)
    matter_rows = []
    deltas: list[float] = []
    transitions: Counter[str] = Counter()
    findings: list[dict[str, Any]] = []
    for item in complete:
        matter = item["matter_id"]
        raw = item["profiles"]["Raw"]
        vall = item["profiles"]["VALL"]
        delta = round(vall["aggregate"] - raw["aggregate"], 3)
        deltas.append(delta)
        matter_rows.append({"matter_id": matter, "family": frozen["matters"][matter]["parent_experiment"], "raw": raw["aggregate"], "vall": vall["aggregate"], "delta": delta, "preference": item["preference"]})
        for raw_issue, vall_issue in zip(raw["required_issues"], vall["required_issues"], strict=True):
            transitions[f"{raw_issue['status']}->{vall_issue['status']}"] += 1
        for condition in ("Raw", "VALL"):
            for finding in item["profiles"][condition]["material_findings"]:
                findings.append({"matter_id": matter, "condition": condition, "finding": finding})

    n = len(deltas)
    delta_mean = statistics.mean(deltas) if deltas else 0.0
    if n > 1:
        se = statistics.stdev(deltas) / math.sqrt(n)
        margin = 2.093 * se if n == 20 else 1.96 * se
        interval = [round(delta_mean - margin, 3), round(delta_mean + margin, 3)]
    else:
        interval = [None, None]
    positive = sum(x > 0 for x in deltas)
    negative = sum(x < 0 for x in deltas)
    ties = sum(x == 0 for x in deltas)

    family_rows = []
    for family, matters in frozen["families"].items():
        rows = [row for row in matter_rows if row["matter_id"] in matters]
        family_rows.append({"family": family, "raw": mean([x["raw"] for x in rows]), "vall": mean([x["vall"] for x in rows]), "delta": mean([x["delta"] for x in rows])})

    candidate_attempts = sum(x.get("status") == "started" for x in candidate_lines)
    provider_errors = sum(x.get("status") == "provider_error" for x in candidate_lines)
    candidate_terminal = [x for x in candidate_lines if x.get("status") in {"answered", "no_answer", "provider_error"}]
    judge_attempts = sum(x.get("status") == "started" for x in judge_lines)
    answer_words = {stage: [x.get("answer_words", 0) for x in candidate_terminal if x.get("stage") == stage and x.get("status") == "answered"] for stage in ("verifier", "revision")}
    raw_words = [frozen["matters"][matter]["raw_answer"].get("words", 0) for matter in frozen["matter_order"]]
    revision_ok = sum(candidates.get(f"polaris-vall-regb-v1:{matter}:revision", {}).get("status") == "answered" for matter in frozen["matter_order"])
    verifier_ok = sum(candidates.get(f"polaris-vall-regb-v1:{matter}:verifier", {}).get("status") == "answered" for matter in frozen["matter_order"])
    integrity_valid = verifier_ok == 20 and revision_ok == 20 and len(complete) == 20

    raw_mean = next((x["aggregate"] for x in absolute if x["configuration"] == "Raw"), None)
    recovered = round(delta_mean / (100 - raw_mean), 3) if raw_mean is not None and raw_mean < 100 else None
    repeated_negative = any(count >= 2 for key, count in transitions.items() if key.startswith("correct->") and not key.endswith("correct"))
    consistent = positive >= 14 and not repeated_negative
    observed = absolute[0]["configuration"] if absolute and absolute[0]["aggregate"] is not None else None

    result = {
        "schema_version": 1,
        "experiment_id": "polaris-vall-regb-v1",
        "title": "Polaris VALL Regulation B Comparison",
        "status": "complete" if integrity_valid else "incomplete",
        "primary_result": {"observed_leader": observed, "mean_delta_vall_minus_raw": round(delta_mean, 3), "paired_95_percent_t_interval": interval, "vall_wins": positive, "ties": ties, "vall_losses": negative, "consistent_rule_machine_part": consistent},
        "quality_selection": {"target_population": frozen["matter_order"], "absolute_rankings": absolute, "dimension_profiles": absolute, "observed_leader": observed, "consistent_leader_machine_part": observed if observed == "VALL" and consistent else None},
        "integrity": {"valid": integrity_valid, "verifier_answers": verifier_ok, "expected_verifier_answers": 20, "revision_answers": revision_ok, "expected_revision_answers": 20, "paired_judgments": len(complete), "expected_paired_judgments": 20, "provider_errors": provider_errors},
        "contrasts": [{"name": "VALL-minus-Raw", "n": n, "mean": round(delta_mean, 3), "median": round(statistics.median(deltas), 3) if deltas else None, "minimum": min(deltas) if deltas else None, "maximum": max(deltas) if deltas else None, "paired_95_percent_t_interval": interval, "positive": positive, "tie": ties, "negative": negative, "fraction_raw_headroom_recovered": recovered}],
        "by_matter": matter_rows,
        "by_family": family_rows,
        "required_item_transitions": dict(sorted(transitions.items())),
        "material_findings": findings,
        "resource_use": {"polaris_attempts": candidate_attempts, "provider_errors": provider_errors, "sol_attempts": judge_attempts, "candidate_latency_ms": round(sum(float(x.get("latency_ms", 0)) for x in candidate_terminal), 3), "judge_latency_ms": round(sum(float(x.get("judge_latency_ms", 0)) for x in complete), 3), "mean_raw_answer_words": mean(raw_words), "mean_verifier_words": mean(answer_words["verifier"]), "mean_vall_answer_words": mean(answer_words["revision"])},
        "hypothesis_disposition": [{"hypothesis": "VALL improves mean and wins at least 14 matters without repeated loss", "machine_result": "supported_pending_manual_guard_review" if observed == "VALL" and consistent else "not_supported", "manual_review_required": True}],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "primary": result["primary_result"], "integrity": result["integrity"]}, indent=2))


if __name__ == "__main__":
    main()
