from __future__ import annotations

import csv
import hashlib
import io
import json
import threading
import time
from pathlib import Path

import httpx
from fastapi.testclient import TestClient

from altbench import api as altbench_api
from altbench.api import PromptStore, _arm_snapshot, create_app
from altbench.contracts import ModelCallResult, ModelChoice, SearchHit, SourceInput, SourceRecord
from altbench.judge import BlindedJudge, _output_schema
from altbench.providers import (
    PlayMakerModelClient,
    _preserve_raw_provider_text,
    _provider_settings,
    _resolve_selected_provider,
    provider_options,
)
from altbench.trace import redact
from playmaker.providers.opencode_api import OpenCodeAPIProvider
from playmaker.providers.openai_compatible import OpenAICompatibleProvider


def _record(source: SourceInput) -> SourceRecord:
    text = "Starting Regulation B authority." if source.kind != "discovered_url" else "Adjacent FCRA authority."
    digest = hashlib.sha256(text.encode()).hexdigest()
    return SourceRecord(
        id=f"source-{source.kind}-{digest[:8]}", kind=source.kind,
        name=source.name or "Authority", origin=source.value,
        final_url=source.value if source.kind != "local_text" else None,
        text=text, sha256=digest, loaded_at="2026-08-13T00:00:00Z",
    )


class FakeLoader:
    def load(self, source: SourceInput) -> SourceRecord:
        if "unavailable" in source.value:
            raise ValueError("fixture source unavailable")
        return _record(source)


class FakeSearch:
    backend = "fake-search"

    def search(self, query: str) -> list[SearchHit]:
        assert "FCRA" in query
        return [SearchHit("FCRA authority", "https://example.test/fcra", "adjacent law")]


class FailingSearch:
    backend = "fixture_failure"
    transport_version = "1"

    def __init__(self) -> None:
        self.queries: list[str] = []

    def search(self, query: str) -> list[SearchHit]:
        self.queries.append(query)
        raise RuntimeError("fixture transport unavailable")


class BoundFailureModel:
    def __init__(self, choice: ModelChoice, arm_index: int, requests: list[str]):
        self.choice = choice
        self.arm_index = arm_index
        self.requests = requests
        self.research_calls = 0

    def call(self, messages, schema=None):
        del schema
        system = messages[0]["content"]
        request = messages[-1]["content"]
        self.requests.append(request)
        metrics = {"input_tokens": 1, "output_tokens": 1, "latency_ms": 1}
        if self.arm_index == 0:
            return ModelCallResult(json.dumps({
                "answer": "Raw remains isolated.", "notes": [],
                "search_queries": [], "memory_operations": [], "fetch_result_ids": [],
            }), metrics)
        if "planning stage" in system:
            return ModelCallResult(json.dumps({
                "answer": "", "notes": ["Research the discovery gap."], "search_queries": [],
                "memory_operations": [], "fetch_result_ids": [],
            }), metrics)
        if "research stage" in system:
            self.research_calls += 1
            query_number = min(self.research_calls, 7)
            queries = [f"query {query_number}"]
            if query_number == 1:
                queries.append("query 1")
            return ModelCallResult(json.dumps({
                "answer": "", "notes": [], "search_queries": queries,
                "memory_operations": [], "fetch_result_ids": [],
            }), metrics)
        return ModelCallResult(json.dumps({
            "answer": "Staged answered with available evidence.", "notes": [],
            "search_queries": [], "memory_operations": [], "fetch_result_ids": [],
        }), metrics)


class UrlOnlyModel:
    def __init__(self, choice: ModelChoice, arm_index: int, system_prompts: list[str]):
        self.choice = choice
        self.arm_index = arm_index
        self.system_prompts = system_prompts

    def call(self, messages, schema=None):
        del schema
        system = messages[0]["content"]
        self.system_prompts.append(system)
        metrics = {"input_tokens": 1, "output_tokens": 1, "latency_ms": 1}
        if "planning stage" in system or "research stage" in system:
            return ModelCallResult(json.dumps({
                "answer": "", "notes": ["Used the supplied source."],
                "search_queries": [], "memory_operations": [], "fetch_result_ids": [],
            }), metrics)
        answer = "Raw URL-only answer." if self.arm_index == 0 else "Staged URL-only answer."
        return ModelCallResult(json.dumps({
            "answer": answer, "notes": [], "search_queries": [], "memory_operations": [],
            "fetch_result_ids": [],
        }), metrics)


class FakeModel:
    def __init__(self, choice: ModelChoice, arm_index: int, *, raw_no_answer: bool = False):
        self.choice = choice
        self.arm_index = arm_index
        self.raw_no_answer = raw_no_answer

    def call(self, messages, schema=None):
        del schema
        system = messages[0]["content"]
        request = messages[-1]["content"]
        metrics = {"input_tokens": 10, "output_tokens": 5, "cost_usd": 0.001, "latency_ms": 2}
        if "planning stage" in system:
            value = {"answer": "", "notes": ["Application and adverse-action issues."],
                     "search_queries": [], "memory_operations": [], "fetch_result_ids": []}
        elif "research stage" in system:
            researched = "source-discovered_url" in request or "Adjacent FCRA authority" in request
            value = {"answer": "", "notes": ["Adjacent FCRA authority reviewed." if researched
                                                else "Check adjacent FCRA authority."],
                     "search_queries": [] if researched else ["FCRA adverse action"],
                     "memory_operations": [], "fetch_result_ids": []}
        else:
            if self.arm_index == 0 and self.raw_no_answer:
                return ModelCallResult("", metrics)
            follow_up = "concise product checklist" in request
            staged = self.arm_index == 1
            answer = (
                ("Staged checklist using discovered FCRA authority." if staged else "Raw checklist.")
                if follow_up else
                ("Staged initial answer using discovered FCRA authority." if staged else "Raw initial answer.")
            )
            value = {"answer": answer, "notes": [], "search_queries": [],
                     "memory_operations": [], "fetch_result_ids": []}
        return ModelCallResult(json.dumps(value), metrics)


