from __future__ import annotations

import json
import time
from pathlib import Path

from altbench.contracts import MemoryOperation, MemoryResult, MemoryView, ModelCallResult, ModelChoice, SourceRecord
from altbench.harness import ExperimentHarness, parse_harness_toml


CHOICE = ModelChoice("fixture", "small", "default")


class ScriptModel:
    choice = CHOICE

    def __init__(self, script):
        self.script = list(script)
        self.requests: list[str] = []
        self.schemas: list[dict | None] = []

    def call(self, messages, schema=None):
        self.requests.append(messages[-1]["content"])
        self.schemas.append(schema)
        item = self.script.pop(0)
        if isinstance(item, Exception):
            raise item
        return ModelCallResult(item, {"latency_ms": 1})


class SlowScriptModel(ScriptModel):
    def call(self, messages, schema=None):
        result = super().call(messages, schema)
        time.sleep(0.01)
        return result


class CancelOnMemory:
    name = "lexical_tools"

    def prepare(self, stage, run_state):
        return MemoryView("catalog", available_operations=("list", "search", "read"))

    def execute(self, operation, run_state):
        run_state.metadata["cancel_requested"] = True
        return MemoryResult(operation, "tool slice", ("source-1",))


class FailingSearch:
    backend = "fixture-search"
    transport_version = "test"
    last_external_calls = 1
    last_errors: list[str] = []

    def search(self, query):
        raise RuntimeError("search unavailable")


def source() -> SourceRecord:
    text = "Regulation B notice text"
    return SourceRecord("source-1", "local_text", "fixture", "fixture.md", None, text,
                        "fixture-sha", "2026-08-15T00:00:00Z")


def workspace_config(*, max_iterations: int = 3, min_iterations: int = 1,
                     review: bool = True, timeout: float = 600,
                     memory_strategy: str = "lexical_tools",
                     first_pass_instruction: str = "",
                     second_pass_instruction: str = "") -> object:
    return parse_harness_toml(f'''
stages = ["builtin:workspace"]
[workspace]
max_iterations = {max_iterations}
min_iterations = {min_iterations}
max_pins = 2
max_pin_chars = 200
max_pin_slice_chars = 100
review_on_finish = {str(review).lower()}
first_pass_instruction = {json.dumps(first_pass_instruction)}
second_pass_instruction = {json.dumps(second_pass_instruction)}
[memory]
strategy = "{memory_strategy}"
retrievers = ["builtin:lexical"]
assembler = "builtin:bounded"
[research]
transports = []
emergency_timeout_seconds = {timeout}
[sources]
loaders = ["builtin:text"]
''')


def test_workspace_pass_instructions_affect_only_matching_staged_calls(tmp_path: Path) -> None:
    raw = ScriptModel([json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                                   "search_queries": [], "fetch_result_ids": []})])
    staged = ScriptModel([
        json.dumps({"draft": "First draft", "finish": False, "pin_operations": []}),
        json.dumps({"draft": "Second draft", "finish": True, "pin_operations": []}),
    ])
    harness = ExperimentHarness(
        prompts={"core": "shared core"},
        config=workspace_config(
            max_iterations=2, min_iterations=2, review=False,
            memory_strategy="full_context",
            first_pass_instruction="Research material issues before drafting.",
            second_pass_instruction="State what new authority confirms, changes, or contradicts.",
        ),
        raw_model=raw, staged_model=staged, trace_root=tmp_path,
    )

    run = harness.start("Question", [source()])

    assert run.raw.answer == "raw" and run.staged.answer == "Second draft"
    assert "Research material issues" in staged.requests[0]
    assert "confirms, changes, or contradicts" not in staged.requests[0]
    assert "confirms, changes, or contradicts" in staged.requests[1]
    assert "Research material issues" not in staged.requests[1]
    assert all("Research material issues" not in request and
               "confirms, changes, or contradicts" not in request
               for request in raw.requests)


