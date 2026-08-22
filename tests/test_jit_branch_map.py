from __future__ import annotations

import json
from pathlib import Path

from altbench.contracts import MemoryView, ModelCallResult, ModelChoice, RunState, StageContext
from altbench.jit_branch_map import (
    BranchMapFact,
    BranchMapInput,
    BranchMapSource,
    JitBranchMapCompiler,
    JitBranchMapStage,
    branch_map_schema,
    render_branch_map_handoff,
)


def _request() -> BranchMapInput:
    return BranchMapInput(
        question="May the issuer review this account?",
        facts=(BranchMapFact("F1", "The issuer reviewed an active account."),),
        sources=(BranchMapSource(
            "S1", "FCRA", "statute", "15 U.S.C. § 1681b(a)(3)(A)",
            "packet#A25", "review or collection of an account of the consumer",
        ),),
        source_boundary="Use only S1.",
    )


def _map() -> dict[str, object]:
    return {
        "schema_version": "jit_branch_map.v3",
        "issues": [{
            "legal_question": "Was account review permitted?",
            "branches": [{
                "test": "Was the report used to review an account?",
                "rule": "The supplied provision permits review of an account.",
                "source_ids": ["S1"],
                "fact_ids": ["F1"],
                "assessment": "F1 states that the issuer reviewed an active account.",
                "missing_information": [],
            }],
        }],
        "connections": [],
        "gaps": [],
        "answer_checks": ["State the supported account-review purpose."],
    }


class FixtureModel:
    choice = ModelChoice("fixture", "small", "default")

    def __init__(self, output: str):
        self.output = output
        self.messages = None
        self.schema = None

    def call(self, messages, schema=None):
        self.messages = messages
        self.schema = schema
        return ModelCallResult(self.output, {"latency_ms": 2}, ("fixture",))


def test_compiler_has_explicit_input_output_and_checks_references() -> None:
    model = FixtureModel(json.dumps(_map()))
    result = JitBranchMapCompiler(model, "Generic map prompt").compile(_request())

    assert result.valid
    assert result.map == _map()
    assert result.metrics == {"latency_ms": 2}
    assert model.schema == branch_map_schema()
    assert "packet#A25" in model.messages[1]["content"]


def test_unknown_references_are_recorded_without_blocking_readable_output() -> None:
    value = _map()
    branch = value["issues"][0]["branches"][0]
    branch["source_ids"] = ["S9"]
    branch["fact_ids"] = ["F9"]
    raw = json.dumps(value)

    result = JitBranchMapCompiler(FixtureModel(raw), "Prompt").compile(_request())

    assert result.valid
    assert result.raw_output == raw
    assert result.map == value
    assert result.validation_errors == ()
    assert result.reference_warnings == (
        "map references unknown sources: S9",
        "map references unknown facts: F9",
    )


def test_gaps_have_separate_source_and_fact_references() -> None:
    value = _map()
    value["gaps"] = [{
        "description": "The supplied facts do not identify the score model.",
        "source_ids": ["S1"],
        "fact_ids": ["F1"],
    }]

    result = JitBranchMapCompiler(FixtureModel(json.dumps(value)), "Prompt").compile(_request())

    assert result.valid
    gap_schema = branch_map_schema()["properties"]["gaps"]["items"]
    assert gap_schema["required"] == ["description", "source_ids", "fact_ids"]


def test_source_wording_is_not_a_rejection_gate() -> None:
    value = _map()
    value["issues"][0]["branches"][0]["rule"] = "A useful paraphrase, checked by source ID."

    assert JitBranchMapCompiler(FixtureModel(json.dumps(value)), "Prompt").compile(_request()).valid


def test_empty_issue_is_not_usable() -> None:
    value = _map()
    value["issues"][0]["branches"] = []

    result = JitBranchMapCompiler(FixtureModel(json.dumps(value)), "Prompt").compile(_request())

    assert result.validation_errors == ("issues[0].branches must contain at least one item",)


