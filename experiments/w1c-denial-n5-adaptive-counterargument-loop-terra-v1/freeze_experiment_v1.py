#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

def digest(relative: str) -> str:
    return sha256((ROOT / relative).read_bytes()).hexdigest()

source_freeze = json.loads((ROOT / "experiments/w1c-neighbor-oracle-vall-luna-max-v2/freeze-manifest-v1.json").read_text())
source_question = source_freeze["questions"]["W1CDENIAL-N5"]
fixed = source_question["fixed_facts"]
facts = fixed[:8]
assumptions = [value.removeprefix("Assumption: ") for value in fixed[8:]]

packet = "experiments/w1c-neighbor-oracle-vall-v1/oracle-v1/W1CDENIAL-N5/packet.md"
draft = source_freeze["drafts"]["W1CDENIAL-N5"]
reference = source_freeze["references"]["W1CDENIAL-N5"]
paths = [
    "experiments/w1c-denial-n5-adaptive-counterargument-loop-terra-v1/origin-v1.md",
    "experiments/w1c-denial-n5-adaptive-counterargument-loop-terra-v1/test-protocol-v1.md",
    "experiments/w1c-denial-n5-adaptive-counterargument-loop-terra-v1/source-coverage-v1.md",
    "experiments/w1c-denial-n5-adaptive-counterargument-loop-terra-v1/run_experiment_v1.py",
    "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-terra-v1/run_experiment_v1.py",
    "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-terra-v1/adaptive-loop-prompt-v1.md",
    "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-terra-v1/counterargument-requirement-v1.md",
    "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-terra-v1/loop-state-schema-v1.json",
    packet,
    draft["path"],
    reference["path"],
    "prompts/core.md",
    "experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md",
    "experiments/jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md",
]

manifest = {
    "experiment_id": "w1c-denial-n5-adaptive-counterargument-loop-terra-v1",
    "status": "frozen",
    "version": 1,
    "question_id": "W1CDENIAL-N5",
    "question": {
        "question": source_question["matter"],
        "facts": facts,
        "assumptions": assumptions,
        "decision_requested": source_question["decision_requested"],
    },
    "efforts": ["medium", "high"],
    "arms": ["adaptive", "counterargument"],
    "candidate_identity": {"provider": "chatgpt", "model": "gpt-5.6-terra"},
    "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
    "minimum_iterations": 6,
    "maximum_iterations": 20,
    "candidate_timeout_seconds": 1200,
    "candidate_packet": {"path": packet, "sha256": digest(packet)},
    "stored_draft": draft,
    "prompts": {
        "core": {"path": "prompts/core.md", "sha256": digest("prompts/core.md")},
        "loop": {"path": paths[5], "sha256": digest(paths[5])},
        "counterargument": {"path": paths[6], "sha256": digest(paths[6])},
        "judge": {"path": paths[12], "sha256": digest(paths[12])},
    },
    "loop_schema": {"path": paths[7], "sha256": digest(paths[7])},
    "evaluator_authority": {"path": paths[13], "sha256": digest(paths[13])},
    "reference": reference,
    "required_item_ids": source_freeze["required_item_ids"]["W1CDENIAL-N5"],
    "critical_guard_ids": source_freeze["critical_guard_ids"]["W1CDENIAL-N5"],
    "weights": {
        "legal_accuracy": 0.3,
        "material_issue_coverage": 0.25,
        "practical_usefulness_actionability": 0.2,
        "source_support_traceability": 0.15,
        "communication_quality": 0.1,
    },
    "blind_label_map": {
        "Candidate A": "medium:counterargument",
        "Candidate B": "high:adaptive",
        "Candidate C": "medium:adaptive",
        "Candidate D": "high:counterargument",
    },
    "blind_pairs": {
        "pair_1": ["Candidate A", "Candidate C"],
        "pair_2": ["Candidate B", "Candidate D"],
    },
    "expected_calls": {"candidate_minimum": 24, "candidate_maximum": 80, "judge": 1},
    "input_limit_characters": 900000,
    "preflight": {
        "source_coverage_passed": True,
        "candidate_evaluator_separation_passed": True,
        "vall_excluded": True,
        "private_controls_excluded": True,
    },
    "frozen_artifacts": {path: digest(path) for path in paths},
    "created_on": "2026-08-24",
    "authorization": "User authorized the three selected Terra ReAct experiments to run in parallel.",
}
(HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"status": "frozen", "artifacts": len(paths), "question": manifest["question_id"]}))