def test_workspace_persists_draft_and_pins_then_reviews_without_tools(tmp_path: Path) -> None:
    raw = ScriptModel([json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                                   "search_queries": [], "fetch_result_ids": []})])
    staged = ScriptModel([
        json.dumps({"draft": "First draft", "finish": False, "memory_operations": [],
                    "search_queries": [], "fetch_result_ids": [], "pin_operations": [{
                        "action": "pin", "source_id": "source-1", "start": 0, "length": 12,
                        "label": "rule", "reason": "supports notice"}]}),
        json.dumps({"draft": "Final draft", "finish": True, "memory_operations": [],
                    "search_queries": [], "fetch_result_ids": [], "pin_operations": []}),
        json.dumps({"draft": "Reviewed draft", "finish": True}),
    ])
    harness = ExperimentHarness(prompts={"core": "core"}, config=workspace_config(),
                                raw_model=raw, staged_model=staged, trace_root=tmp_path)

    run = harness.start("Question", [source()])

    assert run.staged.answer == "Reviewed draft"
    assert len(staged.schemas) == 3
    assert "memory_operations" in staged.schemas[0]["properties"]
    assert set(staged.schemas[-1]["properties"]) == {"draft", "finish"}
    assert "First draft" in staged.requests[1]
    assert "Regulation B" in staged.requests[-1]
    state = json.loads((run.trace.run_dir / "workspace-state-staged-turn-0.json").read_text())
    assert state["draft"] == "Reviewed draft"
    assert len(state["pins"]) == 1
    assert state["publication_reason"] == "reviewed_finish"
    events = run.trace.events()
    assert {event["type"] for event in events} >= {
        "workspace_started", "workspace_step", "workspace_draft_updated", "workspace_pin_added",
        "workspace_finish_requested", "workspace_review_started", "workspace_review_finished",
        "workspace_published",
    }
    added = next(event for event in events if event["type"] == "workspace_pin_added")
    assert added["pin"]["source_id"] == "source-1"
    assert added["pin"]["text"] == "Regulation B"
    run_started = next(event for event in run.trace.events() if event["type"] == "run_started")
    assert run_started["workspace"]["max_iterations"] == 3


def test_workspace_defers_finish_until_requested_tool_results_are_seen(tmp_path: Path) -> None:
    raw = ScriptModel([json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                                   "search_queries": [], "fetch_result_ids": []})])
    staged = ScriptModel([
        json.dumps({"draft": "Initial draft", "finish": True, "memory_operations": [{
                        "action": "read", "source_id": "source-1", "start": 0, "length": 24,
                    }], "search_queries": [], "fetch_result_ids": [], "pin_operations": []}),
        json.dumps({"draft": "Draft revised from the returned evidence", "finish": True,
                    "memory_operations": [], "search_queries": [], "fetch_result_ids": [],
                    "pin_operations": []}),
        json.dumps({"draft": "Reviewed evidence-based draft", "finish": True}),
    ])
    harness = ExperimentHarness(prompts={"core": "core"}, config=workspace_config(),
                                raw_model=raw, staged_model=staged, trace_root=tmp_path)

    run = harness.start("Question", [source()])

    assert run.staged.answer == "Reviewed evidence-based draft"
    assert len(staged.requests) == 3
    assert "Regulation B notice text" in staged.requests[1]
    assert "memory_operations" in staged.schemas[0]["properties"]
    assert "memory_operations" in staged.schemas[1]["properties"]
    assert set(staged.schemas[2]["properties"]) == {"draft", "finish"}
    events = run.trace.events()
    deferred = [event for event in events if event["type"] == "workspace_finish_deferred"]
    accepted = [event for event in events if event["type"] == "workspace_finish_requested"]
    assert len(deferred) == 1 and deferred[0]["iteration"] == 1
    assert len(accepted) == 1 and accepted[0]["iteration"] == 2


