from __future__ import annotations

import json

import pytest

from altbench.contracts import MemoryResult, MemoryView, ModelCallResult, ModelChoice, RunState, StageContext
from altbench.harness import ExperimentHarness, parse_harness_toml
from altbench.stages import AnswerStage, PromptStage, _stage_schema


class FixtureModel:
    def __init__(self, payload: object):
        self.payload = payload

    def call(self, messages, schema=None):
        del messages, schema
        text = self.payload if isinstance(self.payload, str) else json.dumps(self.payload)
        return ModelCallResult(text=text)


def _payload(memory_operations: list[object], *, answer: str = "") -> dict[str, object]:
    return {
        "answer": answer,
        "notes": [],
        "search_queries": [],
        "memory_operations": memory_operations,
        "fetch_result_ids": [],
    }


def _run(payload: object, *, stage: str = "research"):
    state = RunState("run-1", "staged", "Question", {})
    return PromptStage(stage, FixtureModel(payload)).run(
        StageContext(
            stage,
            "Stage prompt",
            state,
            MemoryView(content="", available_operations=("list", "search", "read")),
        )
    )


@pytest.mark.parametrize(
    "operation, field",
    [
        ({"op": "read", "source": "source-1"}, "op, source"),
        ({"type": "list"}, "type"),
        ({"action": "read", "path": "source-1"}, "path"),
    ],
)
def test_observed_alias_variants_are_rejected_visibly(operation: object, field: str) -> None:
    result = _run(_payload([operation]))

    assert result.memory_operations == ()
    assert result.operation_errors == (
        f"memory_operations[0] has unsupported fields: {field}",
    )


def test_canonical_operations_and_fetch_selection_parse() -> None:
    payload = _payload([
        {"action": "list"},
        {"action": "search", "query": " adverse action "},
        {"action": "read", "source_id": " source-1 ", "start": 4, "length": 20},
    ])
    payload["fetch_result_ids"] = [" search-hit-0123456789abcdef "]

    result = _run(payload)

    assert [operation.action for operation in result.memory_operations] == ["list", "search", "read"]
    assert result.memory_operations[1].query == "adverse action"
    assert result.memory_operations[2].source_id == "source-1"
    assert result.memory_operations[2].start == 4
    assert result.memory_operations[2].length == 20
    assert result.fetch_result_ids == ("search-hit-0123456789abcdef",)
    assert result.operation_errors == ()


@pytest.mark.parametrize(
    "operation, error",
    [
        ({"action": "search"}, "memory_operations[0].query is required for search"),
        ({"action": "search", "query": "  "}, "memory_operations[0].query is required for search"),
        ({"action": "read"}, "memory_operations[0].source_id is required for read"),
        ({"action": "read", "source_id": ""}, "memory_operations[0].source_id is required for read"),
    ],
)
def test_action_specific_arguments_are_required(operation: object, error: str) -> None:
    result = _run(_payload([operation]))

    assert result.memory_operations == ()
    assert result.operation_errors == (error,)


def test_usable_answer_survives_malformed_accompanying_work() -> None:
    payload = _payload([{"op": "read", "source": "source-1"}], answer="Use the notice rule.")
    payload["notes"] = None
    payload["fetch_result_ids"] = None
    result = _run(payload, stage="answer")

    assert result.final_answer == "Use the notice rule."
    assert result.notes == ()
    assert result.operation_errors == (
        "fetch_result_ids must be an array",
        "memory_operations[0] has unsupported fields: op, source",
    )


def test_outer_field_errors_are_visible_while_valid_strings_survive() -> None:
    payload = _payload([], answer="Usable answer")
    payload["notes"] = [" valid note ", 7, ""]
    payload["search_queries"] = "not an array"
    payload["fetch_result_ids"] = [None, " search-hit-valid "]

    result = _run(payload, stage="research")

    assert result.notes == ("valid note", "Usable answer")
    assert result.search_queries == ()
    assert result.fetch_result_ids == ("search-hit-valid",)
    assert result.final_answer is None
    assert result.operation_errors == (
        "notes[1] must be a string",
        "search_queries must be an array",
        "fetch_result_ids[0] must be a string",
    )


def test_schema_fully_constrains_memory_operations_and_fetch_ids() -> None:
    schema = _stage_schema()
    assert schema["required"] == [
        "answer", "notes", "search_queries", "memory_operations", "fetch_result_ids",
    ]
    assert schema["additionalProperties"] is False
    operation = schema["properties"]["memory_operations"]["items"]
    assert operation == {
        "type": "object",
        "properties": {
            "action": {"type": "string", "enum": ["list", "search", "read"]},
            "source_id": {"type": "string"},
            "query": {"type": "string"},
            "start": {"type": "integer", "minimum": 0},
            "length": {"type": "integer", "minimum": 1},
        },
        "required": ["action"],
        "additionalProperties": False,
    }
    assert schema["properties"]["fetch_result_ids"] == {
        "type": "array", "items": {"type": "string"},
    }


