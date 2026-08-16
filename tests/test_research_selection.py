from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import pytest

from altbench.contracts import (
    MemoryResult, MemoryView, ModelCallResult, ModelChoice, SearchHit, SourceInput, SourceRecord,
)
from altbench.harness import ExperimentHarness, parse_harness_toml
from altbench.search import search_result_id


CHOICE = ModelChoice("fixture", "small", "minimal")
HIT_URL = "https://example.test/authority"
HIT_ID = search_result_id("fixture-search", HIT_URL)


def payload(*, answer: str = "", notes=(), searches=(), fetches=(), operations=()) -> ModelCallResult:
    return ModelCallResult(json.dumps({
        "answer": answer,
        "notes": list(notes),
        "search_queries": list(searches),
        "memory_operations": list(operations),
        "fetch_result_ids": list(fetches),
    }))


def record(url: str = HIT_URL, text: str = "Fetched authority", *, final_url: str | None = None) -> SourceRecord:
    digest = hashlib.sha256(text.encode()).hexdigest()
    return SourceRecord(
        id=f"source-{digest[:12]}", kind="discovered_url", name="Authority", origin=url,
        final_url=final_url or url, text=text, sha256=digest, loaded_at="2026-08-13T00:00:00Z",
    )


class Search:
    backend = "fixture-search"
    transport_version = "test"
    last_external_calls = 1
    last_errors: list[str] = []

    def __init__(self) -> None:
        self.calls = 0

    def search(self, query: str) -> list[SearchHit]:
        self.calls += 1
        return [SearchHit("Authority", HIT_URL, "A bounded snippet", "fixture")]


class TwoHitSearch(Search):
    def search(self, query: str) -> list[SearchHit]:
        self.calls += 1
        return [
            SearchHit("Authority one", HIT_URL, source="fixture"),
            SearchHit("Authority two", "https://example.test/authority-2", source="fixture"),
        ]


class DistinctSearch(Search):
    def search(self, query: str) -> list[SearchHit]:
        self.calls += 1
        return [SearchHit("Authority", f"https://example.test/authority-{self.calls}")]


class PartialSearch(Search):
    last_errors = ["one upstream page was unavailable"]


class Loader:
    def __init__(self, loaded: SourceRecord | None = None) -> None:
        self.calls: list[SourceInput] = []
        self.loaded = loaded or record()

    def load(self, source: SourceInput) -> SourceRecord:
        self.calls.append(source)
        return self.loaded


class FailingLoader(Loader):
    def load(self, source: SourceInput) -> SourceRecord:
        self.calls.append(source)
        raise ValueError("fixture fetch failure")


class ScriptModel:
    choice = CHOICE

    def __init__(self, script) -> None:
        self.script = list(script)
        self.requests: list[str] = []
        self.schemas: list[dict | None] = []

    def call(self, messages, schema=None):
        self.requests.append(messages[-1]["content"])
        self.schemas.append(schema)
        if not self.script:
            raise AssertionError("unexpected model call")
        item = self.script.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


class DelayedScriptModel(ScriptModel):
    def call(self, messages, schema=None):
        if len(self.requests) == 0:
            time.sleep(0.02)
        return super().call(messages, schema)


class RepeatingMemory:
    name = "lexical_tools"

    def prepare(self, stage, run_state):
        return MemoryView("", available_operations=("list", "search", "read"))

    def execute(self, operation, run_state):
        return MemoryResult(operation, "same slice", ("source-1",))


class AdvancingMemory(RepeatingMemory):
    def __init__(self) -> None:
        self.calls = 0

    def execute(self, operation, run_state):
        self.calls += 1
        return MemoryResult(operation, f"new slice {self.calls}", ("source-1",))


def config(*, selection: str, stages=("research", "answer"), no_progress: int = 2,
           max_fetches: int = 3, timeout: float = 600, carry_stage_notes: bool = True):
    return parse_harness_toml(
        f"stages = {json.dumps(list(stages))}\n"
        f"carry_stage_notes = {str(carry_stage_notes).lower()}\n"
        "[memory]\nstrategy = 'full_context'\n"
        "[research]\ntransports = ['official_federal']\n"
        f"selection = '{selection}'\nmax_no_progress_iterations = {no_progress}\n"
        f"max_fetches_per_query = {max_fetches}\nemergency_timeout_seconds = {timeout}\n"
    )


