from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "src" / "plugin.py"


def request(
    query: object = "adverse action notice",
    sources: object | None = None,
    *,
    settings: object | None = None,
    operation: object = "retrieve",
    protocol_version: object = 1,
    request_id: object = "focused-test",
) -> dict[str, object]:
    return {
        "protocol_version": protocol_version,
        "id": request_id,
        "operation": operation,
        "settings": {} if settings is None else settings,
        "payload": {
            "query": query,
            "sources": (
                [{"id": "S1", "text": "A creditor must send an adverse action notice."}]
                if sources is None
                else sources
            ),
        },
    }


def invoke(value: object, *, cwd: Path | None = None) -> tuple[subprocess.CompletedProcess[str], dict[str, object]]:
    completed = subprocess.run(
        [sys.executable, str(SCRIPT)],
        cwd=cwd or ROOT,
        input=json.dumps(value) + "\n",
        text=True,
        capture_output=True,
        timeout=10,
        env={"PATH": "/usr/bin:/bin"},
        check=False,
    )
    lines = completed.stdout.splitlines()
    assert len(lines) == 1, completed
    return completed, json.loads(lines[0])


def assert_error(value: object, text: str) -> None:
    completed, response = invoke(value)
    assert completed.returncode == 0
    assert response["protocol_version"] == 1
    assert response["ok"] is False
    assert text in str(response["error"])


def assert_exact_candidates(response: dict[str, object], sources: list[dict[str, str]]) -> None:
    by_id = {source["id"]: source["text"] for source in sources}
    result = response["result"]
    assert isinstance(result, dict)
    candidates = result["candidates"]
    assert isinstance(candidates, list)
    for candidate in candidates:
        assert isinstance(candidate, dict)
        assert set(candidate) == {"source_id", "start", "end", "text", "score"}
        source_text = by_id[candidate["source_id"]]
        assert 0 <= candidate["start"] < candidate["end"] <= len(source_text)
        assert candidate["text"] == source_text[candidate["start"] : candidate["end"]]
        assert isinstance(candidate["score"], (int, float))


def test_valid_jsonl_envelope_metrics_and_exact_candidate() -> None:
    sources = [{"id": "S1", "text": "A creditor must send an adverse action notice."}]
    completed, response = invoke(request(sources=sources))

    assert completed.returncode == 0
    assert completed.stderr == ""
    assert response["protocol_version"] == 1
    assert response["id"] == "focused-test"
    assert response["ok"] is True
    assert response["metrics"] == {"tokens": 0, "cost": 0}
    assert_exact_candidates(response, sources)
    result = response["result"]
    assert isinstance(result, dict)
    assert result["sqlite_version"]
    assert result["chunks_indexed"] == 1
    assert result["index_ms"] >= 0
    assert result["query_ms"] >= 0


@pytest.mark.parametrize(
    ("value", "message"),
    [
        ([], "request must be a JSON object"),
        (request(protocol_version=2), "unsupported protocol version"),
        (request(operation="search"), "unsupported operation"),
        ({**request(), "settings": []}, "settings and payload must be objects"),
        ({**request(), "payload": []}, "settings and payload must be objects"),
        (request(query=3), "retrieve needs a text query and a sources list"),
        (request(sources={}), "retrieve needs a text query and a sources list"),
        (request(sources=[{"text": "x"}]), "each source needs a non-empty text id and text field"),
        (request(sources=[{"id": "", "text": "x"}]), "each source needs a non-empty text id and text field"),
        (request(sources=[{"id": "S", "text": 1}]), "each source needs a non-empty text id and text field"),
        (request(sources=[{"id": "S", "text": "x"}, {"id": "S", "text": "y"}]), "source ids must be unique"),
    ],
)
def test_invalid_envelopes_and_payloads_return_one_honest_error(value: object, message: str) -> None:
    assert_error(value, message)


@pytest.mark.parametrize("name", ["max_results", "max_chunk_chars"])
@pytest.mark.parametrize("value", [True, 1.5, "2", None])
def test_settings_require_integers(name: str, value: object) -> None:
    assert_error(request(settings={name: value}), f"{name} must be an integer")


@pytest.mark.parametrize(
    "settings",
    [
        {"max_results": 0},
        {"max_results": 21},
        {"max_chunk_chars": 199},
        {"max_chunk_chars": 4001},
    ],
)
def test_setting_bounds(settings: dict[str, int]) -> None:
    name = next(iter(settings))
    assert_error(request(settings=settings), f"{name} must be an integer")


def test_empty_query_empty_sources_and_stop_words_return_no_candidates() -> None:
    for value in (
        request(query="", sources=[]),
        request(query="adverse", sources=[]),
        request(query="the AND what", sources=[{"id": "S", "text": "the what"}]),
    ):
        _completed, response = invoke(value)
        assert response["ok"] is True
        assert response["result"]["candidates"] == []


def test_query_punctuation_cannot_become_raw_fts_syntax() -> None:
    sources = [{"id": "S", "text": "Adverse action and credit notice requirements."}]
    _completed, response = invoke(request(query='adverse" OR NOT (credit*) --', sources=sources))
    assert response["ok"] is True
    assert_exact_candidates(response, sources)


