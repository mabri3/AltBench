from __future__ import annotations

import hashlib
import json
import shutil
import time
from dataclasses import replace
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from altbench.api import create_app
from altbench.contracts import ModelCallResult, ModelChoice, SourceInput, SourceRecord
from altbench.harness import ExperimentHarness, HarnessConfig
from altbench.memory import LexicalToolsMemoryStrategy
from altbench.memory import PluginMemoryStrategy
from altbench.memory import FullContextMemoryStrategy
from altbench.plugins import (
    CommandPlugin, PluginCatalog, PluginSearchTransport, rerank_candidates, resolve_plugins,
)
from altbench.plugin_contracts import RetrievalCandidate
from altbench.trace import JsonlTrace


REPOSITORY = Path(__file__).resolve().parents[1]


class PluginModel:
    def __init__(self, choice: ModelChoice, arm: int) -> None:
        self.choice = choice
        self.arm = arm

    def call(self, messages, schema=None):
        del schema
        system = messages[0]["content"]
        request = messages[-1]["content"]
        if "fixture plugin stage" in system:
            value = {"answer": "", "notes": ["fixture stage active"],
                     "search_queries": [], "memory_operations": []}
        elif "research stage" in system and "plugin:fixture-command" in system:
            value = {"answer": "", "notes": [], "search_queries": ["fixture query"],
                     "memory_operations": []}
        elif "planning stage" in system or "research stage" in system:
            value = {"answer": "", "notes": [], "search_queries": [],
                     "memory_operations": []}
        else:
            active = "fixture stage active" in request
            value = {"answer": f"arm {self.arm}; fixture={active}", "notes": [],
                     "search_queries": [], "memory_operations": []}
        return ModelCallResult(json.dumps(value), {"input_tokens": 1, "output_tokens": 1})


def _model_builder(choice: ModelChoice):
    index = 0

    def factory():
        nonlocal index
        model = PluginModel(choice, index)
        index += 1
        return model

    return factory


class FixtureLoader:
    def load(self, source: SourceInput) -> SourceRecord:
        text = "Fixture authority"
        return SourceRecord(
            id="fixture-source", kind=source.kind, name=source.name or "Fixture",
            origin=source.value, final_url=source.value, text=text,
            sha256=hashlib.sha256(text.encode()).hexdigest(), loaded_at="2026-08-13T00:00:00Z",
        )


def _project(root: Path) -> None:
    (root / "prompts").mkdir(parents=True)
    (root / "config").mkdir()
    for name, text in {
        "core": "Core answer.", "analyze": "Work as the planning stage.",
        "research": "Work as the research stage.", "judge": "Judge.",
    }.items():
        (root / "prompts" / f"{name}.md").write_text(text, encoding="utf-8")
    (root / "config" / "harness.toml").write_text(
        'stages = ["builtin:analyze", "builtin:research", "builtin:answer"]\n'
        '[memory]\nstrategy = "lexical_tools"\nretrievers = ["builtin:lexical"]\n'
        'assembler = "builtin:bounded"\n[research]\ntransports = []\nmode = "fallback"\n'
        '[sources]\nloaders = ["builtin:url", "builtin:text"]\n',
        encoding="utf-8",
    )


def _wait(client: TestClient, run_id: str) -> dict:
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        value = client.get(f"/api/runs/{run_id}").json()
        if not value["action_running"]:
            return value
        time.sleep(0.01)
    raise AssertionError("run did not finish")


def _run(client: TestClient, prompts: dict[str, str]) -> tuple[dict, Path]:
    response = client.post("/api/runs", json={
        "question": "Fixture question", "sources": [],
        "model": {"provider": "fixture", "model": "weak", "effort": "minimal"},
        "prompts": prompts,
    })
    assert response.status_code == 200, response.text
    run_id = response.json()["run_id"]
    return _wait(client, run_id), Path(run_id)


def test_default_harness_enables_text_pdf_source_loading() -> None:
    from altbench.harness import parse_harness_toml

    config = parse_harness_toml(
        (REPOSITORY / "config" / "harness.toml").read_text(encoding="utf-8")
    )

    assert "plugin:document-ingestion" in config.source_loaders