def test_answer_schema_has_one_output_channel_with_or_without_capabilities() -> None:
    full_context = _stage_schema(
        notes_enabled=False,
        memory_operations_enabled=False,
        search_enabled=False,
        fetch_selection_enabled=False,
    )
    lexical = _stage_schema(
        notes_enabled=False,
        memory_operations_enabled=True,
        search_enabled=False,
        fetch_selection_enabled=False,
    )

    assert full_context["required"] == ["answer"]
    assert set(full_context["properties"]) == {"answer"}
    assert lexical["required"] == ["answer", "memory_operations"]
    assert "notes" not in lexical["properties"]


def test_answer_ignores_hidden_notes_but_preserves_exact_output() -> None:
    payload = _payload([], answer="Short answer.")
    payload["notes"] = ["Hidden legal analysis."]
    raw = json.dumps(payload)
    result = _run(raw, stage="answer")

    assert result.final_answer == "Short answer."
    assert result.notes == ()
    assert result.operation_errors == ()
    assert result.raw_output == raw


def test_unavailable_memory_capability_is_omitted_and_hostile_work_is_ignored() -> None:
    schema = _stage_schema(
        notes_enabled=False,
        memory_operations_enabled=False,
        search_enabled=False,
        fetch_selection_enabled=False,
    )
    assert schema["required"] == ["answer"]
    assert "notes" not in schema["properties"]
    assert "memory_operations" not in schema["properties"]

    state = RunState("run-1", "staged", "Question", {})
    stage = AnswerStage(FixtureModel(_payload([{"action": "list"}], answer="Usable answer")))
    context = StageContext(
        "answer",
        "Stage prompt",
        state,
        MemoryView(content="active source"),
        search_enabled=False,
        fetch_selection_enabled=False,
    )
    request = stage._request(context)
    result = stage.run(context)

    assert "For a final answer, put the response in `answer`" in request
    assert "memory_operations" not in request
    assert "Canonical work example" not in request
    assert result.final_answer == "Usable answer"
    assert result.memory_operations == ()
    assert result.operation_errors == ()


def test_request_uses_latest_per_stage_notes_and_explicit_observations_only() -> None:
    state = RunState(
        "run-1",
        "staged",
        "Starting question",
        {},
        history=[{"role": "user", "content": "Current turn"}],
        stage_notes={
            "analyze": ("latest analysis",),
            "plugin:checker": ("plugin finding",),
        },
        observations=["Memory read (source-1): authority text"],
    )
    request = AnswerStage(FixtureModel(""))._request(
        StageContext(
            "answer",
            "Stage prompt",
            state,
            MemoryView(
                content="active source",
                available_operations=("list", "search", "read"),
            ),
        )
    )

    assert "Latest stage notes:\n[analyze]\nlatest analysis" in request
    assert "[plugin:checker]\nplugin finding" in request
    assert "Host observations:\nMemory read (source-1): authority text" in request
    assert "Prior stage and memory notes" not in request
    assert "Canonical work example" in request


def test_unstructured_intermediate_output_stays_out_of_active_notes() -> None:
    result = _run("unstructured provider text")

    assert result.notes == ()
    assert result.raw_output == "unstructured provider text"


def test_answer_stage_keeps_latest_raw_output_when_iteration_bound_has_no_structured_answer(tmp_path) -> None:
    class RepeatingMemory:
        name = "fixture"

        def prepare(self, stage, state):
            return MemoryView("", available_operations=("list",))

        def execute(self, operation, state):
            return MemoryResult(operation, "new observation")

    class Script:
        choice = ModelChoice("fixture", "small", "default")

        def __init__(self, values):
            self.values = list(values)

        def call(self, messages, schema=None):
            return ModelCallResult(self.values.pop(0))

    raw = Script([json.dumps({"answer": "Raw", "notes": [], "memory_operations": [],
                              "search_queries": [], "fetch_result_ids": []})])
    raw_output = json.dumps({"answer": "", "memory_operations": [{"action": "list"}]})
    staged = Script([raw_output, raw_output, raw_output])
    config = parse_harness_toml(
        'stages = ["answer"]\n[memory]\nstrategy = "lexical_tools"\n'
        '[research]\nselection = "first_fetchable"\nmax_iterations_per_stage = 3\n'
    )
    run = ExperimentHarness(prompts={"core": "core"}, config=config, memory=RepeatingMemory(),
                            raw_model=raw, staged_model=staged, trace_root=tmp_path).start("Question", [])

    assert run.staged.answer == raw_output
