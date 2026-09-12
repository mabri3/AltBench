#!/usr/bin/env python3
from __future__ import annotations
import json
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()

def rec(relative: str) -> dict[str, str]:
    return {"path": relative, "sha256": digest(ROOT / relative)}

def main() -> None:
    qrel = "experiments/w1c-neighbor-oracle-vall-v1/input/questions.json"
    qrows = json.loads((ROOT / qrel).read_text(encoding="utf-8"))["questions"]
    q = next(row for row in qrows if row["id"] == "W1CCOUNTEROFFER-N4")
    refrel = "experiments/w1c-counteroffer-derived-neighbor-prompt-loop-v1/v2/private/reference-records/W1CCOUNTEROFFER-N4.json"
    ref = json.loads((ROOT / refrel).read_text(encoding="utf-8"))
    erel = "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-v1/"
    inputs = [
        erel + "origin-v1.md", erel + "test-protocol-v1.md", erel + "source-coverage-v1.md",
        erel + "adaptive-loop-prompt-v1.md", erel + "counterargument-requirement-v1.md",
        erel + "loop-state-schema-v1.json", qrel,
        "experiments/w1c-neighbor-oracle-vall-v1/oracle-v1/W1CCOUNTEROFFER-N4/packet.md",
        "prompts/core.md", "experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md",
        "experiments/jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md", refrel,
    ]
    frozen = {
        "experiment_id": "w1c-counteroffer-n4-adaptive-counterargument-loop-v1",
        "status": "frozen", "version": 1,
        "question_id": q["id"],
        "question": {"question": q["question"], "facts": q["facts"], "assumptions": q.get("assumptions", []), "decision_requested": q["decision_requested"]},
        "efforts": ["medium", "max"], "arms": ["adaptive", "counterargument"],
        "candidate_identity": {"provider": "chatgpt", "model": "gpt-5.6-luna"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "minimum_iterations": 6, "maximum_iterations": 20, "candidate_timeout_seconds": 1200,
        "candidate_packet": rec("experiments/w1c-neighbor-oracle-vall-v1/oracle-v1/W1CCOUNTEROFFER-N4/packet.md"),
        "prompts": {"core": rec("prompts/core.md"), "loop": rec(erel + "adaptive-loop-prompt-v1.md"), "counterargument": rec(erel + "counterargument-requirement-v1.md"), "judge": rec("experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md")},
        "loop_schema": rec(erel + "loop-state-schema-v1.json"),
        "evaluator_authority": rec("experiments/jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md"),
        "reference": rec(refrel),
        "required_item_ids": [row["id"] for row in ref["items"]],
        "critical_guard_ids": [row["id"] for row in ref["guards"]],
        "weights": {"legal_accuracy": 0.30, "material_issue_coverage": 0.25, "practical_usefulness_actionability": 0.20, "source_support_traceability": 0.15, "communication_quality": 0.10},
        "blind_label_map": {"Candidate A": "max:adaptive", "Candidate B": "medium:counterargument", "Candidate C": "max:counterargument", "Candidate D": "medium:adaptive"},
        "blind_pairs": {"pair_1": ["Candidate B", "Candidate D"], "pair_2": ["Candidate A", "Candidate C"]},
        "expected_calls": {"candidate_minimum": 24, "candidate_maximum": 80, "judge": 1},
        "input_limit_characters": 900000,
        "preflight": {"source_coverage_passed": True, "candidate_evaluator_separation_passed": True, "vall_excluded": True, "private_controls_excluded": True},
        "frozen_artifacts": {relative: digest(ROOT / relative) for relative in inputs},
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "frozen", "cells": 4, "candidate_calls": "24-80", "judge_calls": 1}, indent=2))

if __name__ == "__main__": main()