def harness(tmp_path: Path, *, selection: str, raw, staged, loader=None, search=None,
            stages=("research", "answer"), sources=(), plugin_prompts=None, memory=None,
            max_fetches: int = 3, timeout: float = 600, carry_stage_notes: bool = True):
    instance = ExperimentHarness(
        prompts={"research": "research", "core": "answer"},
        config=config(
            selection=selection, stages=stages, max_fetches=max_fetches, timeout=timeout,
            carry_stage_notes=carry_stage_notes,
        ),
        memory=memory, raw_model=raw, staged_model=staged,
        search_transports=[search or Search()], source_loader=loader or Loader(), trace_root=tmp_path,
        plugin_prompts=plugin_prompts,
    )
    return instance.start("Question", sources)


def test_stage_note_handoff_switch_changes_only_later_context(tmp_path: Path) -> None:
    def execute(directory: str, carry: bool):
        raw = ScriptModel([payload(answer="Raw answer")])
        staged = ScriptModel([
            payload(notes=["Material intermediate note"]),
            payload(answer="Staged answer"),
        ])
        run = harness(
            tmp_path / directory,
            selection="first_fetchable",
            raw=raw,
            staged=staged,
            stages=("analyze", "answer"),
            carry_stage_notes=carry,
        )
        return run, raw, staged

    carried, carried_raw, carried_model = execute("carried", True)
    withheld, withheld_raw, withheld_model = execute("withheld", False)

    assert carried.raw.answer == withheld.raw.answer == "Raw answer"
    assert carried.staged.answer == withheld.staged.answer == "Staged answer"
    assert len(carried_raw.requests) == len(withheld_raw.requests) == 1
    assert len(carried_model.requests) == len(withheld_model.requests) == 2
    assert carried_model.schemas == withheld_model.schemas
    assert "Material intermediate note" in carried_model.requests[-1]
    assert "Material intermediate note" not in withheld_model.requests[-1]
    for run in (carried, withheld):
        output = next(
            event for event in run.trace.events()
            if event["type"] == "stage_output" and event["stage"] == "analyze"
        )
        assert output["notes"] == ["Material intermediate note"]
    assert carried.staged.state.stage_notes["analyze"] == ("Material intermediate note",)
    assert withheld.staged.state.stage_notes == {}


def test_model_selected_discovers_then_fetches_by_current_turn_id_and_keeps_raw_isolated(tmp_path: Path) -> None:
    loader = Loader()
    raw = ScriptModel([payload(answer="Raw answer")])
    staged = ScriptModel([
        payload(notes=["first research note"], searches=["authority"]),
        payload(notes=["replacement research note"], fetches=[HIT_ID]),
        payload(notes=["replacement research note"]),
        payload(answer="Staged answer"),
    ])

    run = harness(tmp_path, selection="model_selected", raw=raw, staged=staged, loader=loader)
    events = run.trace.events()

    assert len(loader.calls) == 1
    assert run.raw.answer == "Raw answer"
    assert len(raw.requests) == 1
    assert all("Host observations:" not in request for request in raw.requests)
    assert run.staged.answer == "Staged answer"
    assert run.staged.state.stage_notes["research"] == ("replacement research note",)
    assert HIT_ID in staged.requests[1]
    assert HIT_URL in staged.requests[1]
    assert "Fetched authority" in staged.requests[-1]
    assert [event["type"] for event in events].index("search_attempt") < [
        event["type"] for event in events
    ].index("source_fetch_selected")
    search_event = next(event for event in events if event["type"] == "search_attempt")
    assert search_event["status"] == "results"
    assert search_event["hits"][0] == {
        "archived": False, "result_id": HIT_ID, "snippet": "A bounded snippet",
        "source": "fixture", "title": "Authority", "url": HIT_URL,
    }


def test_same_stage_notes_replace_and_distinct_plugin_notes_remain(tmp_path: Path) -> None:
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([
        payload(notes=["old analyze"], searches=["authority"]),
        payload(notes=["latest analyze"], fetches=[HIT_ID]),
        payload(notes=["latest analyze"]),
        payload(notes=["plugin observation"]),
        payload(answer="Staged"),
    ])
    run = harness(
        tmp_path, selection="model_selected", raw=raw, staged=staged,
        stages=("research", "plugin:probe", "answer"),
        plugin_prompts={"plugin:probe": "plugin"},
    )

    assert run.staged.state.stage_notes["research"] == ("latest analyze",)
    assert run.staged.state.stage_notes["plugin:probe"] == ("plugin observation",)
    assert "old analyze" not in staged.requests[-1]
    assert "latest analyze" in staged.requests[-1]
    assert "plugin observation" in staged.requests[-1]


