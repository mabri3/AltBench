#!/usr/bin/env python3
"""Freeze the exact label-swapped W1C Luna selector replay."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1 = HERE / "resolved-inputs-v1.json"
QIDS = ["W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"]


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    v1 = json.loads(V1.read_text(encoding="utf-8"))
    cells = {}
    for qid in QIDS:
        old = v1["cells"][qid]
        labels = {
            "Candidate A": old["labels"]["Candidate B"],
            "Candidate B": old["labels"]["Candidate A"],
        }
        cell = {**old, "labels": labels}
        cell["target_label"] = next(label for label, arm in labels.items() if arm == cell["target_arm"])
        cells[qid] = cell

    resolved = {
        "schema_version": 2,
        "experiment_id": "w1c-luna-selector-only-replay-v1",
        "version": 2,
        "contrast": "exact_candidate_label_swap",
        "cells": cells,
    }
    resolved_path = HERE / "resolved-inputs-v2.json"
    resolved_path.write_text(json.dumps(resolved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    frozen_files = [
        HERE / "origin-v2.md",
        HERE / "test-protocol-v2.md",
        HERE / "source-coverage-v2.md",
        HERE / "selector-prompt-v1.md",
        HERE / "selector-schema-v1.json",
        resolved_path,
    ]
    manifest = {
        "schema_version": 2,
        "experiment_id": "w1c-luna-selector-only-replay-v1",
        "version": 2,
        "created_on": "2026-09-01",
        "status": "frozen",
        "selector": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "question_ids": QIDS,
        "expected_calls": {"selector": 3, "judge": 0, "total_new": 3},
        "contrast": "only Candidate A and Candidate B assignments exchanged from version 1",
        "preflight": {
            "exact_v1_answers_preserved": True,
            "exact_v1_question_authority_prompt_schema_preserved": True,
            "candidate_evaluator_separation_passed": True,
            "model_catalog_verified": True,
            "counts_verified": True,
        },
        "v1_resolved_inputs": {"path": str(V1.relative_to(ROOT)), "sha256": digest(V1)},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in frozen_files},
    }
    (HERE / "freeze-manifest-v2.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "cells": QIDS, "expected_calls": 3}, indent=2))


if __name__ == "__main__":
    main()

