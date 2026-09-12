#!/usr/bin/env python3
"""Analyze frozen selector outputs without new model calls."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
from statistics import mean


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def latest(path: Path) -> dict[str, dict]:
    rows: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            rows[row["cell_key"]] = row
    return rows


def weighted_profile(cells: dict, arm_by_qid: dict[str, str]) -> dict:
    names = [
        "legal_accuracy",
        "material_issue_coverage",
        "practical_usefulness_actionability",
        "source_support_traceability",
        "communication_quality",
    ]
    aggregates = [cells[qid]["prior_scores"][arm] for qid, arm in arm_by_qid.items()]
    dimensions = {
        name: mean(cells[qid]["prior_dimensions"][arm][name] for qid, arm in arm_by_qid.items())
        for name in names
    }
    return {
        "aggregate": round(mean(aggregates), 3),
        "dimensions": {name: round(value, 3) for name, value in dimensions.items()},
    }


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen input changed: {relative}")
    resolved = json.loads((HERE / "resolved-inputs-v1.json").read_text(encoding="utf-8"))
    rows = latest(HERE / "selector-manifest-luna-v1.jsonl")
    selections = {}
    for qid, cell in resolved["cells"].items():
        row = rows.get(f"luna:{qid}:selector")
        if not row or row["status"] != "selected":
            raise RuntimeError(f"missing usable selection: {qid}")
        selections[qid] = {
            "selected_label": row["selected_label"],
            "selected_arm": row["selected_arm"],
            "target_arm": cell["target_arm"],
            "target_match": row["selected_arm"] == cell["target_arm"],
            "reasoning": row["reasoning"],
            "latency_ms": row["latency_ms"],
        }
    selected_arms = {qid: row["selected_arm"] for qid, row in selections.items()}
    target_arms = {qid: cell["target_arm"] for qid, cell in resolved["cells"].items()}
    control_arms = {qid: "control" for qid in resolved["cells"]}
    statement_arms = {qid: "statement_a" for qid in resolved["cells"]}
    correct = sum(row["target_match"] for row in selections.values())
    output = {
        "schema_version": 1,
        "experiment_id": "w1c-luna-selector-only-replay-v1",
        "status": "complete",
        "primary_result": {
            "target_matches": correct,
            "cells": 3,
            "accuracy": round(correct / 3, 3),
            "advances": correct == 3,
        },
        "selections": selections,
        "reused_quality_profiles": {
            "per_cell_target": weighted_profile(resolved["cells"], target_arms),
            "selector_selected": weighted_profile(resolved["cells"], selected_arms),
            "always_control": weighted_profile(resolved["cells"], control_arms),
            "always_statement_a": weighted_profile(resolved["cells"], statement_arms),
        },
        "integrity": {
            "valid": True,
            "new_selector_calls": 3,
            "new_judge_calls": 0,
            "missing_cells": 0,
            "retries": sum(1 for row in rows.values() if row.get("attempt", 1) > 1),
        },
        "resource_use": {
            "selector_latency_ms": round(sum(row["latency_ms"] for row in selections.values()), 3),
            "reported_tokens": "provider dependent",
            "new_judge_calls": 0,
        },
        "limits": [
            "Three repeated matters and one selector sample per matter.",
            "Prior scores are reused by exact answer hash; no new judge calibration was added.",
            "The target label is not perfectly balanced because there are three cells.",
            "Model judgment is not lawyer-reviewed legal truth.",
        ],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(output["primary_result"], indent=2))


if __name__ == "__main__":
    main()