def _model_builder(*, raw_no_answer: bool = False):
    def build(choice: ModelChoice):
        index = 0

        def factory():
            nonlocal index
            client = FakeModel(choice, index, raw_no_answer=raw_no_answer)
            index += 1
            return client

        return factory
    return build


def _judge_factory():
    def runner(prompt: str, artifact_dir: Path):
        follow_up = "checklist" in prompt
        profiles = {}
        for label, base in (("candidate_a", 62), ("candidate_b", 82)):
            if label == "candidate_b" and "Candidate B:" not in prompt:
                continue
            score = base + (3 if follow_up else 0)
            profiles[label] = {
                "dimensions": {
                    name: {"score": score, "rationale": f"{label} {name}"}
                    for name in (
                        "legal_accuracy", "material_issue_coverage",
                        "practical_usefulness_actionability", "source_support_traceability",
                        "communication_quality",
                    )
                },
                "weighted_aggregate": score,
                "material_findings": [f"finding for {label}"],
            }
        return {"candidates": profiles, "comparison": "Candidate B is more complete."}, {"fixture": True}

    return BlindedJudge(runner=runner, shuffle=lambda arms: None)


def _project(root: Path, *, search_transports: str = '["official_federal"]') -> None:
    (root / "prompts").mkdir(parents=True)
    (root / "config").mkdir()
    values = {
        "core": "Core legal prompt.",
        "analyze": "Work as the planning stage.",
        "research": "Work as the research stage.",
        "judge": "Judge both blinded candidates.",
    }
    for name, text in values.items():
        (root / "prompts" / f"{name}.md").write_text(text, encoding="utf-8")
    (root / "config" / "harness.toml").write_text(
        'stages = ["analyze", "research", "answer"]\n'
        '[memory]\nstrategy = "lexical_tools"\nslice_chars = 500\n'
        f'[research]\nsearch_transports = {search_transports}\n'
        'selection = "first_fetchable"\nmax_queries_per_turn = 6\n'
        'max_results_per_transport = 5\nmax_fetches_per_query = 3\n'
        'max_no_progress_iterations = 2\n',
        encoding="utf-8",
    )


def _wait(client: TestClient, run_id: str, *, evaluation: bool = False) -> dict:
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        snapshot = client.get(f"/api/runs/{run_id}").json()
        if evaluation:
            if snapshot["evaluation"]["status"] != "running":
                return snapshot
        elif not snapshot["action_running"]:
            return snapshot
        time.sleep(0.01)
    raise AssertionError("background API action did not finish")


def test_one_answer_judge_schema_does_not_require_a_missing_candidate() -> None:
    # A one-answer run must not require a made-up peer profile in the judge schema.
    assert _output_schema(("candidate_a",))["properties"]["candidates"]["required"] == ["candidate_a"]


def test_openai_compatible_plain_text_call_omits_json_response_format() -> None:
    captured: dict[str, object] = {}
    def response(request):
        captured.update(json.loads(request.content))
        return httpx.Response(200, json={"choices": [{"message": {"content": "plain text"}}]}, request=request)
    plain = OpenAICompatibleProvider("https://example.test", "small", "fixture-key",
                                     transport=httpx.MockTransport(response))
    assert PlayMakerModelClient(plain, ModelChoice("fixture", "small")).call(
        [{"role": "user", "content": "Answer."}], schema=None).text == "plain text"
    assert "response_format" not in captured


def test_literal_provider_credential_is_rejected_without_echoing_its_value() -> None:
    with __import__("pytest").raises(ValueError, match="environment credential") as exc_info:
        _resolve_selected_provider({"api_key": "private-fixture-value"})
    assert "private-fixture-value" not in str(exc_info.value)


def test_provider_environment_name_indirection_is_allowed_only_for_allowlisted_credentials(monkeypatch) -> None:
    monkeypatch.setenv("OPENCODE_GO_API_KEY", "fixture")
    assert _resolve_selected_provider({"style": "opencode-go", "api_key_env": "OPENCODE_GO_API_KEY"})


def test_prompt_store_refresh_cannot_observe_a_mixed_save(tmp_path: Path, monkeypatch) -> None:
    _project(tmp_path / "prompts")
    store = PromptStore(tmp_path / "prompts")
    old = store.values()
    new = {name: f"new {name}" for name in old}
    new["harness"] = old["harness"]
    original_load = store._load
    def interleaved_load():
        loaded = original_load()
        store.save(new)
        return loaded
    monkeypatch.setattr(store, "_load", interleaved_load)
    refreshed = store.refresh_unchanged(old, old)
    assert refreshed == old


def test_prompt_store_uses_versioned_core_without_changing_frozen_core(tmp_path: Path) -> None:
    _project(tmp_path)
    frozen_core = (tmp_path / "prompts" / "core.md").read_text(encoding="utf-8")
    versioned_core = "Core legal prompt. Do not invent legal rules, citations, or facts."
    (tmp_path / "prompts" / "core-v2.md").write_text(versioned_core, encoding="utf-8")

    store = PromptStore(tmp_path)
    assert store.values()["core"] == versioned_core

    edited = store.values()
    edited["core"] = versioned_core + " Edited."
    store.save(edited)

    assert (tmp_path / "prompts" / "core.md").read_text(encoding="utf-8") == frozen_core
    assert (tmp_path / "prompts" / "core-v2.md").read_text(encoding="utf-8") == edited["core"]


