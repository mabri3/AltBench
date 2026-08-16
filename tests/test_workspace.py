from __future__ import annotations

import hashlib
import json

import pytest

from altbench.contracts import MemoryView, RunState, SourceRecord
from altbench.memory import HISTORY_SOURCE_ID, LexicalToolsMemoryStrategy, history_text
from altbench.workspace import (
    WorkspacePinRequest,
    WorkspaceSettings,
    WorkspaceState,
    WorkspaceMutation,
    apply_pin_operations,
    build_workspace_messages,
    parse_workspace_output,
    parse_workspace_settings,
    start_workspace_turn,
    update_draft,
    workspace_schema,
    workspace_snapshot,
)


def _source(source_id: str = "source-1", text: str = "0123456789 authority text") -> SourceRecord:
    return SourceRecord(
        id=source_id, kind="url", name="Authority", origin="https://example.test/start",
        final_url="https://example.test/final", text=text,
        sha256=hashlib.sha256(text.encode()).hexdigest(), loaded_at="2026-08-15T00:00:00Z",
    )


def _run_state() -> RunState:
    return RunState(
        "run-1", "staged", "Starting question", {"source-1": _source()},
        history=[{"role": "user", "content": "Initial fact"}, {"role": "assistant", "content": "Earlier answer"}, {"role": "user", "content": "Current fact"}],
    )


def test_settings_validate_positive_integers_and_review_flag() -> None:
    settings = parse_workspace_settings({"max_iterations": 3, "min_iterations": 2, "max_pins": 2, "max_pin_chars": 12, "max_pin_slice_chars": 6, "review_on_finish": False})
    assert settings == WorkspaceSettings(3, 2, 12, 6, False, 2)
    with pytest.raises(ValueError, match="max_iterations.*positive integer"):
        parse_workspace_settings({"max_iterations": True})
    with pytest.raises(ValueError, match="max_pin_slice_chars.*must not exceed max_pin_chars"):
        parse_workspace_settings({"max_pin_chars": 3, "max_pin_slice_chars": 4})
    with pytest.raises(ValueError, match="review_on_finish.*true or false"):
        parse_workspace_settings({"review_on_finish": 1})
    with pytest.raises(ValueError, match="min_iterations.*must not exceed max_iterations"):
        parse_workspace_settings({"max_iterations": 1, "min_iterations": 2})


def test_settings_accept_optional_pass_instructions_and_reject_other_types() -> None:
    settings = parse_workspace_settings({
        "first_pass_instruction": "Use research before drafting.",
        "second_pass_instruction": "Reconcile new authority before revising.",
    })

    assert settings.first_pass_instruction == "Use research before drafting."
    assert settings.second_pass_instruction == "Reconcile new authority before revising."
    with pytest.raises(ValueError, match="first_pass_instruction.*string"):
        parse_workspace_settings({"first_pass_instruction": True})
    with pytest.raises(ValueError, match="second_pass_instruction.*string"):
        parse_workspace_settings({"second_pass_instruction": ["not", "text"]})


def test_normal_and_review_schemas_have_only_allowed_fields() -> None:
    normal = workspace_schema(memory_enabled=True, search_enabled=True, fetch_enabled=True)
    assert set(normal["properties"]) == {"draft", "memory_operations", "search_queries", "fetch_result_ids", "pin_operations", "finish"}
    assert normal["additionalProperties"] is False
    review = workspace_schema(memory_enabled=True, search_enabled=True, fetch_enabled=True, review=True)
    assert set(review["properties"]) == {"draft", "finish"}
    assert review["required"] == ["draft", "finish"]


def test_structured_and_non_json_output_preserve_usable_draft() -> None:
    step = parse_workspace_output(json.dumps({"draft": "A draft", "memory_operations": [{"action": "list"}], "search_queries": ["query"], "fetch_result_ids": ["hit-1"], "pin_operations": [{"action": "pin", "source_id": "source-1", "start": 1, "length": 3, "label": "support", "reason": "model reason"}], "finish": True}), memory_enabled=True, search_enabled=True, fetch_enabled=True)
    assert step.draft == "A draft"
    assert step.finish is True
    assert step.memory_operations[0].action == "list"
    assert step.pin_operations[0].length == 3
    free_text = parse_workspace_output("Provider usable answer", memory_enabled=True, search_enabled=True, fetch_enabled=True)
    assert free_text.draft == "Provider usable answer"
    assert free_text.parse_error == "workspace output was not a JSON object"
    state = WorkspaceState(draft="Stored draft")
    assert update_draft(state, free_text.draft) is True
    assert state.draft == "Provider usable answer"
    malformed = parse_workspace_output(json.dumps({"draft": "Still usable", "pin_operations": [{"action": "pin", "source_id": "source-1", "start": -1, "length": 4}]}), memory_enabled=False, search_enabled=False, fetch_enabled=False)
    assert malformed.draft == "Still usable"
    assert malformed.errors == (
        "workspace output is missing required field: finish",
        "pin_operations[0].start must be an integer greater than or equal to 0",
    )
    assert update_draft(state, "   ") is False
    assert state.draft == "Provider usable answer"


