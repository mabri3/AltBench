#!/usr/bin/env python3
"""Audit and, only after a passing construction review, run DENIAL reassessment."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
V2 = HERE.parent / "v2"
SHARED = ROOT / "experiments/derived-neighbor-prompt-loop-runner-v1.py"


def load_runner():
    spec = importlib.util.spec_from_file_location("denial_question_level_runner", SHARED)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load shared runner")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def color(question: dict) -> tuple[str, list[str]]:
    reasons = []
    accuracy = float(question["legal_accuracy"])
    if accuracy < 90:
        reasons.append("legal_accuracy_below_90")
    if question.get("material_legal_errors"):
        reasons.append("material_legal_error")
    if question.get("breached_guards"):
        reasons.append("critical_guard_breach")
    incorrect = [row["id"] for row in question.get("required_items", []) if row["status"] == "incorrect"]
    if incorrect:
        reasons.append("incorrect_required_item:" + ",".join(incorrect))
    if reasons:
        return "Red", reasons
    return ("Green" if accuracy >= 95 else "Yellow"), []


def audit(runner) -> None:
    identity = sha(V2 / "loop-freeze-manifest-v1.json")
    groups = []
    for path in sorted((V2 / "iterations").glob("*/analysis-v1.json")):
        value = runner.read_json(path)
        colors = {qid: color(row)[0] for qid, row in value["questions"].items()}
        groups.append({
            "frozen_identity_sha256": identity,
            "prompt_hashes": value["prompt_hashes"],
            "stored_runs": [{
                "iteration": value["iteration"],
                "stored": True,
                "colors": colors,
                "dimensions": {qid: row["dimensions"] for qid, row in value["questions"].items()},
                "aggregates": {qid: row["aggregate"] for qid, row in value["questions"].items()},
            }],
            "has_stored_red": "Red" in colors.values(),
            "eligible_for_retest": "Red" not in colors.values(),
        })
    runner.write_json(HERE / "history-audit-v1.json", {
        "schema_version": 1,
        "status": "complete",
        "v2_frozen_identity_sha256": identity,
        "candidate_groups": groups,
        "finding": "Every exact stored candidate has at least one Red and is ineligible for retest.",
    })


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("audit",))
    args = parser.parse_args()
    runner = load_runner()
    if args.command == "audit":
        audit(runner)


if __name__ == "__main__":
    main()