def test_running_app_hot_discovers_activates_traces_and_deactivates_plugins(tmp_path: Path) -> None:
    _project(tmp_path)
    app = create_app(
        root=tmp_path, trace_root=tmp_path / "runs", model_factory_builder=_model_builder,
        source_loader_factory=FixtureLoader,
        providers_factory=lambda: [{"name": "fixture", "models": ["weak"], "efforts": ["minimal"]}],
    )
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        baseline, _ = _run(client, prompts)
        assert baseline["staged"]["answer"].endswith("fixture=False")

        malformed = tmp_path / "plugins" / "half-delivered"
        malformed.mkdir(parents=True)
        (malformed / "plugin.toml").write_text('id = "half-delivered"\n', encoding="utf-8")
        unaffected, _ = _run(client, prompts)
        assert unaffected["staged"]["answer"].endswith("fixture=False")

        # Deliver after app startup, then activate only by Harness TOML.
        shutil.copytree(REPOSITORY / "plugins" / "fixture-stage", tmp_path / "plugins" / "fixture-stage")
        enabled = dict(prompts)
        enabled["harness"] = enabled["harness"].replace(
            '"builtin:research",', '"builtin:research", "plugin:fixture-stage/probe",'
        )
        # A direct on-disk edit is picked up on the next run even though the
        # already-open browser still submits its stale cached value.
        (tmp_path / "config" / "harness.toml").write_text(enabled["harness"], encoding="utf-8")
        active, active_id = _run(client, prompts)
        assert active["staged"]["answer"].endswith("fixture=True")
        run_dir = tmp_path / "runs" / str(active_id)
        frozen = json.loads((run_dir / "plugins.json").read_text())
        assert frozen[0]["id"] == "fixture-stage"
        assert frozen[0]["file_hashes"]["prompts/probe.md"]

        current = client.get("/api/bootstrap").json()["prompts"]
        (tmp_path / "config" / "harness.toml").write_text(prompts["harness"], encoding="utf-8")
        disabled, _ = _run(client, current)
        assert disabled["staged"]["answer"].endswith("fixture=False")


def test_manifest_validation_and_command_failures_are_bounded(tmp_path: Path) -> None:
    plugins = tmp_path / "plugins"
    shutil.copytree(REPOSITORY / "plugins" / "fixture-command", plugins / "fixture-command")
    manifest_path = plugins / "fixture-command" / "plugin.toml"
    manifest = PluginCatalog(plugins).discover()["fixture-command"]
    assert manifest.ready
    success = CommandPlugin(manifest, {"mode": "ok"}).call("search", {"query": "Regulation B"})
    assert success["hits"][0]["url"] == "https://example.test/fixture-authority"

    with pytest.raises(RuntimeError, match="exited with code"):
        CommandPlugin(manifest, {"mode": "crash"}).call("search", {"query": "x"})
    with pytest.raises(ValueError, match="output exceeded"):
        CommandPlugin(manifest, {"mode": "oversized"}, output_limit=1000).call(
            "search", {"query": "x"}
        )
    with pytest.raises(TimeoutError, match="timed out"):
        CommandPlugin(manifest, {"mode": "timeout"}, timeout_seconds=0.01).call(
            "search", {"query": "x"}
        )

    config = HarnessConfig(
        stages=("research", "answer"),
        research_settings={"search_transports": ["fixture"], "max_queries_per_turn": 1},
    )
    harness = ExperimentHarness(
        prompts={"research": "Work as the research stage. plugin:fixture-command", "core": "Core"},
        config=config, memory=LexicalToolsMemoryStrategy(),
        raw_model=PluginModel(ModelChoice("fixture", "weak"), 0),
        staged_model=PluginModel(ModelChoice("fixture", "weak"), 1),
        search_transports=[PluginSearchTransport(CommandPlugin(manifest, {"mode": "crash"}))],
        source_loader=FixtureLoader(), trace_root=tmp_path / "runs",
    )
    run = harness.start("Question", {})
    assert run.staged.answer
    assert any("search plugin:fixture-command failed" in item for item in run.staged.diagnostics)

    text = manifest_path.read_text()
    manifest_path.write_text(text.replace("ready = true", "ready = false"), encoding="utf-8")
    with pytest.raises(ValueError, match="not ready"):
        resolve_plugins(
            PluginCatalog(plugins), stage_refs=(), source_refs=(),
            transport_refs=("plugin:fixture-command",), retriever_refs=(), reranker_ref=None,
            configured_settings={"fixture-command": {"mode": "crash"}},
        )
    manifest_path.write_text(text.replace('protocol_version = 1', 'protocol_version = 99'), encoding="utf-8")
    with pytest.raises(ValueError, match="unsupported protocol"):
        PluginCatalog(plugins).discover()


