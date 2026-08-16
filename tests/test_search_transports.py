from __future__ import annotations

import json
from pathlib import Path

import httpx
import pytest

from altbench.harness import parse_harness_toml
from altbench.search import (
    OfficialFederalSearchTransport,
    build_search_transports,
)
from altbench.search_replay import extract_queries


FIXTURES = Path(__file__).parent / "fixtures"


def test_official_federal_normalizes_saved_contract_fixtures_and_search_can_be_disabled() -> None:
    cfpb_html = (FIXTURES / "cfpb-search.html").read_text(encoding="utf-8")
    federal = json.loads((FIXTURES / "federal-register-search.json").read_text(encoding="utf-8"))

    def responses(request: httpx.Request) -> httpx.Response:
        if request.url.host == "www.consumerfinance.gov":
            return httpx.Response(200, text=cfpb_html, request=request)
        if request.url.host == "www.federalregister.gov":
            return httpx.Response(200, json=federal, request=request)
        raise AssertionError(f"unexpected fixture request: {request.url}")

    transport = httpx.MockTransport(responses)
    official_hits = OfficialFederalSearchTransport(
        max_results=5, transport=transport
    ).search("Regulation B adverse action")
    assert [(hit.source, hit.url) for hit in official_hits] == [
        ("cfpb", "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/"),
        ("federal_register", "https://www.federalregister.gov/documents/full_text/text/2026/01/01/2026-00001.txt"),
    ]

    replay_events = FIXTURES / "replay-events.jsonl"
    assert extract_queries(replay_events, 2) == ["first exact query", "second exact query"]
    assert [transport.backend for transport in build_search_transports(
        ["official_federal"], max_results=3
    )] == ["official_federal"]
    assert build_search_transports([], max_results=3) == []

    default = parse_harness_toml(
        "stages = ['analyze', 'research', 'answer']\n"
        "[memory]\nstrategy = 'lexical_tools'\n"
    )
    assert default.search_transports == ("official_federal",)
    url_only = parse_harness_toml(
        "stages = ['analyze', 'research', 'answer']\n"
        "[memory]\nstrategy = 'lexical_tools'\n"
        "[research]\nsearch_transports = []\n"
    )
    assert url_only.search_transports == ()
    with pytest.raises(ValueError, match="unknown search transport"):
        build_search_transports(["implicit_fallback"], max_results=3)
    with pytest.raises(ValueError, match="unknown configured search transport"):
        parse_harness_toml(
            "[memory]\nstrategy = 'lexical_tools'\n"
            "[research]\nsearch_transports = ['ddgs_duckduckgo']\n"
        )


def test_replay_uses_only_external_search_events(tmp_path: Path) -> None:
    events = tmp_path / "events.jsonl"
    events.write_text(
        '\n'.join((
            '{"type":"memory_operation","query":"memory-only query"}',
            '{"type":"search_attempt","query":"external search query"}',
        )),
        encoding="utf-8",
    )

    assert extract_queries(events, 2) == ["external search query"]


def test_cfpb_search_parser_keeps_a_result_after_nested_result_markup() -> None:
    cfpb_html = (
        '<div class="search-result"><div class="search-result">'
        '<a href="/inner">Inner result</a></div>'
        '<a href="/outer">Outer result</a></div>'
    )

    def responses(request: httpx.Request) -> httpx.Response:
        if request.url.host == "www.consumerfinance.gov":
            return httpx.Response(200, text=cfpb_html, request=request)
        return httpx.Response(200, json={"results": []}, request=request)

    hits = OfficialFederalSearchTransport(
        max_results=5, transport=httpx.MockTransport(responses)
    ).search("nested")

    assert [hit.url for hit in hits] == [
        "https://www.consumerfinance.gov/inner",
        "https://www.consumerfinance.gov/outer",
    ]