def test_malformed_work_is_visible_and_latest_pending_answer_survives_bound(tmp_path: Path) -> None:
    malformed = {"op": "read", "source": "source-1"}
    raw = ScriptModel([payload(answer="Raw answer")])
    staged = ScriptModel([
        payload(answer="usable first", operations=[malformed]),
        payload(answer="usable latest", operations=[malformed]),
    ])
    run = harness(
        tmp_path, selection="model_selected", raw=raw, staged=staged,
        stages=("answer",), search=Search(), loader=Loader(), memory=RepeatingMemory(),
    )

    assert run.staged.answer == "usable latest"
    assert len(staged.requests) == 2
    assert sum(event["type"] == "memory_operation_rejected" for event in run.trace.events()) == 2
    assert sum(event["type"] == "research_no_progress" for event in run.trace.events()) == 1
    assert any("unsupported fields" in item for item in run.staged.state.observations)


def test_full_context_omits_memory_capability_and_ignores_hostile_work(tmp_path: Path) -> None:
    raw = ScriptModel([payload(answer="Raw answer", operations=[{"action": "list"}])])
    staged = ScriptModel([payload(answer="Staged answer", operations=[{"action": "list"}])])

    run = harness(
        tmp_path,
        selection="first_fetchable",
        raw=raw,
        staged=staged,
        stages=("answer",),
    )

    assert run.raw.answer == "Raw answer"
    assert run.staged.answer == "Staged answer"
    assert len(raw.requests) == 1
    assert len(staged.requests) == 1
    assert "memory_operations" not in raw.schemas[0]["properties"]
    assert "memory_operations" not in staged.schemas[0]["properties"]
    assert all("memory_operations" not in request for request in (*raw.requests, *staged.requests))
    assert all("Canonical work example" not in request for request in (*raw.requests, *staged.requests))
    assert run.staged.diagnostics == []
    assert not any(
        event["type"] in {
            "memory_operation",
            "memory_operation_error",
            "memory_operation_rejected",
        }
        for event in run.trace.events()
    )


def test_two_no_progress_research_iterations_advance_to_answer(tmp_path: Path) -> None:
    unknown = "search-hit-0000000000000000"
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([
        payload(fetches=[unknown]), payload(fetches=[unknown]), payload(answer="Answered after bound"),
    ])
    run = harness(
        tmp_path, selection="model_selected", raw=raw, staged=staged,
        stages=("research", "answer"),
    )

    assert run.staged.answer == "Answered after bound"
    event = next(event for event in run.trace.events() if event["type"] == "research_no_progress")
    assert event["stage"] == "research"
    assert event["iteration"] == 2


def test_repeated_memory_result_is_progress_once_then_bounded(tmp_path: Path) -> None:
    operation = {"action": "read", "source_id": "source-1"}
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([
        payload(operations=[operation]), payload(operations=[operation]),
        payload(operations=[operation]), payload(answer="Answered"),
    ])
    run = harness(
        tmp_path, selection="model_selected", raw=raw, staged=staged,
        memory=RepeatingMemory(), stages=("research", "answer"),
    )

    memory_events = [event for event in run.trace.events() if event["type"] == "memory_operation"]
    assert [event["duplicate_result"] for event in memory_events] == [False, True, True]
    assert sum(item.startswith("Memory read") for item in run.staged.state.observations) == 1
    assert run.staged.answer == "Answered"


def test_changing_memory_work_cannot_keep_one_stage_alive_indefinitely(tmp_path: Path) -> None:
    operation = {"action": "read", "source_id": "source-1"}
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([
        payload(notes=["analyzing"], operations=[operation]),
        payload(notes=["still analyzing"], operations=[operation]),
        payload(notes=["still analyzing again"], operations=[operation]),
        payload(answer="Answered after stage bound"),
    ])

    run = harness(
        tmp_path, selection="first_fetchable", raw=raw, staged=staged,
        memory=AdvancingMemory(), stages=("analyze", "answer"),
    )

    assert run.staged.answer == "Answered after stage bound"
    bound = next(event for event in run.trace.events() if event["type"] == "stage_iteration_bound")
    assert bound["stage"] == "analyze"
    assert bound["max_iterations_per_stage"] == 3
    assert len(staged.requests) == 4


