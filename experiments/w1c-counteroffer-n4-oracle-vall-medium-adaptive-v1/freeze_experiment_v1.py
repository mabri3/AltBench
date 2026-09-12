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
    q = next(x for x in json.loads((ROOT / qrel).read_text())["questions"] if x["id"] == "W1CCOUNTEROFFER-N4")
    refrel = "experiments/w1c-counteroffer-derived-neighbor-prompt-loop-v1/v2/private/reference-records/W1CCOUNTEROFFER-N4.json"
    ref = json.loads((ROOT / refrel).read_text())
    old = "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-v1/"
    here = "experiments/w1c-counteroffer-n4-oracle-vall-medium-adaptive-v1/"
    paths = [here + x for x in ("origin-v1.md", "test-protocol-v1.md", "source-coverage-v1.md")]
    paths += [qrel, refrel, "prompts/core.md", old + "adaptive-loop-prompt-v1.md", old + "loop-state-schema-v1.json",
              "experiments/w1c-neighbor-oracle-vall-v1/candidate/packets/W1CCOUNTEROFFER-N4.md",
              old + "run-v1/candidate/medium/adaptive/final-answer.md",
              "experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md",
              "experiments/jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md"]
    frozen = {
        "experiment_id": "w1c-counteroffer-n4-oracle-vall-medium-adaptive-v1", "status": "frozen", "version": 1,
        "question_id": q["id"], "question": {k: q.get(k, []) for k in ("question", "facts", "assumptions", "decision_requested")},
        "candidate_identity": {"provider": "chatgpt", "model": "gpt-5.6-luna"}, "effort": "medium",
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "minimum_iterations": 6, "maximum_iterations": 20, "candidate_timeout_seconds": 1200,
        "candidate_packet": rec("experiments/w1c-neighbor-oracle-vall-v1/candidate/packets/W1CCOUNTEROFFER-N4.md"),
        "control_answer": rec(old + "run-v1/candidate/medium/adaptive/final-answer.md"),
        "prompts": {"core": rec("prompts/core.md"), "loop": rec(old + "adaptive-loop-prompt-v1.md"), "judge": rec("experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md")},
        "loop_schema": rec(old + "loop-state-schema-v1.json"),
        "evaluator_authority": rec("experiments/jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md"), "reference": rec(refrel),
        "required_item_ids": [x["id"] for x in ref["items"]], "critical_guard_ids": [x["id"] for x in ref["guards"]],
        "weights": {"legal_accuracy": .30, "material_issue_coverage": .25, "practical_usefulness_actionability": .20, "source_support_traceability": .15, "communication_quality": .10},
        "blind_label_map": {"Candidate A": "control", "Candidate B": "oracle_vall_adaptive"},
        "expected_calls": {"candidate_minimum": 6, "candidate_maximum": 20, "judge": 1}, "input_limit_characters": 900000,
        "preflight": {"source_coverage_passed": True, "candidate_evaluator_separation_passed": True, "exact_vall_packet": True, "private_controls_excluded": True},
        "frozen_artifacts": {p: digest(ROOT / p) for p in paths},
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "frozen", "candidate_calls": "6-20", "judge_calls": 1}, indent=2))

if __name__ == "__main__": main()
