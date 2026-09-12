#!/usr/bin/env python3
"""Build the representative Wave 1C calibration corpus and stored-run fixture."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
COMPACT = ROOT / "experiments/w1c-compact-evaluator-package-v1"
REPLICATION = ROOT / "experiments/jit-v6-v17-answerable-rest-replication-v1"

FINDINGS = {
    ("W1C-DENIAL", "new_gemini_jit"): ["DENIAL_FOUR_REASON_CAP"],
    ("W1C-DENIAL", "prior_isolated"): ["DENIAL_RELEASE_HOLD"],
    ("W1C-COUNTEROFFER", "new_gemini_jit"): ["COUNTER_FCRA_REJECTION"],
    ("W1C-COUNTEROFFER", "new_luna_jit"): ["COUNTER_UNSAFE_ALTERNATIVES"],
    ("W1C-COUNTEROFFER", "prior_isolated"): ["COUNTER_TIMING_OPTIONAL_FCRA"],
    ("RB-02", "new_luna_jit"): ["RB02_CONDITIONAL_REOPEN"],
    ("FCRA-AN-01", "new_gemini_jit"): ["FCRA_PROVIDER_RETENTION_PERMISSION"],
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_new(path: Path, value: dict[str, object]) -> None:
    if path.exists():
        raise SystemExit(f"refusing to overwrite {path}")
    path.write_text(json.dumps(value, indent=2) + "\n")


def completed_compact_rows() -> dict[tuple[int, str], dict[str, object]]:
    rows: dict[tuple[int, str], dict[str, object]] = {}
    for line in (COMPACT / "judge-manifest-sol-v1.jsonl").read_text().splitlines():
        row = json.loads(line)
        if row.get("condition") == "compact_key" and row.get("status") == "complete":
            rows[(int(row["repetition"]), str(row["question"]))] = row
    if len(rows) != 8:
        raise SystemExit(f"expected 8 completed compact-key cells, found {len(rows)}")
    return rows


def main() -> None:
    freeze = json.loads((COMPACT / "freeze-manifest-v1.json").read_text())
    legacy = json.loads((REPLICATION / "analysis-v1.json").read_text())["per_matter"]
    adjudication = json.loads((COMPACT / "adjudication-v1.json").read_text())
    evaluator_id = "stored-compact-key-sol-medium-v1"
    questions = []
    for question_id, ranking in adjudication["ordering"].items():
        answers = []
        for answer_id, record in freeze["selected_answers"][question_id].items():
            answer_path = ROOT / record["path"]
            if sha256(answer_path) != record["sha256"]:
                raise SystemExit(f"answer hash mismatch: {answer_path}")
            answers.append(
                {
                    "answer_id": answer_id,
                    "path": record["path"],
                    "sha256": record["sha256"],
                    "legacy_score": legacy[question_id]["scores"][answer_id],
                    "material_finding_ids": FINDINGS.get((question_id, answer_id), []),
                }
            )
        questions.append(
            {
                "question_id": question_id,
                "baseline_ranking": ranking,
                "answers": answers,
            }
        )
    manifest = {
        "schema_version": 1,
        "status": "frozen",
        "corpus_id": "w1c-representative-12-answer-corpus-v1",
        "evaluator_id": evaluator_id,
        "answer_root": "../..",
        "score_band_cutoffs": [80, 90],
        "gates": {
            "max_mean_absolute_score_error": 5.0,
            "max_absolute_mean_score_bias": 3.0,
            "min_score_band_agreement": 0.9,
            "min_spearman_correlation": 0.9,
            "min_pairwise_rank_agreement": 0.9,
            "min_winner_agreement": 1.0,
            "min_material_finding_recall": 1.0,
            "max_false_material_findings": 0,
            "max_repeat_mean_absolute_score_change": 3.0,
            "min_repeat_score_band_agreement": 0.95,
            "min_repeat_pairwise_rank_agreement": 0.95,
            "min_repeat_winner_agreement": 1.0,
            "min_repeat_finding_set_agreement": 1.0
        },
        "questions": questions,
        "provenance": {
            "legacy_scores": str((REPLICATION / "analysis-v1.json").relative_to(ROOT)),
            "adjudicated_order_and_findings": str((COMPACT / "adjudication-v1.json").relative_to(ROOT)),
            "stored_results": str((COMPACT / "judge-manifest-sol-v1.jsonl").relative_to(ROOT)),
            "note": "Legacy scores anchor scale. Source-reviewed adjudication anchors ranking and material findings."
        }
    }
    write_new(HERE / "calibration-manifest-v1.json", manifest)

    rows = completed_compact_rows()
    for repetition in (1, 2):
        result_questions = []
        for question in questions:
            question_id = question["question_id"]
            row = rows[(repetition, question_id)]
            result_answers = []
            for answer in question["answers"]:
                answer_id = answer["answer_id"]
                found = list(answer["material_finding_ids"])
                if repetition == 1 and (question_id, answer_id) == ("RB-02", "prior_isolated"):
                    found.append("RB02_OVERSEVERITY_CAUTION")
                result_answers.append(
                    {
                        "answer_id": answer_id,
                        "aggregate": row["profiles"][answer_id]["aggregate"],
                        "material_finding_ids": found,
                    }
                )
            result_questions.append(
                {
                    "question_id": question_id,
                    "ranking": row["ranking"],
                    "answers": result_answers,
                }
            )
        result = {
            "schema_version": 1,
            "evaluator_id": evaluator_id,
            "repetition": repetition,
            "questions": result_questions,
            "provenance": {
                "condition": "compact_key",
                "manual_finding_normalization": str((COMPACT / "adjudication-analysis-v1.json").relative_to(ROOT)),
            },
        }
        write_new(HERE / f"stored-compact-key-repetition-{repetition}.json", result)
    print(json.dumps({"status": "built", "questions": 4, "answers": 12, "stored_cells": 8}, indent=2))


if __name__ == "__main__":
    main()