def test_starting_source_failure_is_visible_in_normal_run_snapshot(tmp_path: Path) -> None:
    _project(tmp_path)
    app = create_app(
        root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder(),
        source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
        judge_factory=_judge_factory,
        providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}],
    )
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        response = client.post("/api/runs", json={
            "question": "Question", "sources": [{"kind": "url", "value": "https://example.test/unavailable"}],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts,
        })
        snapshot = _wait(client, response.json()["run_id"])

    assert any("fixture source unavailable" in item for item in snapshot["diagnostics"])


def test_follow_up_exception_sets_both_arms_to_terminal_status(tmp_path: Path, monkeypatch) -> None:
    _project(tmp_path)
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder(),
                     source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
                     judge_factory=_judge_factory,
                     providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}])
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        run_id = client.post("/api/runs", json={"question": "Question", "sources": [],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts}).json()["run_id"]
        _wait(client, run_id)
        entry = app.state.altbench_runs[run_id]
        monkeypatch.setattr(entry.harness, "_run_pair", lambda *args, **kwargs: (_ for _ in ()).throw(RuntimeError("boom")))
        client.post(f"/api/runs/{run_id}/follow-ups", json={"message": "Follow up"})
        snapshot = _wait(client, run_id)

    assert snapshot["raw"]["status"] != "running"
    assert snapshot["staged"]["status"] != "running"


def test_returned_judge_error_does_not_become_next_score_or_resource_baseline(tmp_path: Path) -> None:
    class Judge:
        calls = 0

        def evaluate(self, *, run, judge_prompt, prior):
            del run, judge_prompt
            self.calls += 1
            if self.calls == 1:
                return {"status": "error", "error": "fixture judge error"}
            assert prior is None
            return {"status": "complete", "profiles": {}, "aggregates": {}, "findings": {},
                    "comparison": "", "mapping": {}}

    judge = Judge()
    _project(tmp_path)
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder(),
                     source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
                     judge_factory=lambda: judge,
                     providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}])
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        run_id = client.post("/api/runs", json={"question": "Question", "sources": [],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts}).json()["run_id"]
        _wait(client, run_id)
        client.post(f"/api/runs/{run_id}/evaluate")
        assert _wait(client, run_id, evaluation=True)["evaluation"]["status"] == "error"
        client.post(f"/api/runs/{run_id}/evaluate")
        second = _wait(client, run_id, evaluation=True)

    assert second["evaluation"]["status"] == "complete"


def test_disputed_answer_snapshot_keeps_assistant_history_message() -> None:
    from altbench.harness import ArmResult
    from altbench.contracts import RunState

    state = RunState("run", "raw", "Question", {}, history=[{"role": "assistant", "content": "Answer"}])
    snapshot = _arm_snapshot(ArmResult("raw", state, answer="Answer"))

    assert snapshot["messages"][-1] == {"role": "assistant", "content": snapshot["answer"]}


def test_disputed_per_run_transport_cancellation_callbacks_do_not_leak(tmp_path: Path) -> None:
    class CallbackSearch(FakeSearch):
        def __init__(self):
            self.cancel_check = None

        def set_cancel_check(self, callback):
            self.cancel_check = callback

    transports: list[CallbackSearch] = []
    def transport_factory():
        transport = CallbackSearch()
        transports.append(transport)
        return transport

    _project(tmp_path)
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder(),
                     source_loader_factory=FakeLoader, search_transport_factory=transport_factory,
                     judge_factory=_judge_factory,
                     providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}])
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        payload = {"question": "Question", "sources": [],
                   "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts}
        first = client.post("/api/runs", json=payload).json()["run_id"]
        second = client.post("/api/runs", json=payload).json()["run_id"]
        _wait(client, first); _wait(client, second)
    app.state.altbench_runs[first].run.staged.state.metadata["cancel_requested"] = True

    assert len(transports) == 2
    assert transports[0].cancel_check() is True
    assert transports[1].cancel_check() is False


def test_disputed_barrier_arm_completion_snapshot_has_no_answer_history_mismatch() -> None:
    from altbench.api import RunEntry, _snapshot
    from altbench.harness import ArmResult, BenchmarkRun
    from altbench.trace import JsonlTrace
    from altbench.contracts import RunState
    from tempfile import TemporaryDirectory
    from pathlib import Path

    with TemporaryDirectory() as directory:
        trace = JsonlTrace(Path(directory))
        raw = ArmResult("raw", RunState("run", "raw", "Question", {}), status="running")
        staged_state = RunState("run", "staged", "Question", {}, history=[{"role": "assistant", "content": "Done"}])
        staged = ArmResult("staged", staged_state, status="answered", answer="Done")
        entry = RunEntry(BenchmarkRun("run", trace, raw, staged), "judge", {})
        barrier = threading.Barrier(2)
        result: dict[str, object] = {}
        thread = threading.Thread(target=lambda: (barrier.wait(), result.update(_snapshot(entry))))
        thread.start(); barrier.wait(); thread.join()

    snapshot = result
    assert snapshot["raw"]["status"] == "running"
    assert snapshot["staged"]["messages"][-1] == {"role": "assistant", "content": "Done"}


def test_published_snapshot_is_bounded_and_full_trace_is_on_demand(tmp_path: Path) -> None:
    _project(tmp_path)
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder(),
                     source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
                     judge_factory=_judge_factory,
                     providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}])
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        run_id = client.post("/api/runs", json={"question": "Question", "sources": [],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts}).json()["run_id"]
        _wait(client, run_id)
        entry = app.state.altbench_runs[run_id]
        for index in range(100):
            entry.run.trace.append({"type": "large_trace_fixture", "index": index})
        from altbench.api import _publish
        _publish(entry)
        normal = client.get(f"/api/runs/{run_id}").json()
        full = client.get(f"/api/runs/{run_id}/trace").json()

    assert "events" not in normal
    assert normal["event_count"] >= 100
    assert len(normal["recent_events"]) == 20
    assert full["run_id"] == run_id
    assert len(full["events"]) == normal["event_count"]


