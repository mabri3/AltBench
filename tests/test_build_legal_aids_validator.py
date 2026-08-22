from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / ".agents/skills/build-legal-aids/scripts/validate_authored_aids.py"
SPEC = importlib.util.spec_from_file_location("validate_authored_aids", VALIDATOR)
assert SPEC is not None and SPEC.loader is not None
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


def test_machine_readable_question_ids_accept_stable_non_q_prefixes() -> None:
    assert validator.machine_readable_question_ids(
        "`W1C-DENIAL`, `RB-10`, and `Q2`"
    ) == {"W1C-DENIAL", "RB-10", "Q2"}


def _combined_question() -> dict[str, object]:
    return {
        "id": "Q1",
        "legal_regime_ids": ["reg_b", "fcra"],
        "rule_ids": ["R1", "R2", "R3"],
        "casebook_example_ids": ["C1", "C2"],
        "playbook_module_ids": ["P1", "P2", "P3"],
        "packet_ids": ["PK-B", "PK-F", "PK-X"],
        "analysis_paths": [
            {
                "id": "PATH-B",
                "legal_regime_id": "reg_b",
                "decision": "Classify the action under Regulation B.",
                "rule_ids": ["R1"],
                "packet_ids": ["PK-B"],
            },
            {
                "id": "PATH-F",
                "legal_regime_id": "fcra",
                "decision": "Classify the action under FCRA.",
                "rule_ids": ["R2"],
                "packet_ids": ["PK-F"],
            },
        ],
        "cross_regime_interactions": [
            {
                "id": "XI1",
                "path_ids": ["PATH-B", "PATH-F"],
                "relationship": "Regulation B classification does not decide FCRA.",
                "authority_unit_ids": ["A1"],
                "rule_ids": ["R3"],
                "example_ids": ["C1"],
                "playbook_module_ids": ["P3"],
                "packet_ids": ["PK-X"],
            }
        ],
    }


def test_combined_question_requires_independent_paths_and_interaction() -> None:
    errors: list[str] = []
    roles, regimes = validator.validate_path_plan(
        _combined_question(), {"reg_b", "fcra"}, {"A1"}, errors
    )
    assert errors == []
    assert roles == {"PK-B": "analysis", "PK-F": "analysis", "PK-X": "interaction"}
    assert regimes == {
        "PK-B": {"reg_b"},
        "PK-F": {"fcra"},
        "PK-X": {"reg_b", "fcra"},
    }


def test_combined_question_rejects_missing_interaction() -> None:
    question = _combined_question()
    question["cross_regime_interactions"] = []
    errors: list[str] = []
    validator.validate_path_plan(question, {"reg_b", "fcra"}, {"A1"}, errors)
    assert any("requires a cross-regime interaction" in error for error in errors)
