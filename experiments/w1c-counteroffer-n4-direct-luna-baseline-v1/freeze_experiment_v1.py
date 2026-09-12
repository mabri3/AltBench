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
    path = ROOT / relative
    return {"path": relative, "sha256": digest(path)}

def main() -> None:
    qsrc = ROOT / "experiments/w1c-neighbor-oracle-vall-v1/input/questions.json"
    questions = json.loads(qsrc.read_text(encoding="utf-8"))["questions"]
    question = next(q for q in questions if q["id"] == "W1CCOUNTEROFFER-N4")
    ref_rel = "experiments/w1c-counteroffer-derived-neighbor-prompt-loop-v1/v2/private/reference-records/W1CCOUNTEROFFER-N4.json"
    ref = json.loads((ROOT / ref_rel).read_text(encoding="utf-8"))
    frozen = {
        "experiment_id": "w1c-counteroffer-n4-direct-luna-baseline-v1",
        "status": "frozen",
        "version": 1,
        "question_ids": ["W1CCOUNTEROFFER-N4"],
        "questions": {question["id"]: {"matter": question["question"], "fixed_facts": question["facts"], "assumptions": question.get("assumptions", []), "decision_requested": question["decision_requested"]}},
        "candidate_arms": {
            "medium": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
            "max": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "max"},
        },
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "labels": {"W1CCOUNTEROFFER-N4": {"max_label": "Candidate B"}},
        "weights": {"legal_accuracy": 0.30, "material_issue_coverage": 0.25, "practical_usefulness_actionability": 0.20, "source_support_traceability": 0.15, "communication_quality": 0.10},
        "input_limit_characters": 900000,
        "candidate_packet": rec("experiments/w1c-neighbor-oracle-vall-v1/oracle-v1/W1CCOUNTEROFFER-N4/packet.md"),
        "prompts": {
            "core": rec("prompts/core.md"),
            "answer_schema": rec("experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"),
            "judge_rubric": rec("experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md"),
        },
        "evaluator_authority": rec("experiments/jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md"),
        "references": {"W1CCOUNTEROFFER-N4": rec(ref_rel)},
        "required_item_ids": {"W1CCOUNTEROFFER-N4": [x["id"] for x in ref["items"]]},
        "critical_guard_ids": {"W1CCOUNTEROFFER-N4": [x["id"] for x in ref["guards"]]},
        "expected_calls": {"medium_candidate": 1, "max_candidate": 1, "paired_judge": 1},
        "preflight": {"source_coverage_passed": True, "candidate_evaluator_separation_passed": True, "vall_input_excluded": True},
        "frozen_artifacts": {},
    }
    artifacts = {
        "origin-v1.md": "experiments/w1c-counteroffer-n4-direct-luna-baseline-v1/origin-v1.md", "test-protocol-v1.md": "experiments/w1c-counteroffer-n4-direct-luna-baseline-v1/test-protocol-v1.md", "source-coverage-v1.md": "experiments/w1c-counteroffer-n4-direct-luna-baseline-v1/source-coverage-v1.md",
        "question-source": "experiments/w1c-neighbor-oracle-vall-v1/input/questions.json",
        "candidate-packet": "experiments/w1c-neighbor-oracle-vall-v1/oracle-v1/W1CCOUNTEROFFER-N4/packet.md",
        "core-prompt": "prompts/core.md", "answer-schema": "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json",
        "judge-rubric": "experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md",
        "evaluator-authority": "experiments/jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md",
        "private-reference": ref_rel,
    }
    frozen["frozen_artifacts"] = {v: digest(ROOT / v) for v in artifacts.values()}
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "frozen", "question": question["id"], "artifacts": len(artifacts)}, indent=2))

if __name__ == "__main__":
    main()
