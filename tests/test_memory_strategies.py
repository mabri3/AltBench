from __future__ import annotations

import hashlib
import re
import tomllib

import httpx
import pytest

from altbench.contracts import MemoryOperation, RunState, SourceInput, SourceRecord
from altbench.harness import build_memory_strategy, parse_harness_toml
from altbench.memory import HISTORY_SOURCE_ID, MEMORY_STRATEGIES
from altbench.sources import DirectSourceLoader, SourceStore


def _source(source_id: str, name: str, text: str) -> SourceRecord:
    return SourceRecord(
        id=source_id,
        kind="url",
        name=name,
        origin=f"https://example.test/{name}",
        final_url=f"https://example.test/{name}",
        text=text,
        sha256=hashlib.sha256(text.encode()).hexdigest(),
        loaded_at="2026-08-13T00:00:00Z",
    )


def test_source_loading_and_memory_strategy_swap_preserve_the_frozen_store() -> None:
    def fetch(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/start":
            return httpx.Response(302, headers={"location": "https://example.test/final"}, request=request)
        if request.url.path == "/redirect-private":
            return httpx.Response(302, headers={"location": "http://127.0.0.1/private"}, request=request)
        if request.url.path == "/bad-encoding":
            return httpx.Response(
                200,
                headers={"content-type": "text/plain; charset=utf-8"},
                content=b"\xff",
                request=request,
            )
        return httpx.Response(
            200,
            headers={"content-type": "text/html; charset=utf-8"},
            content=b"<h1>Regulation B</h1><p>Credit reasons must be specific.</p>",
            request=request,
        )

    loader = DirectSourceLoader(
        transport=httpx.MockTransport(fetch),
        resolver=lambda host, port: ["93.184.216.34"],
    )
    fetched = loader.load(SourceInput(kind="url", value="https://example.test/start"))
    local = loader.load(SourceInput(kind="local_text", value="Bank data was considered.", name="notes.md"))
    assert fetched.final_url == "https://example.test/final"
    assert fetched.origin == "https://example.test/start"
    assert "Credit reasons" in fetched.text
    assert local.final_url is None
    assert local.sha256 == hashlib.sha256(local.text.encode()).hexdigest()
    with pytest.raises(ValueError, match="non-public"):
        loader.load(SourceInput(kind="url", value="https://example.test/redirect-private"))
    with pytest.raises(ValueError, match="valid text"):
        loader.load(SourceInput(kind="url", value="https://example.test/bad-encoding"))
    with pytest.raises(ValueError, match="non-public"):
        DirectSourceLoader(resolver=lambda host, port: ["169.254.1.1"]).load(
            SourceInput(kind="url", value="https://example.test/private")
        )

    store = SourceStore((fetched, local))
    run_state = RunState(
        run_id="run-1",
        arm="staged",
        question="What notice is required?",
        sources=store.as_dict(),
        history=[{"role": "user", "content": "Please explain the credit decline."}],
    )
    before = {source_id: (record.text, record.sha256) for source_id, record in run_state.sources.items()}

    full_config = tomllib.loads("[memory]\nstrategy = 'full_context'\n")
    full = MEMORY_STRATEGIES[full_config["memory"]["strategy"]]()
    full_view = full.prepare("answer", run_state)
    assert fetched.text in full_view.content
    assert local.text in full_view.content
    assert "credit decline" in full_view.content
    assert full_view.available_operations == ()

    # Switching the starter TOML must ignore lexical-only knobs rather than
    # passing them to full_context's constructor.
    switched = build_memory_strategy(parse_harness_toml(
        "stages = ['analyze', 'research', 'answer']\n"
        "[memory]\nstrategy = 'full_context'\nslice_chars = 60\n"
    ))
    assert switched.name == "full_context"

    lexical_config = tomllib.loads("[memory]\nstrategy = 'lexical_tools'\nslice_chars = 60\n")
    lexical = MEMORY_STRATEGIES[lexical_config["memory"]["strategy"]](
        slice_chars=lexical_config["memory"]["slice_chars"]
    )
    lexical_view = lexical.prepare("research", run_state)
    assert fetched.id in lexical_view.content
    assert fetched.text not in lexical_view.content
    assert lexical_view.available_operations == ("list", "search", "read")

    search = lexical.execute(MemoryOperation(action="search", query="CrEdIt"), run_state)
    assert fetched.id in search.source_ids
    assert "Credit" in search.content
    assert len(search.content) <= lexical.slice_chars
    label, slice_text = search.content.split("\n", 1)
    offsets = re.search(r" (\d+):(\d+)\]$", label)
    assert offsets is not None
    assert slice_text == fetched.text[int(offsets.group(1)) : int(offsets.group(2))]

    read = lexical.execute(MemoryOperation(action="read", source_id=fetched.id, start=11, length=999), run_state)
    assert read.content == fetched.text[11 : 11 + lexical.slice_chars]
    assert read.source_ids == (fetched.id,)

    history = lexical.execute(MemoryOperation(action="read", source_id=HISTORY_SOURCE_ID, length=60), run_state)
    assert "credit decline" in history.content
    assert before == {source_id: (record.text, record.sha256) for source_id, record in run_state.sources.items()}