def test_model_selected_enforces_per_query_fetch_bound(tmp_path: Path) -> None:
    second_id = search_result_id("fixture-search", "https://example.test/authority-2")
    loader = Loader()
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([
        payload(searches=["authority"]), payload(fetches=[HIT_ID, HIT_ID, second_id]),
        payload(), payload(answer="Staged"),
    ])
    run = harness(
        tmp_path, selection="model_selected", raw=raw, staged=staged,
        search=TwoHitSearch(), loader=loader, max_fetches=1,
    )

    assert len(loader.calls) == 1
    rejections = [event for event in run.trace.events()
                  if event["type"] == "source_fetch_rejected"]
    assert [event["result_id"] for event in rejections] == [HIT_ID, second_id]
    assert all(event["reason"] == "fetch_bound" for event in rejections)


def test_pending_answer_survives_timeout_answer_failure(tmp_path: Path) -> None:
    malformed = {"op": "read", "source": "source-1"}
    raw = ScriptModel([payload(answer="Raw")])
    staged = DelayedScriptModel([
        payload(answer="Usable before timeout", operations=[malformed]),
        RuntimeError("timeout answer provider failure"),
    ])
    run = harness(
        tmp_path, selection="model_selected", raw=raw, staged=staged,
        stages=("answer",), timeout=0.01, memory=RepeatingMemory(),
    )

    assert run.staged.answer == "Usable before timeout"
    assert any(event["type"] == "emergency_timeout" for event in run.trace.events())
    assert any(event["type"] == "stage_error" and event.get("iteration") == "timeout_answer"
               for event in run.trace.events())


def test_prior_turn_result_id_is_rejected(tmp_path: Path) -> None:
    raw = ScriptModel([payload(answer="Raw initial"), payload(answer="Raw follow-up")])
    staged = ScriptModel([
        payload(searches=["authority"]), payload(), payload(answer="Initial"),
        payload(fetches=[HIT_ID]), payload(fetches=[HIT_ID]), payload(answer="Follow-up"),
    ])
    instance = ExperimentHarness(
        prompts={"research": "research", "core": "answer"},
        config=config(selection="model_selected"), raw_model=raw, staged_model=staged,
        search_transports=[Search()], source_loader=Loader(), trace_root=tmp_path,
    )
    run = instance.start("Question", [])
    instance.follow_up(run, "Next turn")

    rejections = [event for event in run.trace.events()
                  if event["type"] == "source_fetch_rejected" and event["turn"] == 1]
    assert len(rejections) == 2
    assert all(event["reason"] == "unknown_or_stale" for event in rejections)
    assert run.staged.answer == "Follow-up"


def test_first_fetchable_uses_common_selection_path_and_duplicate_is_not_loaded(tmp_path: Path) -> None:
    initial = record()
    loader = Loader()
    raw = ScriptModel([payload(answer="Raw answer")])
    staged = ScriptModel([
        payload(searches=["authority"]), payload(searches=["authority again"]),
        payload(), payload(answer="Staged answer"),
    ])
    run = harness(
        tmp_path, selection="first_fetchable", raw=raw, staged=staged,
        loader=loader, sources=[initial],
    )
    events = run.trace.events()

    assert loader.calls == []
    selected = [event for event in events if event["type"] == "source_fetch_selected"]
    assert selected == []
    assert any(event["type"] == "discovered_source_duplicate" for event in events)
    assert len(run.staged.state.sources) == 1


