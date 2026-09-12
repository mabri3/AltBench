#!/usr/bin/env python3
"""Validate and summarize the frozen Oracle VALL near-neighbor run."""

from __future__ import annotations

from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean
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


def classify(accuracy: float, errors: list[str], breaches: list[str], incorrect_items: list[str]) -> str:
    if accuracy < 90 or errors or breaches or incorrect_items:
        return "Red"
    if accuracy < 95:
        return "Yellow"
    return "Green"


def main() -> int:
    frozen = load(HERE / "freeze-manifest-v1.json")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    candidates = latest(HERE / "candidate-manifest-luna-v1.jsonl")
    judges = latest(HERE / "judge-manifest-sol-v1.jsonl")
    questions: dict[str, Any] = {}
    item_counts: Counter[str] = Counter()
    guard_counts: Counter[str] = Counter()
    slices: dict[tuple[str, str], list[str]] = defaultdict(list)

    for qid in frozen["question_ids"]:
        verifier = candidates[f"luna:{qid}:verifier"]
        revision = candidates[f"luna:{qid}:revision"]
        judgment = judges[f"sol:{qid}:judge"]
        if verifier["status"] != "answered" or revision["status"] != "answered" or judgment["status"] != "complete":
            raise RuntimeError(f"incomplete cell: {qid}")
        profile = judgment["profile"]
        dimensions = {name: float(profile["dimensions"][name]["score"]) for name in WEIGHTS}
        recomputed = round(sum(dimensions[name] * WEIGHTS[name] for name in WEIGHTS), 3)
        if recomputed != float(judgment["aggregate"]):
            raise RuntimeError(f"aggregate mismatch: {qid}")
        items = {row["id"]: row["status"] for row in profile["required_items"]}
        guards = {row["id"]: row["status"] for row in profile["critical_guards"]}
        if list(items) != frozen["required_item_ids"][qid] or list(guards) != frozen["critical_guard_ids"][qid]:
            raise RuntimeError(f"control order mismatch: {qid}")
        item_counts.update(items.values())
        guard_counts.update(guards.values())
        breaches = [guard_id for guard_id, status in guards.items() if status == "breached"]
        incorrect = [item_id for item_id, status in items.items() if status == "incorrect"]
        color = classify(dimensions["legal_accuracy"], profile["material_legal_errors"], breaches, incorrect)
        family = frozen["questions"][qid]["family"]
        split = frozen["questions"][qid]["split"]
        slices[(family, split)].append(qid)
        questions[qid] = {
            "family": family,
            "split": split,
            "aggregate": recomputed,
            "dimensions": dimensions,
            "classification": color,
            "material_legal_errors": profile["material_legal_errors"],
            "material_omissions": profile["material_omissions"],
            "breached_guards": breaches,
            "incorrect_items": incorrect,
            "required_item_states": items,
            "critical_guard_states": guards,
            "verifier_words": verifier["words"],
            "final_words": revision["words"],
            "candidate_latency_ms": round(float(verifier["latency_ms"]) + float(revision["latency_ms"]), 3),
            "judge_latency_ms": judgment["latency_ms"],
            "artifacts": {"verifier": verifier["artifact_dir"], "final": revision["artifact_dir"], "judge": judgment["artifact_dir"]},
        }

    def summarize(ids: list[str]) -> dict[str, Any]:
        return {
            "questions": ids,
            "n": len(ids),
            "mean_aggregate": round(mean(questions[qid]["aggregate"] for qid in ids), 3),
            "mean_dimensions": {name: round(mean(questions[qid]["dimensions"][name] for qid in ids), 3) for name in WEIGHTS},
            "minimum_accuracy": min(questions[qid]["dimensions"]["legal_accuracy"] for qid in ids),
            "classifications": dict(Counter(questions[qid]["classification"] for qid in ids)),
            "material_error_questions": [qid for qid in ids if questions[qid]["material_legal_errors"]],
            "guard_breach_questions": [qid for qid in ids if questions[qid]["breached_guards"]],
        }

    all_ids = list(frozen["question_ids"])
    candidate_attempt_rows = [json.loads(line) for line in (HERE / "candidate-manifest-luna-v1.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    judge_attempt_rows = [json.loads(line) for line in (HERE / "judge-manifest-sol-v1.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    reconciliation_path = HERE / "analysis-reconciliation-v1.json"
    reconciliation = load(reconciliation_path) if reconciliation_path.exists() else None
    output = {
        "schema_version": 1,
        "experiment_id": frozen["experiment_id"],
        "status": "complete" if reconciliation else "complete_pending_manual_review",
        "primary_result": {
            "all_green_hypothesis_passed": all(questions[qid]["classification"] == "Green" for qid in all_ids),
            "green_questions": [qid for qid in all_ids if questions[qid]["classification"] == "Green"],
            "yellow_questions": [qid for qid in all_ids if questions[qid]["classification"] == "Yellow"],
            "red_questions": [qid for qid in all_ids if questions[qid]["classification"] == "Red"],
        },
        "quality_selection": {
            "target_population": "ten stored experimental-coverage-only Wave 1C denial and counteroffer neighbors",
            "absolute_rankings": [{"configuration": "Luna Medium Oracle VALL", **summarize(all_ids)}],
            "dimension_profiles": summarize(all_ids)["mean_dimensions"],
            "observed_leader": None,
            "consistent_leader": None,
            "note": "One-arm absolute adequacy test; no comparative leader claim.",
        },
        "questions": questions,
        "slices": {
            "by_family": {family: summarize([qid for qid in all_ids if questions[qid]["family"] == family]) for family in ("denial", "counteroffer")},
            "by_split": {split: summarize([qid for qid in all_ids if questions[qid]["split"] == split]) for split in ("train", "negative_control", "holdout")},
            "by_family_and_split": {f"{family}:{split}": summarize(ids) for (family, split), ids in slices.items()},
        },
        "integrity": {
            "valid": True,
            "errors": [],
            "expected_successful_calls": 30,
            "completed_candidate_calls": sum(row.get("status") == "answered" for row in candidate_attempt_rows),
            "completed_judge_calls": sum(row.get("status") == "complete" for row in judge_attempt_rows),
            "candidate_nonfirst_attempts": [row["cell_key"] for row in candidate_attempt_rows if row.get("status") == "answered" and row["attempt"] != 1],
            "judge_nonfirst_attempts": [row["cell_key"] for row in judge_attempt_rows if row.get("status") == "complete" and row["attempt"] != 1],
            "candidate_errors": [row for row in candidate_attempt_rows if row.get("status") not in {"started", "answered"}],
            "judge_errors": [row for row in judge_attempt_rows if row.get("status") not in {"started", "complete"}],
        },
        "contrasts": [],
        "required_item_states": dict(item_counts),
        "critical_guard_states": dict(guard_counts),
        "resource_use": {
            "stored_drafts_reused": 10,
            "candidate_calls": 20,
            "judge_calls": 10,
            "candidate_latency_ms_sum": round(sum(row["candidate_latency_ms"] for row in questions.values()), 3),
            "judge_latency_ms_sum": round(sum(row["judge_latency_ms"] for row in questions.values()), 3),
            "candidate_final_words_mean": round(mean(row["final_words"] for row in questions.values()), 3),
            "candidate_final_words_range": [min(row["final_words"] for row in questions.values()), max(row["final_words"] for row in questions.values())],
            "reported_tokens": None,
            "reported_cost": None,
        },
        "manual_reconciliation": reconciliation,
        "hypothesis_disposition": [{
            "hypothesis": "All ten Oracle VALL answers are Green.",
            "status": "falsified_after_manual_review" if reconciliation else "falsified_by_automated_evaluation",
            "manual_review_pending": reconciliation is None,
        }],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": output["status"], "primary": output["primary_result"], "overall": summarize(all_ids), "items": dict(item_counts), "guards": dict(guard_counts)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
