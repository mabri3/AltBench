from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".agents/skills/build-neighbor-question-set/scripts/validate_neighbor_set.py"
PROMPT_LOOP_SKILL = ROOT / ".agents/skills/prompt-training-loop/SKILL.md"
EXPERIMENT_METHOD = ROOT / "experiments/experiment_methodolgies.md"


def load_module():
    spec = importlib.util.spec_from_file_location("validate_neighbor_set", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validator = load_module()


def write_fixture(tmp_path: Path) -> tuple[Path, Path]:
    questions = {
        "schema_version": 1,
        "seed_question_id": "Q0",
        "questions": [
            {"id": "Q1", "question": "Question one?", "facts": ["Changed fact one."], "assumptions": [], "decision_requested": "Decide one."},
            {"id": "Q2", "question": "Question two?", "facts": ["Changed fact two."], "assumptions": [], "decision_requested": "Decide two."},
            {"id": "Q3", "question": "Question three?", "facts": ["Changed fact three."], "assumptions": [], "decision_requested": "Decide three."},
        ],
    }
    derivations = {
        "schema_version": 1,
        "status": "frozen",
        "seed_question_id": "Q0",
        "reasoning_pattern": "Keep two legal outputs separate.",
        "generator": {"provider": "x", "model": "y", "effort": "z"},
        "questions": [
            {"id": "Q1", "split": "train", "relationship": "same_result", "preserved_features": ["Feature"], "changed_facts": ["Fact"], "authority_ids": ["A1"], "review_status": "experimental_coverage_only"},
            {"id": "Q2", "split": "negative_control", "relationship": "changed_result", "preserved_features": ["Feature"], "changed_facts": ["Fact"], "authority_ids": ["A1"], "review_status": "experimental_coverage_only"},
            {"id": "Q3", "split": "holdout", "relationship": "boundary_shift", "preserved_features": ["Feature"], "changed_facts": ["Fact"], "authority_ids": ["A1"], "review_status": "experimental_coverage_only"},
        ],
    }
    questions_path = tmp_path / "questions.json"
    derivations_path = tmp_path / "derivations.json"
    questions_path.write_text(json.dumps(questions), encoding="utf-8")
    derivations_path.write_text(json.dumps(derivations), encoding="utf-8")
    return questions_path, derivations_path


def test_neighbor_set_validator_accepts_complete_split(tmp_path: Path) -> None:
    questions, derivations = write_fixture(tmp_path)
    result = validator.validate(questions, derivations)
    assert result == {
        "status": "pass",
        "seed_question_id": "Q0",
        "question_count": 3,
        "split_counts": {"train": 1, "negative_control": 1, "holdout": 1},
    }


def test_neighbor_set_validator_rejects_private_leakage(tmp_path: Path) -> None:
    questions, derivations = write_fixture(tmp_path)
    value = json.loads(questions.read_text())
    value["questions"][0]["split"] = "train"
    questions.write_text(json.dumps(value), encoding="utf-8")
    with pytest.raises(ValueError, match="leaks private fields"):
        validator.validate(questions, derivations)


def test_neighbor_set_validator_requires_negative_control(tmp_path: Path) -> None:
    questions, derivations = write_fixture(tmp_path)
    value = json.loads(derivations.read_text())
    value["questions"][1]["split"] = "train"
    derivations.write_text(json.dumps(value), encoding="utf-8")
    with pytest.raises(ValueError, match="missing required split: negative_control"):
        validator.validate(questions, derivations)


def test_prompt_loop_requires_every_dimension_for_every_question() -> None:
    text = PROMPT_LOOP_SKILL.read_text(encoding="utf-8")
    required = [
        "one row per scheduled question",
        "legal accuracy",
        "material issue coverage",
        "practical usefulness",
        "source support",
        "communication quality",
        "weighted aggregate",
        "Green/Yellow/Red status",
    ]
    for phrase in required:
        assert phrase in text


def test_prompt_loop_uses_question_level_green_yellow_red_stability() -> None:
    text = PROMPT_LOOP_SKILL.read_text(encoding="utf-8")
    required = [
        "`Green`: legal accuracy is at least 95",
        "`Yellow`: legal accuracy is 90 through 94",
        "`Red`: legal accuracy is below 90",
        "every scheduled question",
        "question is Green",
        "at least once",
        "every other result is Green or Yellow",
        "average, mean, or median",
        "at least one fresh run",
    ]
    for phrase in required:
        assert phrase in text


def test_prompt_loop_separates_variance_and_escalates_rule_interference() -> None:
    skill_text = PROMPT_LOOP_SKILL.read_text(encoding="utf-8")
    method_text = EXPERIMENT_METHOD.read_text(encoding="utf-8")
    required = [
        "candidate-answer variation and judge variation",
        "byte-identical frozen answers",
        "discrete coordinate search",
        "cross-question interference",
        "process or rule-family router",
        "successive-halving",
        "Do not tune model weights",
        "lawyer-reviewed corpus",
    ]
    for phrase in required:
        assert phrase in skill_text
        assert phrase in method_text


def test_prompt_loop_reviews_prompt_construction_before_testing() -> None:
    skill_text = " ".join(PROMPT_LOOP_SKILL.read_text(encoding="utf-8").split())
    method_text = " ".join(EXPERIMENT_METHOD.read_text(encoding="utf-8").split())
    required = [
        "prompt construction review",
        "desired result first",
        "only useful context",
        "required output clear",
        "important boundaries",
        "conflicting or duplicate instructions",
        "unnecessary process directions",
        "proportionate final check",
        "not another quality score",
        "safe to test",
        "Do not force a rigid template",
    ]
    for phrase in required:
        assert phrase in skill_text
        assert phrase in method_text