def test_first_fetchable_reserves_external_search_for_research_and_omits_selection(tmp_path: Path) -> None:
    search = Search()
    loader = Loader()
    raw = ScriptModel([payload(answer="Raw answer")])
    staged = ScriptModel([
        payload(notes=["research gap"], searches=["analyze query"], fetches=[HIT_ID]),
        payload(notes=["researching"], searches=["authority"], fetches=[HIT_ID]),
        payload(notes=["research complete"], fetches=[HIT_ID]),
        payload(answer="Staged answer", searches=["late query"], fetches=[HIT_ID]),
    ])

    run = harness(
        tmp_path, selection="first_fetchable", raw=raw, staged=staged,
        stages=("analyze", "research", "answer"), search=search, loader=loader,
    )

    assert run.staged.answer == "Staged answer"
    assert search.calls == 1
    assert len(loader.calls) == 1
    assert not any(event["type"] == "source_fetch_rejected" for event in run.trace.events())
    analyze_schema, research_schema, _, answer_schema = staged.schemas
    assert "search_queries" not in analyze_schema["properties"]
    assert "fetch_result_ids" not in analyze_schema["properties"]
    assert "search_queries" in research_schema["properties"]
    assert "fetch_result_ids" not in research_schema["properties"]
    assert "search_queries" not in answer_schema["properties"]
    assert "fetch_result_ids" not in answer_schema["properties"]


def test_first_fetchable_catalog_without_a_loaded_source_is_not_progress(tmp_path: Path) -> None:
    search = DistinctSearch()
    loader = FailingLoader()
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([
        payload(searches=["first failed fetch"]),
        payload(searches=["second failed fetch"]),
        payload(answer="Staged after no progress"),
    ])

    run = harness(
        tmp_path, selection="first_fetchable", raw=raw, staged=staged,
        search=search, loader=loader,
    )

    assert run.staged.answer == "Staged after no progress"
    assert search.calls == 2
    assert len(loader.calls) == 2
    stop = next(event for event in run.trace.events() if event["type"] == "research_no_progress")
    assert stop["stage"] == "research"
    assert stop["iteration"] == 2


def test_final_url_and_content_duplicates_do_not_append_sources(tmp_path: Path) -> None:
    existing = record("https://example.test/original", "same content", final_url="https://example.test/final")
    loaded = record(HIT_URL, "same content", final_url="https://example.test/new-final")
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([
        payload(searches=["authority"]), payload(fetches=[HIT_ID]), payload(),
        payload(answer="Staged"),
    ])
    run = harness(
        tmp_path, selection="model_selected", raw=raw, staged=staged,
        loader=Loader(loaded), sources=[existing],
    )
    duplicate = next(event for event in run.trace.events()
                     if event["type"] == "discovered_source_duplicate")
    assert duplicate["reason"] == "content_sha256"
    assert len(run.staged.state.sources) == 1


def test_selection_and_no_progress_configuration_validation() -> None:
    assert config(selection="model_selected").max_no_progress_iterations == 2
    assert config(selection="model_selected").max_iterations_per_stage == 3
    with pytest.raises(ValueError, match="first_fetchable.*model_selected"):
        config(selection="hidden_ranker")
    with pytest.raises(ValueError, match="max_no_progress_iterations.*positive integer"):
        parse_harness_toml(
            "stages=['answer']\n[memory]\nstrategy='full_context'\n"
            "[research]\nselection='first_fetchable'\nmax_no_progress_iterations=0\n"
        )
    with pytest.raises(ValueError, match="max_iterations_per_stage.*positive integer"):
        parse_harness_toml(
            "stages=['answer']\n[memory]\nstrategy='full_context'\n"
            "[research]\nselection='first_fetchable'\nmax_iterations_per_stage=0\n"
        )


def test_known_duplicate_result_does_not_consume_fetch_quota_before_loading(tmp_path: Path) -> None:
    initial = record()
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([payload(searches=["authority"]), payload(), payload(answer="Staged")])
    run = harness(
        tmp_path, selection="first_fetchable", raw=raw, staged=staged,
        sources=[initial], loader=Loader(), max_fetches=1,
    )

    selected = [event for event in run.trace.events() if event["type"] == "source_fetch_selected"]
    assert selected == []


def test_partial_search_errors_are_visible_without_losing_a_best_effort_answer(tmp_path: Path) -> None:
    raw = ScriptModel([payload(answer="Raw")])
    staged = ScriptModel([payload(searches=["authority"]), payload(), payload(answer="Staged")])
    run = harness(tmp_path, selection="first_fetchable", raw=raw, staged=staged,
                  search=PartialSearch(), loader=Loader())

    assert run.staged.answer == "Staged"
    assert "search fixture-search: one upstream page was unavailable" in run.staged.diagnostics