@pytest.mark.parametrize("mode", ["crash", "invalid", "oversized", "timeout"])
def test_command_failures_trace_and_degrade_to_answer(tmp_path: Path, mode: str) -> None:
    plugins = tmp_path / "plugins"
    shutil.copytree(REPOSITORY / "plugins" / "fixture-command", plugins / "fixture-command")
    manifest = PluginCatalog(plugins).discover()["fixture-command"]
    trace = JsonlTrace(tmp_path / "runs" / mode)
    command = CommandPlugin(
        manifest, {"mode": mode}, trace=trace,
        timeout_seconds=0.02 if mode == "timeout" else 2,
        output_limit=1000 if mode == "oversized" else 1_000_000,
    )
    harness = ExperimentHarness(
        prompts={"research": "Work as the research stage. plugin:fixture-command", "core": "Core"},
        config=HarnessConfig(
            stages=("research", "answer"),
            research_settings={"search_transports": ["fixture"], "max_queries_per_turn": 1},
        ),
        memory=LexicalToolsMemoryStrategy(),
        raw_model=PluginModel(ModelChoice("fixture", "weak"), 0),
        staged_model=PluginModel(ModelChoice("fixture", "weak"), 1),
        search_transports=[PluginSearchTransport(command)], source_loader=FixtureLoader(),
        trace_root=tmp_path / "other-runs",
    )
    # Attach the actual run trace when the harness creates it so plugin process
    # lifecycle events share the candidate's append-only record.
    run = harness.start("Question", {})
    assert run.staged.answer
    assert any("failed" in item for item in run.staged.diagnostics)
    statuses = [event.get("status") for event in trace.events()
                if event.get("type") == "plugin_process_finished"]
    assert statuses and statuses[-1] in {"crashed", "malformed", "oversized", "timeout"}


def test_plugin_assembler_enforces_global_context_bound(monkeypatch) -> None:
    text = "base context that is intentionally longer than the complete bound"
    source = SourceRecord(
        id="source", kind="local_text", name="source.txt", origin="local:source.txt",
        final_url=None, text=text, sha256=hashlib.sha256(text.encode()).hexdigest(),
        loaded_at="2026-08-13T00:00:00Z",
    )
    state = __import__("altbench.contracts", fromlist=["RunState"]).RunState(
        "run", "staged", "query", {source.id: source},
        history=[{"role": "user", "content": "query"}],
    )

    class Retriever:
        manifest = type("Manifest", (), {"id": "retriever"})()
        def _event(self, event):
            del event

    monkeypatch.setattr(
        "altbench.plugins.retrieval_candidates",
        lambda *args, **kwargs: [RetrievalCandidate("source", 0, 12, text[:12], 1.0, "retriever")],
    )
    memory = PluginMemoryStrategy(
        base=LexicalToolsMemoryStrategy(), retrievers=(Retriever(),), max_context_chars=40
    )
    assert len(memory.prepare("answer", state).content) <= 40
    assert len(FullContextMemoryStrategy().prepare("answer", state).content) > 20


def test_plugin_memory_never_cuts_a_catalog_line_or_retrieval_instruction(monkeypatch) -> None:
    text = "authority text"
    source = SourceRecord(
        id="source", kind="local_text", name="source.txt", origin="local:source.txt",
        final_url=None, text=text, sha256=hashlib.sha256(text.encode()).hexdigest(),
        loaded_at="2026-08-13T00:00:00Z",
    )
    state = __import__("altbench.contracts", fromlist=["RunState"]).RunState(
        "run", "staged", "query", {source.id: source},
        history=[{"role": "user", "content": "query"}],
    )

    class Retriever:
        manifest = type("Manifest", (), {"id": "retriever"})()
        def _event(self, event):
            del event

    monkeypatch.setattr(
        "altbench.plugins.retrieval_candidates",
        lambda *args, **kwargs: [RetrievalCandidate("source", 0, len(text), text, 1.0, "retriever")],
    )
    view = PluginMemoryStrategy(
        base=LexicalToolsMemoryStrategy(), retrievers=(Retriever(),), max_context_chars=60
    ).prepare("answer", state)

    assert all(not line.startswith("-") or line.endswith(")") for line in view.content.splitlines())
    assert all(not line.startswith("[Retrieved ") or line.endswith("]") for line in view.content.splitlines())


