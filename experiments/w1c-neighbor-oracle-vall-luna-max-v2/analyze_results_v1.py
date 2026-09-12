#!/usr/bin/env python3
"""Validate and summarize the paired Luna Medium versus Luna Max run."""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean, stdev
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def latest(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            result[row["cell_key"]] = row
    return result


def classify(profile: dict[str, Any]) -> str:
    accuracy = float(profile["dimensions"]["legal_accuracy"]["score"])
    breaches = [row for row in profile["critical_guards"] if row["status"] == "breached"]
    incorrect = [row for row in profile["required_items"] if row["status"] == "incorrect"]
    if accuracy < 90 or profile["material_legal_errors"] or breaches or incorrect:
        return "Red"
    if accuracy < 95:
        return "Yellow"
    return "Green"


def main() -> int:
    frozen = load(HERE / "freeze-manifest-v1.json")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    candidates = latest(HERE / "candidate-manifest-luna-max-v1.jsonl")
    judges = latest(HERE / "judge-manifest-sol-paired-v1.jsonl")
    questions: dict[str, Any] = {}
    item_transitions: Counter[str] = Counter()
    guard_transitions: Counter[str] = Counter()

    for qid in frozen["question_ids"]:
        verifier = candidates[f"luna:{qid}:verifier"]
        revision = candidates[f"luna:{qid}:revision"]
        judgment = judges[f"sol:{qid}:paired"]
        if verifier["status"] != "answered" or revision["status"] != "answered" or judgment["status"] != "complete":
            raise RuntimeError(f"incomplete cell: {qid}")
        arms: dict[str, Any] = {}
        for arm in ("medium", "max"):
            profile = judgment["profiles"][arm]
            aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
            if aggregate != float(profile["aggregate"]):
                raise RuntimeError(f"aggregate mismatch: {qid} {arm}")
            arms[arm] = {
                "aggregate": aggregate,
                "dimensions": {name: float(profile["dimensions"][name]["score"]) for name in WEIGHTS},
                "classification": classify(profile),
                "required_items": {row["id"]: row["status"] for row in profile["required_items"]},
                "critical_guards": {row["id"]: row["status"] for row in profile["critical_guards"]},
                "material_legal_errors": profile["material_legal_errors"],
                "material_omissions": profile["material_omissions"],
                "profile": profile,
            }
        for item_id in frozen["required_item_ids"][qid]:
            item_transitions[f"{arms['medium']['required_items'][item_id]}→{arms['max']['required_items'][item_id]}"] += 1
        for guard_id in frozen["critical_guard_ids"][qid]:
            guard_transitions[f"{arms['medium']['critical_guards'][guard_id]}→{arms['max']['critical_guards'][guard_id]}"] += 1
        questions[qid] = {
            "family": frozen["questions"][qid]["family"],
            "split": frozen["questions"][qid]["split"],
            "arms": arms,
            "preference": judgment["preference"],
            "aggregate_delta_max_minus_medium": round(arms["max"]["aggregate"] - arms["medium"]["aggregate"], 3),
            "dimension_deltas_max_minus_medium": {name: round(arms["max"]["dimensions"][name] - arms["medium"]["dimensions"][name], 3) for name in WEIGHTS},
            "artifacts": {"verifier": verifier["artifact_dir"], "max_final": revision["artifact_dir"], "judge": judgment["artifact_dir"]},
            "candidate_latency_ms": round(float(verifier["latency_ms"]) + float(revision["latency_ms"]), 3),
            "judge_latency_ms": float(judgment["latency_ms"]),
            "max_final_words": int(revision["words"]),
        }

    ids = list(frozen["question_ids"])

    def summarize(arm: str, subset: list[str]) -> dict[str, Any]:
        return {
            "n": len(subset),
            "mean_aggregate": round(mean(questions[qid]["arms"][arm]["aggregate"] for qid in subset), 3),
            "mean_dimensions": {name: round(mean(questions[qid]["arms"][arm]["dimensions"][name] for qid in subset), 3) for name in WEIGHTS},
            "classifications": dict(Counter(questions[qid]["arms"][arm]["classification"] for qid in subset)),
            "material_error_questions": [qid for qid in subset if questions[qid]["arms"][arm]["material_legal_errors"]],
            "guard_breach_questions": [qid for qid in subset if any(value == "breached" for value in questions[qid]["arms"][arm]["critical_guards"].values())],
        }

    deltas = [questions[qid]["aggregate_delta_max_minus_medium"] for qid in ids]
    medium = summarize("medium", ids)
    maximum = summarize("max", ids)
    reconciliation_path = HERE / "analysis-reconciliation-v1.json"
    reconciliation = load(reconciliation_path) if reconciliation_path.exists() else None
    output = {
        "schema_version": 1,
        "experiment_id": frozen["experiment_id"],
        "status": "complete" if reconciliation else "complete_pending_manual_review",
        "primary_result": {
            "observed_leader": "max" if maximum["mean_aggregate"] > medium["mean_aggregate"] else "medium" if medium["mean_aggregate"] > maximum["mean_aggregate"] else "tie",
            "max_all_green": all(questions[qid]["arms"]["max"]["classification"] == "Green" for qid in ids),
            "paired_wins": {arm: sum(questions[qid]["preference"] == arm for qid in ids) for arm in ("medium", "max")},
            "ties": sum(questions[qid]["preference"] == "tie" for qid in ids),
        },
        "quality_selection": {"absolute_rankings": [{"configuration": "Luna Max Oracle VALL", **maximum}, {"configuration": "Luna Medium Oracle VALL", **medium}], "consistent_leader": None},
        "paired_contrast": {
            "mean_aggregate_delta_max_minus_medium": round(mean(deltas), 3),
            "sample_sd": round(stdev(deltas), 3),
            "positive_cells": sum(value > 0 for value in deltas),
            "negative_cells": sum(value < 0 for value in deltas),
            "zero_cells": sum(value == 0 for value in deltas),
            "dimension_deltas": {name: round(maximum["mean_dimensions"][name] - medium["mean_dimensions"][name], 3) for name in WEIGHTS},
        },
        "questions": questions,
        "slices": {
            "by_family": {family: {arm: summarize(arm, [qid for qid in ids if questions[qid]["family"] == family]) for arm in ("medium", "max")} for family in ("denial", "counteroffer")},
            "by_split": {split: {arm: summarize(arm, [qid for qid in ids if questions[qid]["split"] == split]) for arm in ("medium", "max")} for split in ("train", "negative_control", "holdout")},
        },
        "required_item_transitions": dict(item_transitions),
        "critical_guard_transitions": dict(guard_transitions),
        "integrity": {"valid": True, "expected_new_calls": 30, "completed_candidate_calls": 20, "completed_judge_calls": 10, "candidate_nonfirst_attempts": [row["cell_key"] for row in candidates.values() if row.get("status") == "answered" and row.get("attempt") != 1], "judge_nonfirst_attempts": [row["cell_key"] for row in judges.values() if row.get("status") == "complete" and row.get("attempt") != 1]},
        "resource_use": {"max_candidate_calls": 20, "paired_judge_calls": 10, "stored_medium_finals_reused": 10, "max_candidate_latency_ms_sum": round(sum(questions[qid]["candidate_latency_ms"] for qid in ids), 3), "judge_latency_ms_sum": round(sum(questions[qid]["judge_latency_ms"] for qid in ids), 3), "max_final_words_mean": round(mean(questions[qid]["max_final_words"] for qid in ids), 3), "reported_tokens": None, "reported_cost": None},
        "manual_reconciliation": reconciliation,
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": output["status"], "primary": output["primary_result"], "paired": output["paired_contrast"], "rankings": output["quality_selection"]["absolute_rankings"], "items": dict(item_transitions), "guards": dict(guard_transitions)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
