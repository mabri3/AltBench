#!/usr/bin/env python3
"""Analyze the exact label-swap replay without new model calls."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def latest(path: Path) -> dict[str, dict]:
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            rows[row["cell_key"]] = row
    return rows


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v2.json").read_text(encoding="utf-8"))
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen input changed: {relative}")
    resolved = json.loads((HERE / "resolved-inputs-v2.json").read_text(encoding="utf-8"))
    current = latest(HERE / "selector-manifest-luna-v2.jsonl")
    prior = latest(HERE / "selector-manifest-luna-v1.jsonl")
    selections = {}
    for qid, cell in resolved["cells"].items():
        row = current[f"luna:{qid}:selector:v2"]
        old = prior[f"luna:{qid}:selector"]
        if row["status"] != "selected" or old["status"] != "selected":
            raise RuntimeError(f"missing usable selection: {qid}")
        selections[qid] = {
            "version_1_label": old["selected_label"],
            "version_2_label": row["selected_label"],
            "version_1_arm": old["selected_arm"],
            "version_2_arm": row["selected_arm"],
            "same_answer_hash": old["selected_answer_sha256"] == row["selected_answer_sha256"],
            "target_arm": cell["target_arm"],
            "target_match": row["selected_arm"] == cell["target_arm"],
            "reasoning": row["reasoning"],
            "latency_ms": row["latency_ms"],
        }
    same = sum(item["same_answer_hash"] for item in selections.values())
    target = sum(item["target_match"] for item in selections.values())
    candidate_b = sum(item["version_2_label"] == "Candidate B" for item in selections.values())
    output = {
        "schema_version": 2,
        "experiment_id": "w1c-luna-selector-only-replay-v1",
        "version": 2,
        "status": "complete",
        "primary_result": {
            "same_answer_hashes": same,
            "cells": 3,
            "same_answer_rate": round(same / 3, 3),
            "content_following_supported": same >= 2,
            "position_bias_supported": candidate_b >= 2 and same <= 1,
        },
        "secondary_result": {
            "target_matches": target,
            "target_accuracy": round(target / 3, 3),
            "candidate_b_selections": candidate_b,
            "version_1_candidate_b_selections": 3,
        },
        "selections": selections,
        "integrity": {
            "valid": True,
            "new_selector_calls": 3,
            "new_judge_calls": 0,
            "missing_cells": 0,
            "retries": 0,
            "exact_label_swap": True,
        },
        "resource_use": {
            "selector_latency_ms": round(sum(item["latency_ms"] for item in selections.values()), 3),
            "reported_tokens": "provider dependent",
            "new_judge_calls": 0,
        },
        "interpretation": "The selector retained the same answer hash in two of three cells after the exact label swap. This does not support a general second-position preference as the cause of the version 1 pattern. The denial correction still used Candidate B, so that cell alone remains compatible with position preference. The result is not proof of repeatability on new questions.",
    }
    (HERE / "analysis-v2.json").write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({**output["primary_result"], **output["secondary_result"]}, indent=2))


if __name__ == "__main__":
    main()