def test_plugin_memory_budgets_separator_before_accepting_a_complete_section(monkeypatch) -> None:
    text = "x" * 120
    source = SourceRecord(
        id="s", kind="local_text", name="s.txt", origin="local:s.txt",
        final_url=None, text=text, sha256=hashlib.sha256(text.encode()).hexdigest(),
        loaded_at="2026-08-13T00:00:00Z",
    )
    state = __import__("altbench.contracts", fromlist=["RunState"]).RunState(
        "run", "staged", "query", {source.id: source},
        history=[{"role": "user", "content": "query"}],
    )

    class Base:
        name = "fixture"

        def prepare(self, stage, run_state):
            del stage, run_state
            return __import__("altbench.contracts", fromlist=["MemoryView"]).MemoryView("b" * 44)

    class Retriever:
        manifest = type("Manifest", (), {"id": "r"})()

        def _event(self, event):
            del event

    monkeypatch.setattr(
        "altbench.plugins.retrieval_candidates",
        lambda *args, **kwargs: [RetrievalCandidate("s", 0, 120, text, 1.0, "r")],
    )
    tight_view = PluginMemoryStrategy(
        base=Base(), retrievers=(Retriever(),), max_context_chars=204
    ).prepare("answer", state)
    fitting_view = PluginMemoryStrategy(
        base=Base(), retrievers=(Retriever(),), max_context_chars=206
    ).prepare("answer", state)
    label = "[Retrieved s 0:120 via r; score=1.0000]\n"

    assert tight_view.content == "b" * 44
    assert fitting_view.content == ("b" * 44) + "\n\n" + label + text
    assert len(tight_view.content) <= 204
    assert len(fitting_view.content) <= 206


def test_plugin_search_preserves_partial_errors_and_normalizes_null_snippets() -> None:
    class Command:
        manifest = type("Manifest", (), {"id": "fixture", "version": "1"})()

        def call(self, operation, payload):
            assert operation == "search"
            assert payload == {"query": "Regulation B"}
            return {
                "external_calls": 1,
                "errors": ["secondary transport failed"],
                "hits": [{"title": "Authority", "url": "https://example.test", "snippet": None}],
            }

        def set_cancel_check(self, callback):
            del callback

    transport = PluginSearchTransport(Command())
    hits = transport.search("Regulation B")

    assert transport.last_errors == ["secondary transport failed"]
    assert hits[0].snippet == ""


def test_builtin_lexical_and_semantic_candidates_compose_before_reranking(monkeypatch) -> None:
    text = "The creditor denied the credit application for delinquent obligations."
    source = SourceRecord(
        id="source", kind="local_text", name="source.txt", origin="local:source.txt",
        final_url=None, text=text, sha256=hashlib.sha256(text.encode()).hexdigest(),
        loaded_at="2026-08-13T00:00:00Z",
    )
    state = __import__("altbench.contracts", fromlist=["RunState"]).RunState(
        "run", "staged", "credit denial", {source.id: source},
        history=[{"role": "user", "content": "credit denial"}],
    )
    seen = []

    class Command:
        manifest = type("Manifest", (), {"id": "semantic"})()
        def _event(self, event): del event

    monkeypatch.setattr(
        "altbench.plugins.retrieval_candidates",
        lambda *args, **kwargs: [RetrievalCandidate("source", 0, 12, text[:12], .5, "semantic")],
    )
    def rerank(_command, _query, candidates, _records, **kwargs):
        seen.extend(candidate.retriever for candidate in candidates)
        return list(candidates)
    monkeypatch.setattr("altbench.plugins.rerank_candidates", rerank)
    memory = PluginMemoryStrategy(
        base=LexicalToolsMemoryStrategy(), retrievers=(Command(),),
        include_builtin_lexical=True, reranker=Command(), max_context_chars=500,
    )
    memory.prepare("answer", state)
    assert set(seen) == {"builtin:lexical", "semantic"}