def test_published_snapshot_changes_only_at_arm_completion_boundaries(tmp_path: Path) -> None:
    from altbench.api import RunEntry, _publish, _snapshot
    from altbench.harness import ArmResult, BenchmarkRun
    from altbench.trace import JsonlTrace
    from altbench.contracts import RunState

    trace = JsonlTrace(tmp_path / "trace")
    raw = ArmResult("raw", RunState("run", "raw", "Question", {}), status="running")
    staged = ArmResult("staged", RunState("run", "staged", "Question", {}), status="running")
    entry = RunEntry(BenchmarkRun("run", trace, raw, staged), "judge", {})
    _publish(entry)
    initial = _snapshot(entry)
    barrier = threading.Barrier(2)

    def complete_raw() -> None:
        barrier.wait()
        raw.answer = "Raw answer"
        raw.status = "answered"
        raw.state.history.append({"role": "assistant", "content": "Raw answer"})
        _publish(entry)

    thread = threading.Thread(target=complete_raw)
    thread.start(); barrier.wait(); thread.join()
    after_raw = _snapshot(entry)

    assert initial["raw"]["status"] == initial["staged"]["status"] == "running"
    assert after_raw["raw"]["answer"] == "Raw answer"
    assert after_raw["staged"]["status"] == "running"


def test_cancel_remains_responsive_while_a_follow_up_worker_is_blocked(tmp_path: Path, monkeypatch) -> None:
    _project(tmp_path)
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder(),
                     source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
                     judge_factory=_judge_factory,
                     providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}])
    entered = threading.Event()
    release = threading.Event()
    worker_observed_cancel: list[bool] = []
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        run_id = client.post("/api/runs", json={"question": "Question", "sources": [],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts}).json()["run_id"]
        _wait(client, run_id)
        entry = app.state.altbench_runs[run_id]

        def blocked_pair(*_args, **_kwargs) -> None:
            entered.set()
            assert release.wait(timeout=2)
            worker_observed_cancel.append(entry.cancel_signal.is_set())
            for arm in (entry.run.raw, entry.run.staged):
                arm.status = "answered"

        monkeypatch.setattr(entry.harness, "_run_pair", blocked_pair)
        client.post(f"/api/runs/{run_id}/follow-ups", json={"message": "Blocked follow-up"})
        assert entered.wait(timeout=1)
        started = time.monotonic()
        response = client.post(f"/api/runs/{run_id}/cancel")
        elapsed = time.monotonic() - started
        snapshot = response.json()
        assert elapsed < 0.25
        assert snapshot["action_running"] is True
        assert snapshot["raw"]["status"] == snapshot["staged"]["status"] == "running"
        assert entry.cancel_signal.is_set()
        assert entry.run.raw.state.metadata["cancel_requested"] is True
        assert entry.run.staged.state.metadata["cancel_requested"] is True
        release.set()
        _wait(client, run_id)

    assert worker_observed_cancel == [True]


def test_cancel_trace_io_does_not_hold_the_run_entry_lock(tmp_path: Path, monkeypatch) -> None:
    _project(tmp_path)
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder(),
                     source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
                     judge_factory=_judge_factory,
                     providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}])
    work_entered = threading.Event()
    work_release = threading.Event()
    append_entered = threading.Event()
    append_release = threading.Event()
    cancel_done = threading.Event()
    get_done = threading.Event()
    cancel_response: list[object] = []
    get_response: list[object] = []
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        run_id = client.post("/api/runs", json={"question": "Question", "sources": [],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts}).json()["run_id"]
        _wait(client, run_id)
        entry = app.state.altbench_runs[run_id]

        def blocked_pair(*_args, **_kwargs) -> None:
            work_entered.set()
            assert work_release.wait(timeout=3)
            for arm in (entry.run.raw, entry.run.staged):
                arm.status = "answered"

        original_append = entry.run.trace.append
        def blocked_append(event) -> None:
            if event.get("type") == "run_cancellation_requested":
                append_entered.set()
                assert append_release.wait(timeout=3)
            original_append(event)

        monkeypatch.setattr(entry.harness, "_run_pair", blocked_pair)
        monkeypatch.setattr(entry.run.trace, "append", blocked_append)
        client.post(f"/api/runs/{run_id}/follow-ups", json={"message": "Blocked follow-up"})
        assert work_entered.wait(timeout=1)

        def cancel_request() -> None:
            cancel_response.append(client.post(f"/api/runs/{run_id}/cancel"))
            cancel_done.set()

        def get_request() -> None:
            get_response.append(client.get(f"/api/runs/{run_id}"))
            get_done.set()

        cancel_thread = threading.Thread(target=cancel_request)
        cancel_thread.start()
        assert append_entered.wait(timeout=1)
        get_thread = threading.Thread(target=get_request)
        get_thread.start()
        get_was_responsive = get_done.wait(timeout=0.2)
        append_release.set()
        cancel_thread.join(timeout=2); get_thread.join(timeout=2)
        work_release.set()
        _wait(client, run_id)

    assert get_was_responsive
    assert cancel_done.is_set() and cancel_response[0].status_code == 200
    assert get_response[0].status_code == 200
    assert entry.cancel_signal.is_set()
    assert entry.run.raw.state.metadata["cancel_requested"] is True
    assert entry.run.staged.state.metadata["cancel_requested"] is True


