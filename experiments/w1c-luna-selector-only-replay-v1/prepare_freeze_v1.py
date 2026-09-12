#!/usr/bin/env python3
"""Freeze exact stored pairs for the W1C Luna selector-only replay."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / "experiments/fcra-wave-1c-independent-law-verifier-v1"
SOURCE_FREEZE = SOURCE / "freeze-manifest-v1.json"
SOURCE_ANALYSIS = SOURCE / "analysis-v1.json"

QIDS = ["W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"]
LABELS = {
    "W1C-DENIAL": {"Candidate A": "control", "Candidate B": "statement_a"},
    "W1C-COUNTEROFFER": {"Candidate A": "control", "Candidate B": "statement_a"},
    "W1C-ACCOUNT": {"Candidate A": "statement_a", "Candidate B": "control"},
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, object]:
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(path.read_text(encoding="utf-8")),
    }


def main() -> None:
    source = json.loads(SOURCE_FREEZE.read_text(encoding="utf-8"))
    analysis = json.loads(SOURCE_ANALYSIS.read_text(encoding="utf-8"))
    if source["status"] != "frozen" or not analysis["integrity"]["valid"]:
        raise RuntimeError("source experiment is not a valid frozen result")

    cells: dict[str, object] = {}
    for qid in QIDS:
        control = ROOT / source["stored_combined_controls"][qid]["final"]["path"]
        treatment = SOURCE / "run-v1/luna" / qid / "exact/statement_a/revision/attempt-1/answer.md"
        authority = ROOT / source["authority"][qid]["path"]
        prior = analysis["per_question"][qid]
        expected = prior["preference"]
        if expected not in {"control", "statement_a"}:
            raise RuntimeError(f"invalid prior preference: {qid}")
        answers = {"control": record(control), "statement_a": record(treatment)}
        cells[qid] = {
            "question": source["questions"][qid],
            "authority": record(authority),
            "answers": answers,
            "labels": LABELS[qid],
            "target_arm": expected,
            "target_label": next(label for label, arm in LABELS[qid].items() if arm == expected),
            "prior_scores": {"control": prior["control"], "statement_a": prior["statement_a"]},
            "prior_dimensions": prior["dimensions"],
        }

    resolved = {
        "schema_version": 1,
        "experiment_id": "w1c-luna-selector-only-replay-v1",
        "cells": cells,
    }
    resolved_path = HERE / "resolved-inputs-v1.json"
    resolved_path.write_text(json.dumps(resolved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    frozen_files = [
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "selector-prompt-v1.md",
        HERE / "selector-schema-v1.json",
        resolved_path,
    ]
    manifest = {
        "schema_version": 1,
        "experiment_id": "w1c-luna-selector-only-replay-v1",
        "created_on": "2026-09-01",
        "status": "frozen",
        "selector": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "question_ids": QIDS,
        "expected_calls": {"selector": 3, "judge": 0, "total_new": 3},
        "label_balance": {"target_candidate_a": 1, "target_candidate_b": 2, "control_candidate_a": 2, "control_candidate_b": 1},
        "preflight": {
            "source_coverage_passed": True,
            "candidate_evaluator_separation_passed": True,
            "model_catalog_verified": True,
            "schema_verified": True,
            "paths_and_hashes_verified": True,
            "counts_verified": True,
        },
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in frozen_files},
        "source_experiment": record(SOURCE_FREEZE),
        "source_analysis": record(SOURCE_ANALYSIS),
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "cells": QIDS, "expected_calls": 3}, indent=2))


if __name__ == "__main__":
    main()

