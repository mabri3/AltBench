from __future__ import annotations

import os
from pathlib import Path
import re
from typing import Any, Callable, Mapping, Sequence
from urllib.parse import parse_qs, quote_plus, unquote, urlsplit
from urllib.request import Request, urlopen


PROTOCOL_VERSION = 1
MAX_QUERY_CHARS = 500
MAX_RESULTS = 10
MAX_TIMEOUT_SECONDS = 20
MAX_TITLE_CHARS = 300
MAX_URL_CHARS = 2048
MAX_SNIPPET_CHARS = 1000
MAX_ERROR_CHARS = 500
MAX_HTML_BYTES = 2_000_000
DEFAULT_RESULTS = 5
DEFAULT_TIMEOUT_SECONDS = 15
SEARCH_URL = "https://search.yahoo.com/search?p="
PLUGIN_ROOT = Path(__file__).resolve().parents[1]
BROWSER_PATH = PLUGIN_ROOT / ".venv" / "browsers"


def _integer_setting(
    settings: Mapping[str, Any], name: str, default: int, minimum: int, maximum: int
) -> int:
    value = settings.get(name, default)
    if isinstance(value, bool) or not isinstance(value, int) or not minimum <= value <= maximum:
        raise ValueError(f"{name} must be an integer from {minimum} to {maximum}")
    return value


def _text(value: Any, limit: int) -> str:
    if not isinstance(value, str):
        return ""
    return " ".join(value.split())[:limit]


def _target_url(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    candidate = value.strip()
    if candidate.startswith("//"):
        candidate = "https:" + candidate
    try:
        parsed = urlsplit(candidate)
    except ValueError:
        return ""
    if (
        (parsed.netloc == "duckduckgo.com" or parsed.netloc.endswith(".duckduckgo.com"))
        and parsed.path.startswith("/l/")
    ):
        redirected = parse_qs(parsed.query).get("uddg", [""])[0]
        candidate = redirected
        try:
            parsed = urlsplit(candidate)
        except ValueError:
            return ""
    host = parsed.hostname.casefold() if parsed.hostname else ""
    if host == "r.search.yahoo.com" or host.endswith(".r.search.yahoo.com"):
        match = re.search(r"/RU=([^/]+)", parsed.path)
        if not match:
            return ""
        candidate = unquote(match.group(1))
        try:
            parsed = urlsplit(candidate)
        except ValueError:
            return ""
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return ""
    host = parsed.hostname.casefold() if parsed.hostname else ""
    if host == "yahoo.com" or host.endswith(".yahoo.com"):
        return ""
    return candidate if len(candidate) <= MAX_URL_CHARS else ""


def normalize_hits(rows: Sequence[Mapping[str, Any]], max_results: int) -> list[dict[str, str]]:
    hits: list[dict[str, str]] = []
    seen: set[str] = set()
    for row in rows:
        title = _text(row.get("title"), MAX_TITLE_CHARS)
        url = _target_url(row.get("url"))
        snippet = _text(row.get("snippet"), MAX_SNIPPET_CHARS)
        if not title or not url or url in seen:
            continue
        seen.add(url)
        hits.append({"title": title, "url": url, "snippet": snippet})
        if len(hits) >= max_results:
            break
    return hits


def _parse_with_browser(browser: Any, html: str, max_results: int) -> list[dict[str, str]]:
    page = browser.new_page(java_script_enabled=False)
    try:
        page.set_content(html, wait_until="domcontentloaded")
        rows = page.locator(".algo").evaluate_all(
            """
            (nodes, limit) => nodes.slice(0, limit * 3).map((node) => {
              const link = node.querySelector('.compTitle > a, h3 a');
              const heading = node.querySelector('h3');
              const snippet = node.querySelector('.compText');
              return {
                title: heading ? heading.textContent : (link ? link.textContent : ''),
                url: link ? link.getAttribute('href') : '',
                snippet: snippet ? snippet.textContent : '',
              };
            })
            """,
            max_results,
        )
        return normalize_hits(rows if isinstance(rows, list) else [], max_results)
    finally:
        page.close()


def _parse_result_html(html: str, max_results: int) -> list[dict[str, str]]:
    os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(BROWSER_PATH))
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            return _parse_with_browser(browser, html, max_results)
        finally:
            browser.close()


def _provider_query(query: str) -> str:
    return re.sub(r"(?i)\bsite:([^\s]+)", r"\1", query)


def _fetch_html(query: str, timeout_seconds: int) -> str:
    request = Request(
        SEARCH_URL + quote_plus(_provider_query(query)),
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    with urlopen(request, timeout=timeout_seconds) as response:
        if response.status != 200:
            raise RuntimeError(f"Yahoo Search returned HTTP {response.status}")
        raw = response.read(MAX_HTML_BYTES + 1)
    if len(raw) > MAX_HTML_BYTES:
        raise RuntimeError("Yahoo Search response exceeded the size limit")
    return raw.decode("utf-8", errors="replace")


def browser_search(query: str, max_results: int, timeout_seconds: int) -> list[dict[str, str]]:
    os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(BROWSER_PATH))
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            html = _fetch_html(query, timeout_seconds)
            return _parse_with_browser(browser, html, max_results)
        finally:
            browser.close()


def handle_request(
    request: Any,
    search: Callable[[str, int, int], list[dict[str, str]]] = browser_search,
) -> dict[str, Any]:
    request_id = request.get("id") if isinstance(request, dict) else None
    response: dict[str, Any] = {"protocol_version": PROTOCOL_VERSION, "id": request_id}
    try:
        if not isinstance(request, dict) or request.get("protocol_version") != PROTOCOL_VERSION:
            raise ValueError("unsupported protocol_version")
        if not isinstance(request_id, str) or not request_id:
            raise ValueError("request id must be non-empty text")
        if request.get("operation") != "search":
            raise ValueError("unsupported operation")
        settings = request.get("settings", {})
        payload = request.get("payload", {})
        if not isinstance(settings, dict) or not isinstance(payload, dict):
            raise ValueError("settings and payload must be objects")
        query = payload.get("query")
        if not isinstance(query, str) or not query.strip():
            raise ValueError("query must be non-empty text")
        query = query.strip()
        if len(query) > MAX_QUERY_CHARS:
            raise ValueError(f"query exceeds {MAX_QUERY_CHARS} characters")
        max_results = _integer_setting(settings, "max_results", DEFAULT_RESULTS, 1, MAX_RESULTS)
        timeout_seconds = _integer_setting(
            settings, "timeout_seconds", DEFAULT_TIMEOUT_SECONDS, 1, MAX_TIMEOUT_SECONDS
        )
        try:
            hits = normalize_hits(search(query, max_results, timeout_seconds), max_results)
            errors: list[str] = [] if hits else ["browser search returned no usable results"]
        except Exception as exc:
            hits = []
            message = _text(f"{type(exc).__name__}: {exc}", MAX_ERROR_CHARS)
            errors = [message or "browser search failed"]
        response.update(
            {
                "ok": True,
                "result": {"hits": hits, "external_calls": 1, "errors": errors},
                "metrics": {"tokens": 0, "cost": 0},
            }
        )
    except ValueError as exc:
        response.update({"ok": False, "error": str(exc), "metrics": {"tokens": 0, "cost": 0}})
    return response