def test_workspace_defers_early_finish_until_required_revision_pass(tmp_path: Path) -> None:
    raw = ScriptModel([json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                                   "search_queries": [], "fetch_result_ids": []})])
    staged = ScriptModel([
        json.dumps({"draft": "First complete draft", "finish": True, "pin_operations": []}),
        json.dumps({"draft": "Revised after the required evidence check", "finish": True,
                    "pin_operations": []}),
    ])
    harness = ExperimentHarness(
        prompts={"core": "core"},
        config=workspace_config(max_iterations=2, min_iterations=2, review=False,
                                memory_strategy="full_context"),
        raw_model=raw, staged_model=staged, trace_root=tmp_path,
    )

    run = harness.start("Question", [source()])

    assert run.staged.answer == "Revised after the required evidence check"
    assert len(staged.requests) == 2
    assert "requires at least 2 normal workspace calls" in staged.requests[0]
    assert "First complete draft" in staged.requests[1]
    assert "required pass 2 of 2" in staged.requests[1]
    assert "Do not repeat it unchanged" in staged.requests[1]
    events = run.trace.events()
    deferred = [event for event in events
                if event["type"] == "workspace_finish_deferred_min_iterations"]
    accepted = [event for event in events if event["type"] == "workspace_finish_requested"]
    assert len(deferred) == 1 and deferred[0]["iteration"] == 1
    assert len(accepted) == 1 and accepted[0]["iteration"] == 2
    assert not any(event["type"] == "workspace_review_started" for event in events)


def test_workspace_full_context_supplies_sources_without_memory_tools(tmp_path: Path) -> None:
    raw = ScriptModel([json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                                   "search_queries": [], "fetch_result_ids": []})])
    staged = ScriptModel([
        json.dumps({"draft": "Source-based draft", "finish": True, "pin_operations": []}),
        json.dumps({"draft": "Reviewed source-based draft", "finish": True}),
    ])
    harness = ExperimentHarness(
        prompts={"core": "core"}, config=workspace_config(memory_strategy="full_context"),
        raw_model=raw, staged_model=staged, trace_root=tmp_path,
    )

    run = harness.start("Question", [source()])

    assert run.staged.answer == "Reviewed source-based draft"
    assert "Regulation B notice text" in staged.requests[0]
    assert "full source and conversation text" in staged.requests[0].casefold()
    assert "memory_operations" not in staged.schemas[0]["properties"]
    prepared = next(event for event in run.trace.events()
                    if event["type"] == "memory_prepared" and event["arm"] == "staged")
    assert prepared["available_operations"] == []
    assert prepared["included_source_ids"] == ["source-1"]


def test_workspace_rejects_invalid_or_stale_settings() -> None:
    import pytest

    with pytest.raises(ValueError, match="workspace settings require"):
        parse_harness_toml('[workspace]\nmax_iterations = 3\n')
    with pytest.raises(ValueError, match="sole configured stage"):
        parse_harness_toml('stages = ["builtin:workspace", "builtin:answer"]\n[workspace]\n')
    with pytest.raises(ValueError, match="builtin:workspace"):
        parse_harness_toml('stages = ["workspace"]\n')
    assert workspace_config().stages == ("builtin:workspace",)


def test_workspace_skips_review_when_finishing_call_crosses_deadline(tmp_path: Path) -> None:
    raw_payload = json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                              "search_queries": [], "fetch_result_ids": []})
    staged = SlowScriptModel([json.dumps({"draft": "Deadline draft", "finish": True,
        "memory_operations": [], "search_queries": [], "fetch_result_ids": [], "pin_operations": []})])
    run = ExperimentHarness(prompts={"core": "core"}, config=workspace_config(timeout=0.005),
        raw_model=ScriptModel([raw_payload]), staged_model=staged, trace_root=tmp_path
    ).start("Question", [source()])

    events = run.trace.events()
    assert run.staged.answer == "Deadline draft"
    assert len(staged.requests) == 1
    assert not any(event["type"] == "workspace_review_started" for event in events)
    assert not any(event["type"] == "workspace_fallback" for event in events)
    assert next(event for event in events if event["type"] == "workspace_published")["reason"] == "timeout"


