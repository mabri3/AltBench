"""Analyze the paired output-time check-card probe."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
LANES = ("luna", "gemini", "deepseek")
QUESTIONS = ("H1", "H2", "H3", "H4", "H5")
DIMENSIONS = ("legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")


def state(path: Path) -> dict[str, dict]:
    result = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            result[row["cell_key"]] = row
    return result


def paired(values: list[float]) -> dict:
    n = len(values)
    mean = statistics.mean(values)
    sd = statistics.stdev(values) if n > 1 else 0.0
    dz = mean / sd if sd else (math.inf if mean > 0 else -math.inf if mean < 0 else 0.0)
    critical = 4.303 if n == 3 else 2.145 if n == 15 else 2.262
    margin = critical * sd / math.sqrt(n) if n > 1 else 0.0
    signs = Counter("positive" if value > 0 else "negative" if value < 0 else "tie" for value in values)
    return {"n": n, "mean": mean, "sd": sd, "dz": dz, "exploratory_95pct_ci": [mean - margin, mean + margin], "signs": dict(signs)}


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    candidates = {}
    judgments = {}
    errors = []
    for lane in LANES:
        candidates.update(state(HERE / f"candidate-manifest-{lane}-v1.jsonl"))
        judgments.update(state(HERE / f"judge-manifest-{lane}-v1.jsonl"))
    if len(candidates) != 15 or any(row.get("status") != "answered" for row in candidates.values()):
        errors.append("candidate completion mismatch")
    if len(judgments) != 15 or any(row.get("status") != "complete" for row in judgments.values()):
        errors.append("judgment completion mismatch")

    cells = []
    deltas = defaultdict(list)
    by_lane = defaultdict(list)
    by_question = defaultdict(list)
    transitions = Counter()
    targeted = []
    preferences = Counter()
    for lane in LANES:
        for question in QUESTIONS:
            row = judgments[f"output-time-check-card-v1:{lane}:{question}:judge"]
            profiles = row["profiles"]
            scores = {arm: {"aggregate": profiles[arm]["aggregate"], **{name: profiles[arm]["dimensions"][name]["score"] for name in DIMENSIONS}} for arm in ("S0", "K")}
            cell_delta = scores["K"]["aggregate"] - scores["S0"]["aggregate"]
            by_lane[lane].append(cell_delta)
            by_question[question].append(cell_delta)
            for metric in ("aggregate", *DIMENSIONS):
                deltas[metric].append(scores["K"][metric] - scores["S0"][metric])
            old_issues = {item["index"]: item for item in profiles["S0"]["required_issues"]}
            new_issues = {item["index"]: item for item in profiles["K"]["required_issues"]}
            for index in old_issues:
                transitions[(old_issues[index]["status"], new_issues[index]["status"])] += 1
            if question == "H4":
                for target in frozen["targeted_h4_repairs"]:
                    if target["lane"] == lane:
                        targeted.append({
                            "lane": lane,
                            "issue": target["issue"],
                            "s0_status_new_judge": old_issues[target["issue"]]["status"],
                            "k_status": new_issues[target["issue"]]["status"],
                            "k_explanation": new_issues[target["issue"]]["explanation"],
                        })
            preferences[row["preference"]] += 1
            cells.append({"lane": lane, "question": question, "scores": scores, "profiles": profiles, "preference": row["preference"], "comparison": row["comparison"]})

    candidate_resources = []
    for row in candidates.values():
        metrics = row.get("metrics", {})
        candidate_resources.append({
            "lane": row["lane"],
            "question": row["question"],
            "words": row.get("answer_words"),
            "input_tokens": metrics.get("input_tokens"),
            "output_tokens": metrics.get("output_tokens"),
            "latency_ms": row.get("latency_ms"),
            "cost": metrics.get("cost"),
        })

    overall = {metric: paired(values) for metric, values in deltas.items()}
    h4_cells = [cell for cell in cells if cell["question"] == "H4"]
    h4 = paired([cell["scores"]["K"]["aggregate"] - cell["scores"]["S0"]["aggregate"] for cell in h4_cells])
    repaired = sum(item["k_status"] == "correct" for item in targeted)
    gates = {
        "targeted_repairs_pass": repaired >= frozen["gates"]["targeted_h4_repairs"],
        "deepseek_h4_issue_2_pass": next(item for item in targeted if item["lane"] == "deepseek" and item["issue"] == 2)["k_status"] == "correct",
        "h4_points_pass": h4["mean"] >= frozen["gates"]["h4_aggregate_points"],
        "overall_nonnegative_pass": overall["aggregate"]["mean"] >= 0,
        "positive_cells_pass": overall["aggregate"]["signs"].get("positive", 0) >= frozen["gates"]["positive_cells"],
        "manual_error_gate_pending": True,
    }
    report = {
        "version": "output-time-check-card-analysis-v1",
        "validation_errors": errors,
        "cells": cells,
        "overall_k_minus_s0": overall,
        "h4_k_minus_s0": h4,
        "by_lane": {key: paired(value) for key, value in by_lane.items()},
        "by_question": {key: paired(value) for key, value in by_question.items()},
        "preferences": dict(preferences),
        "checklist_transitions": {f"{old}->{new}": count for (old, new), count in sorted(transitions.items())},
        "targeted_h4_repairs": targeted,
        "targeted_h4_repair_count": repaired,
        "gates_before_manual_review": gates,
        "candidate_resources": candidate_resources,
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    status = "PASS" if not errors else "FAIL"
    (HERE / "analysis-v1.log").write_text(f"status={status}\ncells={len(cells)}\ntargeted_repairs={repaired}/5\n", encoding="utf-8")
    print(json.dumps({"status": status, "errors": errors, "overall": overall["aggregate"], "h4": h4, "targeted_repairs": targeted, "gates": gates}, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
