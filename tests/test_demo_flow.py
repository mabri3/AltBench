from __future__ import annotations

import csv
import hashlib
import io
import json
import time
from pathlib import Path

import httpx
from fastapi.testclient import TestClient

from altbench.api import create_app
from altbench.contracts import ModelCallResult, ModelChoice, SearchHit, SourceInput, SourceRecord
from altbench.judge import BlindedJudge, _output_schema
from altbench.providers import PlayMakerModelClient, _preserve_raw_provider_text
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
            "provider": "neuralwatt",
            "model": "deepseek-ai/DeepSeek-V4-Flash",
            "effort": "default",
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
        events = completed["events"]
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
        assert not any(event["type"] in {"search_attempt", "research_unavailable"}
                       for event in completed["events"])
        snapshot = json.loads(
            (url_only_root / "runs" / run_id / "starting-snapshot.json").read_text()
        )
        assert snapshot["research"]["search_transports"] == []