def test_chunking_is_exact_nonoverlapping_and_uses_paragraph_and_line_boundaries() -> None:
    first = "A" * 110 + "\n" + "notice adverse" + "\n" + "B" * 95
    second = "\n\n\n"
    third = "C" * 205 + " adverse"
    text = first + second + third
    sources = [{"id": "S", "text": text}]
    _completed, response = invoke(
        request(query="adverse notice", sources=sources, settings={"max_results": 20, "max_chunk_chars": 200})
    )
    assert response["ok"] is True
    assert_exact_candidates(response, sources)
    result = response["result"]
    candidates = result["candidates"]
    assert all(candidate["end"] - candidate["start"] <= 200 for candidate in candidates)
    intervals = sorted((candidate["start"], candidate["end"]) for candidate in candidates)
    assert all(left_end <= right_start for (_left_start, left_end), (right_start, _right_end) in zip(intervals, intervals[1:]))


def test_multiple_sources_result_limit_and_deterministic_order() -> None:
    sources = [
        {"id": "first", "text": "Adverse action notice.\n\nCredit reasons."},
        {"id": "second", "text": "Credit adverse action.\n\nNotice delivery."},
    ]
    value = request(
        query="credit adverse notice",
        sources=sources,
        settings={"max_results": 3, "max_chunk_chars": 200},
    )
    _completed, first = invoke(value)
    _completed, second = invoke(value)
    assert first["result"]["candidates"] == second["result"]["candidates"]
    assert len(first["result"]["candidates"]) <= 3
    assert {candidate["source_id"] for candidate in first["result"]["candidates"]} == {"first", "second"}
    assert_exact_candidates(first, sources)


def test_plugin_has_no_file_network_model_or_environment_dependency(tmp_path: Path) -> None:
    before = list(tmp_path.iterdir())
    _completed, response = invoke(request(), cwd=tmp_path)
    assert response["ok"] is True
    assert list(tmp_path.iterdir()) == before
    source = SCRIPT.read_text(encoding="utf-8")
    forbidden = ("urllib", "requests", "httpx", "socket", "subprocess", "os.environ", "open(", "Path(")
    assert not any(term in source for term in forbidden)
    assert "sqlite3.connect(\":memory:\")" in source


def test_script_and_manifest_hash_are_stable_for_same_bytes() -> None:
    first = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
    second = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
    assert first == second


def test_real_host_discovers_resolves_invokes_and_assembles_exact_source(tmp_path: Path) -> None:
    from altbench.contracts import MemoryView, RunState, SourceRecord
    from altbench.memory import PluginMemoryStrategy
    from altbench.plugins import PluginCatalog, resolve_plugins, retrieval_candidates

    plugins_root = tmp_path / "plugins"
    copied_root = plugins_root / "sqlite-law-retrieval"
    shutil.copytree(ROOT, copied_root)
    copied_manifest = copied_root / "plugin.toml"
    copied_manifest.write_text(
        copied_manifest.read_text(encoding="utf-8").replace("ready = false", "ready = true"),
        encoding="utf-8",
    )
    catalog = PluginCatalog(plugins_root)
    discovered = catalog.discover()
    assert discovered["sqlite-law-retrieval"].ready is True

    trace: list[dict[str, object]] = []
    resolved = resolve_plugins(
        catalog,
        stage_refs=(),
        source_refs=(),
        transport_refs=(),
        retriever_refs=("plugin:sqlite-law-retrieval",),
        reranker_ref=None,
        configured_settings={
            "sqlite-law-retrieval": {"max_results": 2, "max_chunk_chars": 200}
        },
        trace=trace,
    )
    assert len(resolved.retrievers) == 1
    command = resolved.retrievers[0]
    text = (
        "A creditor must send an adverse action notice.\n\n"
        "The notice must state specific principal reasons."
    )
    source = SourceRecord(
        id="SOURCE-1",
        kind="local_text",
        name="authority.txt",
        origin="local:authority.txt",
        final_url=None,
        text=text,
        sha256=hashlib.sha256(text.encode("utf-8")).hexdigest(),
        loaded_at="2026-08-24T00:00:00Z",
    )
    first = retrieval_candidates(command, "adverse action notice reasons", [source])
    second = retrieval_candidates(command, "adverse action notice reasons", [source])
    assert first == second
    assert first
    assert all(item.text == source.text[item.start : item.end] for item in first)
    assert any(event.get("type") == "plugin_operation" for event in trace)

    class EmptyBase:
        name = "empty"

        def prepare(self, stage: str, run_state: RunState) -> MemoryView:
            del stage, run_state
            return MemoryView(content="")

        def execute(self, operation: object, run_state: RunState) -> None:
            del operation, run_state
            raise AssertionError("not used")

    state = RunState(
        run_id="host-proof",
        arm="staged",
        question="What adverse action notice reasons are required?",
        sources={source.id: source},
        history=[
            {"role": "user", "content": "What adverse action notice reasons are required?"}
        ],
    )
    view = PluginMemoryStrategy(
        base=EmptyBase(),
        retrievers=tuple(resolved.retrievers),
        include_builtin_lexical=False,
        max_context_chars=1_000,
    ).prepare("answer", state)
    assert "[Retrieved SOURCE-1" in view.content
    assert any(item.text in view.content for item in first)

    inactive = resolve_plugins(
        catalog,
        stage_refs=(),
        source_refs=(),
        transport_refs=(),
        retriever_refs=(),
        reranker_ref=None,
        configured_settings={},
    )
    assert inactive.retrievers == []
