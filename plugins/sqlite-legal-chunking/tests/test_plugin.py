from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "src" / "plugin.py"
FROZEN_SCRIPT = ROOT.parent / "sqlite-law-retrieval" / "src" / "plugin.py"


def request(
    *,
    mode: str = "current_1800",
    query: str = "adverse action notice",
    sources: list[dict[str, str]] | None = None,
    max_results: int = 20,
    max_chunk_chars: int = 200,
) -> dict[str, object]:
    return {
        "protocol_version": 1,
        "id": "test",
        "operation": "retrieve",
        "settings": {
            "max_results": max_results,
            "max_chunk_chars": max_chunk_chars,
            "chunk_mode": mode,
        },
        "payload": {
            "query": query,
            "sources": sources
            or [{"id": "S", "text": "A creditor must send an adverse action notice."}],
        },
    }


def invoke(script: Path, value: dict[str, object]) -> dict[str, object]:
    completed = subprocess.run(
        [sys.executable, str(script)],
        cwd=ROOT,
        input=json.dumps(value) + "\n",
        text=True,
        capture_output=True,
        timeout=10,
        env={"PATH": "/usr/bin:/bin"},
        check=False,
    )
    assert completed.returncode == 0
    assert completed.stderr == ""
    lines = completed.stdout.splitlines()
    assert len(lines) == 1
    return json.loads(lines[0])


def candidates(response: dict[str, object]) -> list[dict[str, object]]:
    assert response["ok"] is True, response
    result = response["result"]
    assert isinstance(result, dict)
    value = result["candidates"]
    assert isinstance(value, list)
    return value


def test_current_mode_matches_frozen_plugin_candidates() -> None:
    sources = [
        {
            "id": "S",
            "text": "(a) Adverse action notice.\n(1) Give reasons.\n\n(b) Timing notice.",
        }
    ]
    new_value = request(sources=sources, max_chunk_chars=200)
    old_value = json.loads(json.dumps(new_value))
    old_value["settings"].pop("chunk_mode")
    assert candidates(invoke(SCRIPT, new_value)) == candidates(invoke(FROZEN_SCRIPT, old_value))


def test_paragraph_and_subparagraph_modes_have_expected_exact_slices() -> None:
    text = (
        "Heading\n"
        "(a) First paragraph.\n"
        "(1) First subparagraph.\n"
        "(i) Nested subparagraph.\n"
        "(b) Second paragraph.\n"
    )
    sources = [{"id": "S", "text": text}]
    paragraph = invoke(SCRIPT, request(mode="legal_paragraph", query="paragraph", sources=sources))
    subparagraph = invoke(SCRIPT, request(mode="legal_subparagraph", query="subparagraph", sources=sources))
    paragraph_rows = candidates(paragraph)
    subparagraph_rows = candidates(subparagraph)
    assert len(paragraph_rows) == 2
    assert len(subparagraph_rows) == 2
    assert paragraph["result"]["chunks_indexed"] == 4
    assert subparagraph["result"]["chunks_indexed"] == 5
    for row in paragraph_rows + subparagraph_rows:
        assert row["text"] == text[row["start"] : row["end"]]


@pytest.mark.parametrize("mode", ["current_1800", "legal_paragraph", "legal_subparagraph"])
def test_each_mode_is_deterministic_and_returns_exact_provenance(mode: str) -> None:
    text = "§ 1 Rule\n(a) Adverse action.\n(1) Notice content.\n\n1. Commentary notice."
    value = request(mode=mode, query="adverse notice commentary", sources=[{"id": "S", "text": text}])
    first = invoke(SCRIPT, value)
    second = invoke(SCRIPT, value)
    assert candidates(first) == candidates(second)
    for row in candidates(first):
        assert row["text"] == text[row["start"] : row["end"]]


def test_invalid_mode_and_unknown_setting_fail_honestly() -> None:
    invalid = request(mode="qrel_aware")
    response = invoke(SCRIPT, invalid)
    assert response["ok"] is False
    assert "chunk_mode" in response["error"]
    unknown = request()
    unknown["settings"]["extra"] = 1
    response = invoke(SCRIPT, unknown)
    assert response["ok"] is False
    assert "unknown setting" in response["error"]


def test_plugin_has_no_external_dependency() -> None:
    source = SCRIPT.read_text(encoding="utf-8")
    forbidden = ("urllib", "requests", "httpx", "socket", "subprocess", "os.environ", "open(", "Path(")
    assert not any(term in source for term in forbidden)
    assert "sqlite3.connect(\":memory:\")" in source


def test_real_host_discovers_and_invokes_ready_copy(tmp_path: Path) -> None:
    from altbench.contracts import SourceRecord
    from altbench.plugins import PluginCatalog, resolve_plugins, retrieval_candidates

    plugins_root = tmp_path / "plugins"
    copied_root = plugins_root / "sqlite-legal-chunking"
    shutil.copytree(ROOT, copied_root)
    manifest = copied_root / "plugin.toml"
    manifest.write_text(
        manifest.read_text(encoding="utf-8").replace("ready = false", "ready = true"),
        encoding="utf-8",
    )
    catalog = PluginCatalog(plugins_root)
    resolved = resolve_plugins(
        catalog,
        stage_refs=(),
        source_refs=(),
        transport_refs=(),
        retriever_refs=("plugin:sqlite-legal-chunking",),
        reranker_ref=None,
        configured_settings={
            "sqlite-legal-chunking": {
                "max_results": 2,
                "max_chunk_chars": 200,
                "chunk_mode": "legal_paragraph",
            }
        },
        trace=[],
    )
    text = "(a) Adverse action notice.\n(1) Give principal reasons."
    source = SourceRecord(
        id="S",
        kind="local_text",
        name="law.txt",
        origin="local:law.txt",
        final_url=None,
        text=text,
        sha256="fixture",
        loaded_at="2026-08-24T00:00:00Z",
    )
    found = retrieval_candidates(resolved.retrievers[0], "adverse notice reasons", [source])
    assert found
    assert all(item.text == text[item.start : item.end] for item in found)