def test_parser_reports_schema_defects_without_losing_draft_or_accepting_work() -> None:
    normal = parse_workspace_output(json.dumps({
        "draft": "Usable draft", "finish": False, "pin_operations": [],
        "search_queries": ["disabled"], "fetch_result_ids": ["disabled"],
        "unexpected": "value",
    }), memory_enabled=True, search_enabled=False, fetch_enabled=False)
    assert normal.draft == "Usable draft"
    assert normal.search_queries == () and normal.fetch_result_ids == ()
    assert normal.errors == (
        "workspace output has unsupported fields: fetch_result_ids, search_queries, unexpected",
        "workspace output is missing required field: memory_operations",
    )

    review = parse_workspace_output(json.dumps({
        "draft": "Reviewed draft", "finish": True,
        "memory_operations": [{"action": "list"}], "search_queries": ["query"],
        "fetch_result_ids": ["hit-1"], "pin_operations": [{"action": "unpin", "pin_id": "pin-1"}],
    }), memory_enabled=True, search_enabled=True, fetch_enabled=True, review=True)
    assert review.draft == "Reviewed draft" and review.finish is True
    assert review.memory_operations == () and review.pin_operations == ()
    assert review.errors == (
        "workspace review output has unsupported fields: fetch_result_ids, memory_operations, pin_operations, search_queries",
    )

    missing_arrays = parse_workspace_output(
        json.dumps({"draft": "Draft", "finish": False}),
        memory_enabled=True, search_enabled=True, fetch_enabled=True,
    )
    assert missing_arrays.errors == (
        "workspace output is missing required field: memory_operations",
        "workspace output is missing required field: search_queries",
        "workspace output is missing required field: fetch_result_ids",
        "workspace output is missing required field: pin_operations",
    )
    missing_core = parse_workspace_output(
        json.dumps({"pin_operations": []}),
        memory_enabled=False, search_enabled=False, fetch_enabled=False,
    )
    assert missing_core.draft is None and missing_core.finish is False
    assert missing_core.errors == (
        "workspace output is missing required field: draft",
        "workspace output is missing required field: finish",
    )
    malformed_draft = parse_workspace_output(
        json.dumps({"draft": None, "finish": False, "pin_operations": []}),
        memory_enabled=False, search_enabled=False, fetch_enabled=False,
    )
    assert malformed_draft.draft is None
    assert malformed_draft.errors == ("draft must be a string",)


def test_pins_use_immutable_source_and_shared_history_offsets_with_provenance() -> None:
    run_state = _run_state()
    state = WorkspaceState()
    source_mutation = apply_pin_operations(state, [WorkspacePinRequest("pin", source_id="source-1", start=2, length=4, label="model label", reason="model reason")], run_state, WorkspaceSettings(max_pin_chars=20, max_pin_slice_chars=8))
    assert source_mutation.added == (next(iter(state.pins)),)
    pin = next(iter(state.pins.values()))
    assert pin.text == "2345"
    assert pin.source_name == "Authority"
    assert pin.origin == "https://example.test/start"
    assert pin.final_url == "https://example.test/final"
    assert pin.source_sha256 == _source().sha256
    history = history_text(run_state)
    lexical = LexicalToolsMemoryStrategy(slice_chars=100).execute(
        __import__("altbench.contracts", fromlist=["MemoryOperation"]).MemoryOperation("read", HISTORY_SOURCE_ID, start=3, length=8), run_state,
    )
    assert lexical.content == history[3:11]
    apply_pin_operations(state, [WorkspacePinRequest("pin", source_id=HISTORY_SOURCE_ID, start=3, length=8, label="history", reason="model reason")], run_state, WorkspaceSettings(max_pin_chars=30, max_pin_slice_chars=8))
    history_pin = list(state.pins.values())[-1]
    assert history_pin.text == history[3:11]
    assert history_pin.source_name == "Stored conversation"
    assert history_pin.origin == "append-only conversation"