def test_workspace_skips_review_when_tool_phase_cancels_finishing_call(tmp_path: Path) -> None:
    raw_payload = json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                              "search_queries": [], "fetch_result_ids": []})
    staged = ScriptModel([json.dumps({"draft": "Cancelled finish draft", "finish": True,
        "memory_operations": [{"action": "list"}], "search_queries": [],
        "fetch_result_ids": [], "pin_operations": []})])
    run = ExperimentHarness(prompts={"core": "core"}, config=workspace_config(), memory=CancelOnMemory(),
        raw_model=ScriptModel([raw_payload]), staged_model=staged, trace_root=tmp_path
    ).start("Question", [source()])

    events = run.trace.events()
    assert run.staged.answer == "Cancelled finish draft"
    assert len(staged.requests) == 1
    assert not any(event["type"] == "workspace_review_started" for event in events)
    assert not any(event["type"] == "workspace_fallback" for event in events)
    assert next(event for event in events if event["type"] == "workspace_published")["reason"] == "cancelled"


def test_workspace_stops_after_two_consecutive_no_progress_steps_then_falls_back(tmp_path: Path) -> None:
    raw = ScriptModel([json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                                   "search_queries": [], "fetch_result_ids": []})])
    empty = json.dumps({"draft": "", "finish": False, "memory_operations": [],
                        "search_queries": [], "fetch_result_ids": [], "pin_operations": []})
    finish_without_draft = json.dumps({"draft": "", "finish": True, "memory_operations": [],
                                       "search_queries": [], "fetch_result_ids": [], "pin_operations": []})
    staged = ScriptModel([empty, finish_without_draft, json.dumps({"answer": "Fallback", "notes": [],
                                                     "memory_operations": [], "search_queries": [],
                                                     "fetch_result_ids": []})])
    run = ExperimentHarness(prompts={"core": "core"}, config=workspace_config(), raw_model=raw,
                        staged_model=staged, trace_root=tmp_path).start("Question", [source()])

    assert run.staged.answer == "Fallback"
    assert len(staged.schemas) == 3
    assert sum(event["type"] == "workspace_step" for event in run.trace.events()) == 2
    assert any(event["type"] == "workspace_fallback" for event in run.trace.events())


def test_workspace_follow_up_keeps_prior_draft_and_review_failure_publishes_latest(tmp_path: Path) -> None:
    raw = ScriptModel([json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                                   "search_queries": [], "fetch_result_ids": []})] * 2)
    staged = ScriptModel([
        json.dumps({"draft": "Initial draft", "finish": True, "memory_operations": [],
                    "search_queries": [], "fetch_result_ids": [], "pin_operations": [{
                        "action": "pin", "source_id": "source-1", "start": 0, "length": 12,
                        "label": "rule", "reason": "retain for follow-up"}]}),
        json.dumps({"draft": "Reviewed initial", "finish": True}),
        json.dumps({"draft": "Follow-up draft", "finish": True, "memory_operations": [],
                    "search_queries": [], "fetch_result_ids": [], "pin_operations": []}),
        RuntimeError("review unavailable"),
    ])
    harness = ExperimentHarness(prompts={"core": "core"}, config=workspace_config(),
                                raw_model=raw, staged_model=staged, trace_root=tmp_path)
    run = harness.start("Question", [source()])
    harness.follow_up(run, "Make it shorter")

    assert run.staged.answer == "Follow-up draft"
    assert "Reviewed initial" in staged.requests[2]
    assert "Regulation B" in staged.requests[2]
    state = json.loads((run.trace.run_dir / "workspace-state-staged-turn-1.json").read_text())
    assert state["publication_reason"] == "review_failure"
    assert state["draft"] == "Follow-up draft"
    assert len(state["pins"]) == 1
    assert state["pins"][0]["text"] == "Regulation B"
    assert all("Exact model-selected pins" not in request and "pin-" not in request
               and "Reviewed initial" not in request for request in raw.requests)
    assert [item["content"] for item in run.raw.state.history] == [
        "Question", "raw", "Make it shorter", "raw",
    ]
    assert any(event["type"] == "workspace_review_error" for event in run.trace.events())