def test_reranker_cannot_introduce_candidates_or_change_provenance() -> None:
    text = "first candidate. second candidate."
    source = SourceRecord(
        id="source", kind="local_text", name="source.txt", origin="local:source.txt",
        final_url=None, text=text, sha256=hashlib.sha256(text.encode()).hexdigest(),
        loaded_at="2026-08-13T00:00:00Z",
    )
    candidate = RetrievalCandidate("source", 0, 16, text[:16], 1.0, "builtin:lexical")

    class Reranker:
        manifest = type("Manifest", (), {"id": "reranker"})()
        def set_cancel_check(self, value): del value
        def call(self, operation, payload):
            del operation, payload
            return {"candidates": [{
                "source_id": "source", "start": 17, "end": len(text),
                "text": text[17:], "score": 2.0, "retriever": "invented",
            }]}

    with pytest.raises(ValueError, match="subset of its input"):
        rerank_candidates(Reranker(), "query", [candidate], [source])


def test_timeout_covers_large_request_delivery_and_plugin_files_are_immutable(tmp_path: Path) -> None:
    plugins = tmp_path / "plugins"
    shutil.copytree(REPOSITORY / "plugins" / "fixture-command", plugins / "fixture-command")
    manifest = PluginCatalog(plugins).discover()["fixture-command"]
    blocked = replace(manifest, entrypoint=(".venv/bin/python", "src/no_read.py"))
    started = time.monotonic()
    with pytest.raises(TimeoutError):
        CommandPlugin(blocked, {}, timeout_seconds=.05).call("search", {"query": "x" * 1_000_000})
    assert time.monotonic() - started < 2

    command = CommandPlugin(manifest, {"mode": "ok"})
    target = plugins / "fixture-command" / "README.md"
    target.write_text(target.read_text() + "\nchanged", encoding="utf-8")
    with pytest.raises(RuntimeError, match="changed after this run was frozen"):
        command.call("search", {"query": "x"})


def test_plugin_timeout_terminates_a_descendant_process(tmp_path: Path) -> None:
    plugins = tmp_path / "plugins"
    root = plugins / "fixture-command"
    shutil.copytree(REPOSITORY / "plugins" / "fixture-command", root)
    (root / "src" / "spawn.py").write_text(
        "import subprocess, time\n"
        "subprocess.Popen(['/bin/sh', '-c', 'sleep 1.2; touch child-marker'])\n"
        "time.sleep(60)\n",
        encoding="utf-8",
    )
    manifest_path = root / "plugin.toml"
    manifest_path.write_text(
        manifest_path.read_text(encoding="utf-8").replace("src/plugin.py", "src/spawn.py"),
        encoding="utf-8",
    )
    manifest = PluginCatalog(plugins).discover()["fixture-command"]

    with pytest.raises(TimeoutError):
        CommandPlugin(manifest, {}, timeout_seconds=1).call("search", {"query": "x"})
    time.sleep(.5)

    assert not (root / "child-marker").exists()


def test_plugin_hashing_does_not_require_reading_an_entire_file(monkeypatch, tmp_path: Path) -> None:
    plugins = tmp_path / "plugins"
    shutil.copytree(REPOSITORY / "plugins" / "fixture-command", plugins / "fixture-command")

    def no_whole_file_read(_path):
        raise AssertionError("Path.read_bytes must not be used for manifest hashing")

    monkeypatch.setattr(Path, "read_bytes", no_whole_file_read)

    assert PluginCatalog(plugins).discover()["fixture-command"].file_hashes


def test_plugin_references_and_bounds_fail_plainly() -> None:
    from altbench.harness import parse_harness_toml

    with pytest.raises(ValueError, match="invalid plugin reference"):
        resolve_plugins(
            PluginCatalog(REPOSITORY / "plugins"), stage_refs=("plugin:../escape",),
            source_refs=(), transport_refs=(), retriever_refs=(), reranker_ref=None,
            configured_settings={},
        )
    with pytest.raises(ValueError, match="sources.loaders"):
        parse_harness_toml('[sources]\nloaders = [1]\n')
    with pytest.raises(ValueError, match="max_context_chars"):
        parse_harness_toml('[memory]\nmax_context_chars = "oops"\n')