def test_duplicate_unpin_and_bounds_are_mechanical_and_nonfatal() -> None:
    run_state = _run_state()
    settings = WorkspaceSettings(max_pins=1, max_pin_chars=4, max_pin_slice_chars=4)
    state = WorkspaceState(draft="Keep this")
    request = WorkspacePinRequest("pin", source_id="source-1", start=0, length=4, label="label", reason="reason")
    first = apply_pin_operations(state, [request], run_state, settings)
    pin_id = first.added[0]
    duplicate = apply_pin_operations(state, [request], run_state, settings)
    assert duplicate.added == () and duplicate.errors == () and len(state.pins) == 1
    rejected = apply_pin_operations(state, [WorkspacePinRequest("pin", source_id="source-1", start=4, length=5)], run_state, settings)
    assert "max_pin_slice_chars" in rejected.errors[0]
    full = apply_pin_operations(state, [WorkspacePinRequest("pin", source_id="source-1", start=4, length=4)], run_state, settings)
    assert "max_pins" in full.errors[0]
    total_state = WorkspaceState()
    total = apply_pin_operations(total_state, [
        WorkspacePinRequest("pin", source_id="source-1", start=0, length=4),
        WorkspacePinRequest("pin", source_id="source-1", start=4, length=1),
    ], run_state, WorkspaceSettings(max_pins=3, max_pin_chars=4, max_pin_slice_chars=4))
    assert total.added and "max_pin_chars" in total.errors[0]
    missing = apply_pin_operations(state, [WorkspacePinRequest("unpin", pin_id="not-present")], run_state, settings)
    assert "does not exist" in missing.errors[0]
    removed = apply_pin_operations(state, [WorkspacePinRequest("unpin", pin_id=pin_id)], run_state, settings)
    assert removed.removed == (pin_id,) and state.draft == "Keep this"


def test_pin_rejections_do_not_evict_or_change_existing_workspace_state() -> None:
    run_state = _run_state()
    state = WorkspaceState(draft="Keep this")
    settings = WorkspaceSettings(max_pins=1, max_pin_chars=4, max_pin_slice_chars=4)
    accepted = apply_pin_operations(state, [WorkspacePinRequest("pin", source_id="source-1", start=0, length=4)], run_state, settings)
    original_id = accepted.added[0]
    original_pin = state.pins[original_id]

    cases = (
        (WorkspacePinRequest("pin", source_id="missing", start=0, length=1), "workspace pin source 'missing' does not exist"),
        (WorkspacePinRequest("pin", source_id="source-1", start=-1, length=1), "workspace pin start must be an integer greater than or equal to 0"),
        (WorkspacePinRequest("pin", source_id="source-1", start=len(_source().text), length=1), "workspace pin slice is empty or outside the immutable source"),
        (WorkspacePinRequest("pin", source_id="source-1", start=len(_source().text) - 1, length=2), "workspace pin slice is empty or outside the immutable source"),
        (WorkspacePinRequest("pin", source_id="source-1", start=4, length=4), "workspace pin count exceeds max_pins"),
    )
    for request, error in cases:
        mutation = apply_pin_operations(state, [request], run_state, settings)
        assert mutation == WorkspaceMutation(errors=(error,))
        assert state.draft == "Keep this"
        assert state.pins == {original_id: original_pin}

    total_settings = WorkspaceSettings(max_pins=2, max_pin_chars=4, max_pin_slice_chars=4)
    total = apply_pin_operations(
        state,
        [WorkspacePinRequest("pin", source_id="source-1", start=4, length=1)],
        run_state,
        total_settings,
    )
    assert total == WorkspaceMutation(errors=("workspace pinned text exceeds max_pin_chars",))
    assert state.pins == {original_id: original_pin}

    assert apply_pin_operations(state, [WorkspacePinRequest("unpin", pin_id=original_id)], run_state, total_settings).removed == (original_id,)
    replacement = apply_pin_operations(state, [WorkspacePinRequest("pin", source_id="source-1", start=4, length=4)], run_state, total_settings)
    assert replacement.added and original_id not in state.pins and len(state.pins) == 1