def test_workspace_cancel_timeout_and_non_json_draft_preserve_latest_draft(tmp_path: Path) -> None:
    raw_payload = json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                              "search_queries": [], "fetch_result_ids": []})
    cancelled = ExperimentHarness(
        prompts={"core": "core"}, config=workspace_config(review=False), memory=CancelOnMemory(),
        raw_model=ScriptModel([raw_payload]), staged_model=ScriptModel([
            json.dumps({"draft": "Cancelled draft", "finish": False,
                        "memory_operations": [{"action": "list"}], "search_queries": [],
                        "fetch_result_ids": [], "pin_operations": []}),
        ]), trace_root=tmp_path / "cancel",
    ).start("Question", [source()])
    assert cancelled.staged.answer == "Cancelled draft"
    assert any(event["type"] == "workspace_cancelled" for event in cancelled.trace.events())
    assert any("Memory list" in item for item in cancelled.staged.state.observations)

    timed_out = ExperimentHarness(
        prompts={"core": "core"}, config=workspace_config(review=False, timeout=0.005),
        raw_model=ScriptModel([raw_payload]), staged_model=SlowScriptModel([
            json.dumps({"draft": "Timeout draft", "finish": False, "memory_operations": [],
                        "search_queries": [], "fetch_result_ids": [], "pin_operations": []}),
        ]), trace_root=tmp_path / "timeout",
    ).start("Question", [source()])
    assert timed_out.staged.answer == "Timeout draft"
    assert any(event["type"] == "emergency_timeout" for event in timed_out.trace.events())

    non_json = ExperimentHarness(
        prompts={"core": "core"}, config=workspace_config(review=False), raw_model=ScriptModel([raw_payload]),
        staged_model=ScriptModel(["Usable non-JSON draft", json.dumps({"draft": "", "finish": True,
                        "memory_operations": [], "search_queries": [], "fetch_result_ids": [], "pin_operations": []})]),
        trace_root=tmp_path / "non-json",
    ).start("Question", [source()])
    state = json.loads((non_json.trace.run_dir / "workspace-state-staged-turn-0.json").read_text())
    assert non_json.staged.answer == "Usable non-JSON draft"
    assert any("not a JSON object" in error for error in state["errors"])


def test_workspace_search_failure_is_retained_without_erasing_observations(tmp_path: Path) -> None:
    raw_payload = json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                              "search_queries": [], "fetch_result_ids": []})
    staged = ScriptModel([
        json.dumps({"draft": "Draft", "finish": False, "memory_operations": [], "search_queries": ["rule"],
                    "fetch_result_ids": [], "pin_operations": []}),
        json.dumps({"draft": "", "finish": True, "memory_operations": [], "search_queries": [],
                    "fetch_result_ids": [], "pin_operations": []}),
    ])
    run = ExperimentHarness(prompts={"core": "core"}, config=workspace_config(review=False),
        raw_model=ScriptModel([raw_payload]), staged_model=staged, search_transports=[FailingSearch()],
        source_loader=object(), trace_root=tmp_path).start("Question", [source()])
    state = json.loads((run.trace.run_dir / "workspace-state-staged-turn-0.json").read_text())
    assert run.staged.answer == "Draft"
    assert any("search fixture-search failed" in item for item in run.staged.diagnostics)
    assert any("search fixture-search failed" in error for error in state["errors"])


def test_workspace_finish_without_draft_stops_workspace_before_best_effort_answer(tmp_path: Path) -> None:
    raw_payload = json.dumps({"answer": "raw", "notes": [], "memory_operations": [],
                              "search_queries": [], "fetch_result_ids": []})
    staged = ScriptModel([
        json.dumps({"draft": "", "finish": True, "memory_operations": [], "search_queries": [],
                    "fetch_result_ids": [], "pin_operations": []}),
        json.dumps({"answer": "Fallback answer", "notes": [], "memory_operations": [],
                    "search_queries": [], "fetch_result_ids": []}),
    ])
    run = ExperimentHarness(
        prompts={"core": "core"}, config=workspace_config(max_iterations=3, review=False),
        raw_model=ScriptModel([raw_payload]), staged_model=staged, trace_root=tmp_path,
    ).start("Question", [source()])

    assert run.staged.answer == "Fallback answer"
    assert len(staged.requests) == 2