def test_malformed_output_is_preserved_and_not_exposed_as_stage_notes() -> None:
    compiler = JitBranchMapCompiler(FixtureModel("useful but not JSON"), "Prompt")
    stage = JitBranchMapStage(compiler, lambda context: _request())
    result = stage.run(StageContext(
        "jit_branch_map", "unused", RunState("r1", "staged", "Question", {}), MemoryView("")
    ))

    assert result.notes == ()
    assert result.raw_output == "useful but not JSON"
    assert "not valid JSON" in result.operation_errors[0]


def test_valid_map_can_flow_through_the_opt_in_stage_adapter() -> None:
    stage = JitBranchMapStage(
        JitBranchMapCompiler(FixtureModel(json.dumps(_map())), "Prompt"),
        lambda context: _request(),
    )
    result = stage.run(StageContext(
        "jit_branch_map", "unused", RunState("r1", "staged", "Question", {}), MemoryView("")
    ))

    assert len(result.notes) == 1
    assert json.loads(result.notes[0].split("\n", 1)[1]) == _map()
    assert result.operation_errors == ()


def test_map_with_reference_warnings_still_flows_through_stage_adapter() -> None:
    value = _map()
    value["issues"][0]["branches"][0]["source_ids"] = ["S9"]
    stage = JitBranchMapStage(
        JitBranchMapCompiler(FixtureModel(json.dumps(value)), "Prompt"),
        lambda context: _request(),
    )

    result = stage.run(StageContext(
        "jit_branch_map", "unused", RunState("r1", "staged", "Question", {}), MemoryView("")
    ))

    assert len(result.notes) == 1
    assert result.operation_errors == ("map references unknown sources: S9",)


def test_unusable_map_has_a_best_effort_revision_handoff() -> None:
    malformed = render_branch_map_handoff(None, "useful but not JSON", ("parse failed",))
    empty = render_branch_map_handoff(None, "", ("empty output",))

    assert "useful but not JSON" in malformed
    assert "not authority" in malformed
    assert "complete the answer" in empty.lower()
    assert "empty output" in empty


def test_schema_and_prompt_are_generic() -> None:
    serialized = json.dumps(branch_map_schema())
    assert "support_quotes" not in serialized
    assert "1681" not in serialized
    assert "Regulation B" not in serialized


def test_jit_revision_prompt_requires_complete_map_handoff() -> None:
    prompt = (Path(__file__).resolve().parents[1] / "prompts/jit-branch-map-revision-v16.md").read_text()
    normalized = " ".join(prompt.split())

    for required in (
        "JIT branch map",
        "every issue",
        "every branch",
        "answer_checks",
        "not authority",
        "complete final answer",
        "conclusion, duty, exception, notice, product action, or stated uncertainty",
        "Use the JIT branch map as the complete review checklist for the final answer.",
        "do not silently weaken a supported conclusion",
        "evaluate and write each branch separately",
        "Uncertainty or missing facts in a different branch must not qualify it",
        "Do not merge citations or conditions across branches",
        "Preserve bounded legal mechanics exactly",
        "number, cap, ordering rule, deadline, exception, conditional extension",
        "Do not replace an enumerated list with an umbrella term",
        "one short legal-analysis paragraph for every map `legal_question`",
        "in the map's order and before any recommendations",
        "Do not place a map issue only in questions, checks, or next steps",
        "Use no more than 650 words",
        "Apply an exception only to the exact item or condition that it names",
        "Do not describe a narrow exception as removing the full rule or limit",
        "Preserve each modifier that states order, scope, trigger, or beneficiary",
        "Treat each branch's `assessment` and `missing_information` as separate fields",
        "Preserve the assessment's stated status",
        "Put a documentation or control gap after the conclusion",
        "For a supported branch that imposes a content requirement",
        "state every required field named in its rule, assessment, or `missing_information`",
        "Missing source data does not make the legal requirement optional",
    ):
        assert required in normalized

    assert "material" not in prompt.lower()
    assert "no more than 500 words" not in prompt