def test_runtime_assembled_degraded_workspace_lifecycle(tmp_path: Path, monkeypatch) -> None:
    class LifecycleModel:
        def __init__(self, choice: ModelChoice, arm: int) -> None:
            self.choice = choice
            self.arm = arm
            self.calls = 0

        def call(self, messages, schema=None):
            del messages, schema
            self.calls += 1
            if self.arm == 0:
                if self.calls == 2:
                    return ModelCallResult("")
                answer = "Raw initial answer" if self.calls == 1 else "Raw reused answer"
                return ModelCallResult(json.dumps({"answer": answer, "notes": [], "memory_operations": [],
                                                    "search_queries": [], "fetch_result_ids": []}))
            return ModelCallResult(json.dumps({"answer": f"Workspace alternate prose {self.calls}", "finish": True,
                                                "memory_operations": [], "search_queries": [], "fetch_result_ids": [],
                                                "pin_operations": []}))

    model_index = 0
    def builder(choice: ModelChoice):
        def factory():
            nonlocal model_index
            model = LifecycleModel(choice, model_index)
            model_index += 1
            return model
        return factory

    class LifecycleJudge:
        def __init__(self) -> None:
            self.calls = 0

        def evaluate(self, *, run, judge_prompt, prior):
            del run, judge_prompt
            self.calls += 1
            if self.calls == 1:
                return {"status": "complete", "profiles": {"raw": {}, "staged": {}},
                        "aggregates": {"raw": 70, "staged": 80}, "findings": {}, "comparison": "", "mapping": {}}
            if self.calls == 2:
                return {"status": "error", "error": "fixture judge error"}
            assert prior is not None and prior["status"] == "complete"
            return {"status": "complete", "profiles": {"staged": {}}, "aggregates": {"staged": 82},
                    "findings": {}, "comparison": "", "mapping": {}}

    _project(tmp_path)
    (tmp_path / "config" / "harness.toml").write_text(
        'stages = ["builtin:workspace"]\n[workspace]\nmax_iterations = 2\nmin_iterations = 1\n'
        'max_pins = 2\nmax_pin_chars = 200\nmax_pin_slice_chars = 100\nreview_on_finish = false\n'
        '[memory]\nstrategy = "full_context"\nretrievers = ["builtin:lexical"]\nassembler = "builtin:bounded"\n'
        '[research]\ntransports = []\nselection = "first_fetchable"\n', encoding="utf-8")
    judge = LifecycleJudge()
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=builder,
                     source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
                     judge_factory=lambda: judge,
                     providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}])
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        run_id = client.post("/api/runs", json={"question": "Question", "sources": [
            {"kind": "url", "value": "https://example.test/reg-b"},
            {"kind": "url", "value": "https://example.test/unavailable"}],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts}).json()["run_id"]
        initial = _wait(client, run_id)
        assert initial["raw"]["answer"] == "Raw initial answer"
        assert initial["staged"]["answer"] == "Workspace alternate prose 1"
        assert any("fixture source unavailable" in item for item in initial["diagnostics"])
        assert any("alternate prose field: answer" in item for item in initial["staged"]["diagnostics"])

        client.post(f"/api/runs/{run_id}/evaluate")
        assert _wait(client, run_id, evaluation=True)["evaluation"]["status"] == "complete"
        client.post(f"/api/runs/{run_id}/follow-ups", json={"message": "One-answer turn"})
        one_answer = _wait(client, run_id)
        assert one_answer["raw"]["status"] == "no_answer"
        assert one_answer["staged"]["answer"] == "Workspace alternate prose 2"
        client.post(f"/api/runs/{run_id}/evaluate")
        assert _wait(client, run_id, evaluation=True)["evaluation"]["status"] == "error"
        client.post(f"/api/runs/{run_id}/evaluate")
        recovered = _wait(client, run_id, evaluation=True)
        assert set(recovered["evaluation"]["profiles"]) == {"staged"}

        entry = app.state.altbench_runs[run_id]
        original_pair = entry.harness._run_pair
        monkeypatch.setattr(entry.harness, "_run_pair", lambda *_args, **_kwargs: (_ for _ in ()).throw(RuntimeError("fixture follow-up failure")))
        client.post(f"/api/runs/{run_id}/follow-ups", json={"message": "Fail visibly"})
        failed = _wait(client, run_id)
        assert failed["raw"]["status"] != "running" and failed["staged"]["status"] != "running"
        assert any("Follow-up failed" in item for item in failed["raw"]["diagnostics"])
        monkeypatch.setattr(entry.harness, "_run_pair", original_pair)
        client.post(f"/api/runs/{run_id}/follow-ups", json={"message": "Reuse after failure"})
        reused = _wait(client, run_id)
        assert reused["raw"]["answer"] == "Raw reused answer"
        assert "events" not in reused and reused["event_count"] > 0
        trace = client.get(f"/api/runs/{run_id}/trace").json()
        assert len(trace["events"]) == reused["event_count"]


