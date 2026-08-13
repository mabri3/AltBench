from __future__ import annotations

import hashlib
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
                     "search_queries": [], "memory_operations": []}
        elif "research stage" in system:
            researched = "source-discovered_url" in request or "Adjacent FCRA authority" in request
            value = {"answer": "", "notes": ["Adjacent FCRA authority reviewed." if researched
                                                else "Check adjacent FCRA authority."],
                     "search_queries": [] if researched else ["FCRA adverse action"],
                     "memory_operations": []}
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
            value = {"answer": answer, "notes": [], "search_queries": [], "memory_operations": []}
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


def _project(root: Path) -> None:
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
        'stages = ["analyze", "research", "answer"]\n[memory]\nstrategy = "lexical_tools"\nslice_chars = 500\n',
        encoding="utf-8",
    )


def _wait(client: TestClient, run_id: str, *, evaluation: bool = False) -> dict:
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        snapshot = client.get(f"/api/runs/{run_id}").json()
        if evaluation:
            if snapshot["evaluation"]["status"] != "running":
                return snapshot
        elif snapshot["raw"]["status"] != "running" and snapshot["staged"]["status"] != "running":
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

        assert client.post(f"/api/runs/{run_id}/evaluate").status_code == 200
        evaluated = _wait(client, run_id, evaluation=True)
        assert evaluated["evaluation"]["status"] == "complete"
        assert set(evaluated["evaluation"]["profiles"]) == {"raw", "staged"}
        assert evaluated["evaluation"]["aggregates"]["staged"] > evaluated["evaluation"]["aggregates"]["raw"]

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
