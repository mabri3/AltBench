from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN_ROOT / "src"))

from browser_search import _parse_result_html, handle_request, normalize_hits  # noqa: E402


def request(**settings: int) -> dict[str, object]:
    return {
        "protocol_version": 1,
        "id": "request-1",
        "operation": "search",
        "settings": settings,
        "payload": {"query": "Regulation B adverse action"},
    }


def test_normalize_hits_preserves_fields_decodes_targets_and_enforces_bound() -> None:
    rows = [
        {
            "title": "  CFPB   Regulation B  ",
            "url": "//duckduckgo.com/l/?uddg=https%3A%2F%2Fwww.consumerfinance.gov%2Frules-policy%2Fregulations%2F1002%2F9%2F",
            "snippet": "  Adverse action  notice requirements. ",
        },
        {
            "title": "Duplicate",
            "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/",
            "snippet": "duplicate",
        },
        {
            "title": "Encoded query",
            "url": "//duckduckgo.com/l/?uddg=https%3A%2F%2Fexample.test%2Fsearch%3Fq%3Dadverse%2520action",
            "snippet": "encoded",
        },
        {"title": "Federal Register", "url": "https://www.federalregister.gov/documents/example", "snippet": "Rule"},
    ]

    assert normalize_hits(rows, 3)[1]["url"] == "https://example.test/search?q=adverse%20action"

    assert normalize_hits(rows, 1) == [
        {
            "title": "CFPB Regulation B",
            "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/",
            "snippet": "Adverse action notice requirements.",
        }
    ]


def test_normalize_hits_rejects_search_provider_navigation_links() -> None:
    assert normalize_hits([
        {"title": "Yahoo home", "url": "https://search.yahoo.com/", "snippet": "nav"},
        {"title": "CFPB", "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/", "snippet": "notice"},
    ], 5) == [{
        "title": "CFPB",
        "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/",
        "snippet": "notice",
    }]


def test_normalize_hits_rejects_malformed_urls() -> None:
    assert normalize_hits([{"title": "bad", "url": "http://[::1", "snippet": "x"}], 5) == []


def test_yahoo_result_html_is_parsed_without_navigation_links() -> None:
    html = """
    <html><body>
      <nav><a href="https://search.yahoo.com/">Yahoo home</a></nav>
      <div class="algo">
        <div class="compTitle"><a href="https://r.search.yahoo.com/x/RU=https%3A%2F%2Fwww.consumerfinance.gov%2Frules-policy%2Fregulations%2F1002%2F9%2F/RK=2"><h3>CFPB Regulation B</h3></a></div>
        <div class="compText">Adverse action notices and specific reasons.</div>
      </div>
      <div class="algo">
        <div class="compTitle"><a href="https://www.federalreserve.gov/example"><h3>Federal Reserve authority</h3></a></div>
        <div class="compText">Related authority.</div>
      </div>
    </body></html>
    """

    assert _parse_result_html(html, 2) == [
        {
            "title": "CFPB Regulation B",
            "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/",
            "snippet": "Adverse action notices and specific reasons.",
        },
        {
            "title": "Federal Reserve authority",
            "url": "https://www.federalreserve.gov/example",
            "snippet": "Related authority.",
        },
    ]


def test_contract_returns_bounded_hits_and_metrics() -> None:
    observed: list[tuple[str, int, int]] = []

    def fake_search(query: str, maximum: int, timeout: int) -> list[dict[str, str]]:
        observed.append((query, maximum, timeout))
        return [{"title": "Authority", "url": "https://example.test/rule", "snippet": "Support"}]

    response = handle_request(request(max_results=3, timeout_seconds=7), fake_search)

    assert response == {
        "protocol_version": 1,
        "id": "request-1",
        "ok": True,
        "result": {
            "hits": [{"title": "Authority", "url": "https://example.test/rule", "snippet": "Support"}],
            "external_calls": 1,
            "errors": [],
        },
        "metrics": {"tokens": 0, "cost": 0},
    }
    assert observed == [("Regulation B adverse action", 3, 7)]


def test_browser_failure_is_an_honest_no_result() -> None:
    def failed_search(query: str, maximum: int, timeout: int) -> list[dict[str, str]]:
        raise RuntimeError("blocked")

    response = handle_request(request(), failed_search)

    assert response["ok"] is True
    assert response["result"] == {
        "hits": [],
        "external_calls": 1,
        "errors": ["RuntimeError: blocked"],
    }


def test_invalid_bound_is_a_protocol_error() -> None:
    response = handle_request(request(max_results=11))

    assert response["ok"] is False
    assert response["error"] == "max_results must be an integer from 1 to 10"


def test_entrypoint_emits_exactly_one_json_line() -> None:
    invalid = request(max_results=0)
    completed = subprocess.run(
        [sys.executable, str(PLUGIN_ROOT / "src" / "plugin.py")],
        input=json.dumps(invalid) + "\n",
        text=True,
        capture_output=True,
        check=True,
        cwd=PLUGIN_ROOT,
    )

    assert completed.stderr == ""
    assert len(completed.stdout.splitlines()) == 1
    assert json.loads(completed.stdout)["error"] == "max_results must be an integer from 1 to 10"