def test_follow_up_failure_does_not_publish_the_prior_turn_answer(tmp_path: Path, monkeypatch) -> None:
    _project(tmp_path)
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder(),
                     source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
                     judge_factory=_judge_factory,
                     providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}])
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        run_id = client.post("/api/runs", json={"question": "Question", "sources": [],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"}, "prompts": prompts}).json()["run_id"]
        initial = _wait(client, run_id)
        assert initial["staged"]["answer"]
        entry = app.state.altbench_runs[run_id]
        monkeypatch.setattr(entry.harness, "_run_pair", lambda *_args, **_kwargs: (_ for _ in ()).throw(RuntimeError("boom")))
        client.post(f"/api/runs/{run_id}/follow-ups", json={"message": "Failed turn"})
        failed = _wait(client, run_id)

    assert failed["staged"]["status"] == "no_answer"
    assert "answer" not in failed["staged"]


def test_raw_completion_does_not_publish_a_peer_mid_answer_history_update(tmp_path: Path) -> None:
    from altbench.api import RunEntry, _publish, _snapshot
    from altbench.harness import ArmResult, BenchmarkRun
    from altbench.trace import JsonlTrace
    from altbench.contracts import RunState

    trace = JsonlTrace(tmp_path / "trace")
    raw = ArmResult("raw", RunState("run", "raw", "Question", {}), status="answered", answer="Raw")
    staged = ArmResult("staged", RunState("run", "staged", "Question", {}), status="running")
    entry = RunEntry(BenchmarkRun("run", trace, raw, staged), "judge", {})
    _publish(entry)
    entered = threading.Event()
    release = threading.Event()

    def update_staged() -> None:
        staged.answer = "Staged"
        entered.set()
        assert release.wait(timeout=2)
        staged.state.history.append({"role": "assistant", "content": "Staged"})

    worker = threading.Thread(target=update_staged)
    worker.start()
    assert entered.wait(timeout=1)
    _publish(entry, raw)
    snapshot = _snapshot(entry)
    release.set(); worker.join()

    assert "answer" not in snapshot["staged"] or snapshot["staged"]["messages"][-1] == {
        "role": "assistant", "content": snapshot["staged"]["answer"]
    }


def test_polaris_provider_uses_fixed_model_without_json_mode(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("POLARIS_API_KEY", "fixture-key")
    settings = _provider_settings()
    assert settings["polaris"] == {
        "style": "openai_compatible",
        "endpoint": "https://polaris-themis-lime.tail8cee6e.ts.net/v1/brains/themis_lime",
        "api_key": "${POLARIS_API_KEY}",
        "model": "polaris-advisor",
        "supports_json_mode": False,
        "fixed_model_catalog": True,
    }
    assert next(option for option in provider_options() if option["name"] == "polaris") == {
        "name": "polaris", "style": "openai_compatible", "efforts": ["default"],
    }
    monkeypatch.setattr(
        altbench_api, "provider_options",
        lambda: [{"name": "polaris", "style": "openai_compatible", "efforts": ["default"]}],
    )
    monkeypatch.setattr(
        "altbench.providers._provider_settings", lambda: {"polaris": settings["polaris"]},
    )
    monkeypatch.setattr(
        "playmaker.provider_models.query_provider_models",
        lambda _settings: pytest.fail("Polaris must not query a /models endpoint"),
    )
    discovered = altbench_api._discover_providers()
    assert next(item for item in discovered if item["name"] == "polaris") == {
        "name": "polaris", "models": ["polaris-advisor"], "efforts": ["default"],
    }

    requests: list[httpx.Request] = []

    def response(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json={
            "choices": [{"message": {"content": "Polaris answer."}, "finish_reason": "stop"}],
        }, request=request)

    provider = OpenAICompatibleProvider(
        settings["polaris"]["endpoint"], "polaris-advisor", "fixture-key",
        transport=httpx.MockTransport(response), provider_name="openai_compatible",
    )
    provider._altbench_supports_json_mode = False
    result = PlayMakerModelClient(
        provider, ModelChoice("polaris", "polaris-advisor", "default"),
    ).call([{"role": "user", "content": "Answer."}], schema={"type": "object"})

    assert result.text == "Polaris answer."
    assert len(requests) == 1
    assert requests[0].url.path.endswith("/chat/completions")
    assert "response_format" not in json.loads(requests[0].content)


def test_complete_demo_flow_and_partial_no_answer_evaluation(tmp_path: Path) -> None:
    assert _output_schema()["properties"]["candidates"]["required"] == [
        "candidate_a", "candidate_b",
    ]
    provider_requests = 0

    def provider_response(request):
        nonlocal provider_requests
        provider_requests += 1
        return httpx.Response(
            200,
            json={"choices": [{"message": {"content": "Useful answer despite invalid JSON."},
                                "finish_reason": "stop"}]},
            request=request,
        )

    provider = OpenCodeAPIProvider(
        "deepseek-v4-flash-free", "fixture-key", provider_name="opencode_zen",
        transport=httpx.MockTransport(provider_response),
    )
    _preserve_raw_provider_text(provider)
    bridged = PlayMakerModelClient(
        provider, ModelChoice("opencode-zen", "deepseek-v4-flash-free", "minimal"),
    ).call([{"role": "user", "content": "Answer."}], schema={"type": "object"})
    assert bridged.text == "Useful answer despite invalid JSON."
    assert provider_requests == 1

    compatible_requests = 0

    def compatible_response(request):
        nonlocal compatible_requests
        compatible_requests += 1
        return httpx.Response(200, json={
            "choices": [{
                "message": {"content": "Exact truncated candidate."},
                "finish_reason": "length",
            }],
            "usage": {"prompt_tokens": 11, "completion_tokens": 7, "total_tokens": 18},
        }, request=request)

    compatible = OpenAICompatibleProvider(
        "https://example.test", "small", "fixture-key",
        transport=httpx.MockTransport(compatible_response),
    )
    compatible_result = PlayMakerModelClient(
        compatible, ModelChoice("fixture", "small", "default"),
    ).call([{"role": "user", "content": "Answer."}], schema={"type": "object"})
    assert compatible_result.text == "Exact truncated candidate."
    assert compatible_result.metrics["finish_reason"] == "length"
    assert compatible_result.metrics["input_tokens"] == 11
    assert compatible_result.metrics["output_tokens"] == 7
    assert compatible_result.metrics["total_tokens"] == 18
    assert compatible_requests == 1
    assert redact("https://example.test/data?api_key=private&item=public") == (
        "https://example.test/data?api_key=%5BREDACTED%5D&item=public"
    )

    _project(tmp_path)
    app = create_app(
        root=tmp_path, trace_root=tmp_path / "runs",
        model_factory_builder=_model_builder(),
        source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
        judge_factory=_judge_factory,
        providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}],
    )
    with TestClient(app) as client:
        bootstrap = client.get("/api/bootstrap").json()
        assert bootstrap["model"] == {
            "provider": "chatgpt",
            "model": "gpt-5.6-luna",
            "effort": "medium",
        }
        assert bootstrap["providers"][0]["models"] == ["weak"]
        saved = dict(bootstrap["prompts"])
        saved["core"] = "Core legal prompt, edited."
        assert client.post("/api/prompts", json=saved).status_code == 200
        invalid = dict(saved)
        invalid["harness"] = "not = [valid"
        response = client.post("/api/prompts", json=invalid)
        assert response.status_code == 400
        assert "Harness TOML needs fixing" in response.text
        after_error = client.get("/api/bootstrap").json()
        assert after_error["prompts"] == saved

        request = {
            "question": "What notices are required?",
            "sources": [
                {"kind": "url", "value": "https://example.test/reg-b"},
                {"kind": "url", "value": "https://example.test/unavailable"},
            ],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"},
            "prompts": saved,
        }
        started = client.post("/api/runs", json=request)
        assert started.status_code == 200
        run_id = started.json()["run_id"]
        initial = _wait(client, run_id)
        assert initial["raw"]["answer"] == "Raw initial answer."
        assert "discovered FCRA" in initial["staged"]["answer"]
        run_entry = app.state.altbench_runs[run_id]
        assert run_entry.run.raw.state.sources.keys() != run_entry.run.staged.state.sources.keys()
        assert len(run_entry.run.raw.state.sources) == 1
        assert len(run_entry.run.staged.state.discoveries) == 1

        run_dir = tmp_path / "runs" / run_id
        assert (run_dir / "events.jsonl").exists()
        assert (run_dir / "starting-snapshot.json").exists()
        assert (run_dir / "prompt-core.md").read_text() == saved["core"]
        before = (run_dir / "events.jsonl").read_text().splitlines()
        assert any(json.loads(line)["type"] == "starting_source_error" for line in before)
        model_call = next(json.loads(line) for line in before if json.loads(line)["type"] == "model_call")
        assert model_call["metrics"]["input_tokens"] == 10
        assert model_call["metrics"]["output_tokens"] == 5
        assert isinstance(model_call["raw_output"], str)
        assert model_call["raw_output"]

        assert client.post(f"/api/runs/{run_id}/evaluate").status_code == 200
        evaluated = _wait(client, run_id, evaluation=True)
        assert evaluated["evaluation"]["status"] == "complete"
        assert set(evaluated["evaluation"]["profiles"]) == {"raw", "staged"}
        assert evaluated["evaluation"]["aggregates"]["staged"] > evaluated["evaluation"]["aggregates"]["raw"]
        history = client.get("/api/history").json()
        assert len(history["observations"]) == 1
        initial_history = history["observations"][0]
        assert initial_history["status"] == "evaluated"
        assert initial_history["profiles"] == evaluated["evaluation"]["profiles"]
        assert initial_history["aggregates"] == evaluated["evaluation"]["aggregates"]
        assert initial_history["resources"] == evaluated["evaluation"]["incremental_resources"]
        assert initial_history["turn_started_at"]
        assert initial_history["evaluated_at"]
        assert initial_history["comparison"] == evaluated["evaluation"]["comparison"]

        follow = "Format this as a concise product checklist."
        assert client.post(f"/api/runs/{run_id}/follow-ups", json={"message": follow}).status_code == 200
        followed = _wait(client, run_id)
        assert followed["turn"] == 1
        assert followed["raw"]["messages"][-2]["content"] == follow
        assert followed["staged"]["messages"][-2]["content"] == follow
        assert "checklist" in followed["raw"]["answer"]
        assert "checklist" in followed["staged"]["answer"]
        assert client.post(f"/api/runs/{run_id}/evaluate").status_code == 200
        reevaluated = _wait(client, run_id, evaluation=True)
        assert reevaluated["evaluation"]["profiles"]["raw"]["legal_accuracy"]["delta"] == 3
        assert reevaluated["evaluation"]["incremental_resources"]["raw"]["calls"] == 1
        history = client.get("/api/history").json()
        assert [item["turn"] for item in history["observations"]] == [0, 1]
        excluded = client.patch(
            f"/api/history/{run_id}/turns/0",
            json={"excluded": True, "exclusion_reason": "Contaminated setup",
                  "operator_note": "Preserve this note."},
        )
        assert excluded.status_code == 200
        excluded_history = excluded.json()
        assert excluded_history["observations"][0]["included"] is False
        assert excluded_history["groups"][0]["included_trials"] == 1
        assert excluded_history["groups"][0]["raw_average"] == 65
        restored = client.patch(
            f"/api/history/{run_id}/turns/0", json={"excluded": False}
        ).json()
        assert restored["observations"][0]["included"] is True
        assert restored["observations"][0]["operator_note"] == "Preserve this note."
        csv_response = client.get("/api/history.csv")
        assert csv_response.status_code == 200
        assert csv_response.headers["content-disposition"] == (
            'attachment; filename="altbench-run-history.csv"'
        )
        csv_rows = list(csv.DictReader(io.StringIO(csv_response.text)))
        assert [int(row["turn"]) for row in csv_rows] == [0, 1]
        after = (run_dir / "events.jsonl").read_text().splitlines()
        assert after[: len(before)] == before
        assert len(after) > len(before)
        assert (run_dir / "judgment-turn-1.json").exists()

        # Clear is deliberately a frontend-only matter reset: neither prompt
        # persistence nor API run state has a clear/reset endpoint or side effect.
        assert client.post("/api/clear").status_code == 404
        assert client.get("/api/bootstrap").json()["prompts"] == saved

    partial_root = tmp_path / "partial"
    _project(partial_root)
    partial_app = create_app(
        root=partial_root, trace_root=partial_root / "runs",
        model_factory_builder=_model_builder(raw_no_answer=True),
        source_loader_factory=FakeLoader, search_transport_factory=FakeSearch,
        judge_factory=_judge_factory,
        providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}],
    )
    with TestClient(partial_app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        response = client.post("/api/runs", json={
            "question": "What notices are required?", "sources": [],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"},
            "prompts": prompts,
        })
        run_id = response.json()["run_id"]
        completed = _wait(client, run_id)
        assert completed["raw"]["status"] == "no_answer"
        assert completed["staged"]["status"] == "answered"
        client.post(f"/api/runs/{run_id}/evaluate")
        evaluated = _wait(client, run_id, evaluation=True)
        assert set(evaluated["evaluation"]["profiles"]) == {"staged"}
        assert "raw" not in evaluated["evaluation"]["aggregates"]

    failure_root = tmp_path / "bounded-failure"
    _project(failure_root)
    requests: list[str] = []
    model_index = 0

    def bounded_builder(choice: ModelChoice):
        def factory():
            nonlocal model_index
            model = BoundFailureModel(choice, model_index, requests)
            model_index += 1
            return model
        return factory

    failing_search = FailingSearch()
    failure_app = create_app(
        root=failure_root, trace_root=failure_root / "runs",
        model_factory_builder=bounded_builder,
        source_loader_factory=FakeLoader,
        search_transport_factory=lambda: failing_search,
        judge_factory=_judge_factory,
        providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}],
    )
    with TestClient(failure_app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        response = client.post("/api/runs", json={
            "question": "Answer despite failed discovery.", "sources": [],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"},
            "prompts": prompts,
        })
        run_id = response.json()["run_id"]
        completed = _wait(client, run_id)
        assert completed["raw"]["answer"] == "Raw remains isolated."
        assert completed["staged"]["answer"] == "Staged answered with available evidence."
        assert failing_search.queries == ["query 1", "query 2"]
        assert any("Search produced no new results" in request for request in requests)
        assert not failure_app.state.altbench_runs[run_id].run.raw.state.observations
        events = client.get(f"/api/runs/{run_id}/trace").json()["events"]
        assert len([event for event in events if event["type"] == "search_attempt"]) == 2
        assert len([event for event in events if event["type"] == "search_duplicate"]) == 1
        assert len([event for event in events if event["type"] == "research_no_progress"]) == 1
        assert all(event.get("arm") != "raw" for event in events if event["type"].startswith("search"))
        client.post(f"/api/runs/{run_id}/evaluate")
        _wait(client, run_id, evaluation=True)
        judge_input = (failure_root / "runs" / run_id / "judge-turn-0-input.txt").read_text()
        assert "Search produced no new results" not in judge_input

    url_only_root = tmp_path / "url-only"
    _project(url_only_root, search_transports="[]")
    url_only_prompts: list[str] = []
    url_only_index = 0

    def url_only_builder(choice: ModelChoice):
        def factory():
            nonlocal url_only_index
            model = UrlOnlyModel(choice, url_only_index, url_only_prompts)
            url_only_index += 1
            return model
        return factory

    url_only_app = create_app(
        root=url_only_root, trace_root=url_only_root / "runs",
        model_factory_builder=url_only_builder,
        source_loader_factory=FakeLoader,
        judge_factory=_judge_factory,
        providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}],
    )
    with TestClient(url_only_app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        response = client.post("/api/runs", json={
            "question": "Answer only from my URL.",
            "sources": [{"kind": "url", "value": "https://example.test/reg-b"}],
            "model": {"provider": "fixture", "model": "weak", "effort": "minimal"},
            "prompts": prompts,
        })
        run_id = response.json()["run_id"]
        completed = _wait(client, run_id)
        assert completed["raw"]["answer"] == "Raw URL-only answer."
        assert completed["staged"]["answer"] == "Staged URL-only answer."
        assert any("Automated discovery is disabled for this run" in prompt
                   for prompt in url_only_prompts)
        trace_events = client.get(f"/api/runs/{run_id}/trace").json()["events"]
        assert not any(event["type"] in {"search_attempt", "research_unavailable"}
                       for event in trace_events)
        snapshot = json.loads(
            (url_only_root / "runs" / run_id / "starting-snapshot.json").read_text()
        )
        assert snapshot["research"]["search_transports"] == []