def test_prompt_omits_stage_notes_and_old_observations_and_turn_reset_keeps_workspace() -> None:
    run_state = _run_state()
    run_state.stage_notes["research"] = ("Old stage note",)
    run_state.observations.append("Old observation")
    state = WorkspaceState(latest_results=["New search result"])
    assert update_draft(state, "Persistent draft") is True
    apply_pin_operations(state, [WorkspacePinRequest("pin", source_id="source-1", start=0, length=4, label="exact", reason="model")], run_state, WorkspaceSettings())
    messages = build_workspace_messages(
        core_prompt="Frozen core", run_state=run_state,
        memory_view=MemoryView("Catalog", available_operations=("list", "search", "read")),
        state=state, iteration=1, min_iterations=2,
    )
    request = messages[-1]["content"]
    lowered = request.casefold()
    assert messages[0] == {"role": "system", "content": "Frozen core"}
    assert "Persistent draft" in request and "New search result" in request and "Catalog" in request
    assert "Old stage note" not in request and "Old observation" not in request
    assert "model-written label: exact" in request
    assert "iterative workspace" in lowered
    assert "bounded slices" in lowered
    assert "available only on the next workspace call" in lowered
    assert "set `finish` to false" in lowered
    assert "pin only exact source or conversation ranges displayed in results" in lowered
    assert "do not guess offsets" in lowered
    assert "final review sees only the complete draft and exact pins" in lowered
    assert "Set `finish` to true only on a later call with no new tool work" in request
    assert "requires at least 2 normal workspace calls" in request
    assert "this is pass 1" in request
    assert "check every material issue, deadline, exception" in request
    state.finish_requested = True
    state.review_completed = True
    start_workspace_turn(state)
    assert state.draft == "Persistent draft" and len(state.pins) == 1 and state.revision == 1
    assert state.latest_results == [] and state.finish_requested is False and state.review_completed is False
    snapshot = workspace_snapshot(state, WorkspaceSettings(), turn=2)
    assert snapshot["turn"] == 2 and snapshot["draft"] == "Persistent draft" and snapshot["pins"][0]["text"] == "0123"


def test_prompt_routes_pass_instructions_only_to_the_matching_workspace_call() -> None:
    run_state = _run_state()
    state = WorkspaceState(draft="Current draft")

    first = build_workspace_messages(
        core_prompt="Frozen core", run_state=run_state, memory_view=MemoryView("Full source"),
        state=state, iteration=1, first_pass_instruction="Run Librarian research.",
        second_pass_instruction="Compare every new authority with the draft.",
    )
    second = build_workspace_messages(
        core_prompt="Frozen core", run_state=run_state, memory_view=MemoryView("Full source"),
        state=state, iteration=2, first_pass_instruction="Run Librarian research.",
        second_pass_instruction="Compare every new authority with the draft.",
    )

    assert "Workspace pass 1 instruction:\nRun Librarian research." in first[-1]["content"]
    assert "Compare every new authority" not in first[-1]["content"]
    assert "Workspace pass 2 instruction:\nCompare every new authority with the draft." in second[-1]["content"]
    assert "Run Librarian research" not in second[-1]["content"]


def test_review_prompt_is_tool_free_and_revises_the_same_complete_draft() -> None:
    run_state = _run_state()
    run_state.stage_notes["research"] = ("Old stage note",)
    run_state.observations.append("Old observation")
    state = WorkspaceState(draft="Complete persistent draft", latest_results=["Prior tool result"])
    apply_pin_operations(state, [WorkspacePinRequest("pin", source_id="source-1", start=0, length=4, label="exact", reason="model")], run_state, WorkspaceSettings())

    messages = build_workspace_messages(core_prompt="Frozen core instructions", run_state=run_state, memory_view=MemoryView("Catalog with tool instructions"), state=state, review=True)
    request = messages[-1]["content"]
    lowered = request.casefold()
    assert messages[0] == {"role": "system", "content": "Frozen core instructions"}
    assert "final tool-free review" in lowered
    assert "inspect and correct the complete current draft" in lowered
    assert "keep the complete revised response in `draft`" in lowered
    assert "do not produce a separate critique" in lowered
    assert "only the complete draft and exact pins are available during this review" in lowered
    assert "Current fact" in request and "Complete persistent draft" in request
    assert "model-written label: exact" in request and "0123" in request
    for omitted in ("Catalog with tool instructions", "Prior tool result", "Old stage note", "Old observation", "memory_operations", "search_queries", "fetch_result_ids", "pin_operations"):
        assert omitted not in request


def test_workspace_answer_field_preserves_usable_prose_when_draft_is_missing() -> None:
    step = parse_workspace_output(
        json.dumps({"answer": "Usable alternate workspace prose.", "finish": True}),
        memory_enabled=False, search_enabled=False, fetch_enabled=False,
    )

    assert step.draft == "Usable alternate workspace prose."
