"""Explicit, provider-neutral search transports for AltBench experiments."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from html.parser import HTMLParser
from hashlib import sha256
from urllib.parse import quote, urljoin, urlsplit

import httpx

from .contracts import SearchHit, SearchTransport


def search_result_id(transport_id: str, url: str) -> str:
    """Return the stable opaque ID used to select one bounded search hit."""
    digest = sha256(f"{transport_id}\0{url}".encode()).hexdigest()[:16]
    return f"search-hit-{digest}"


class _CfpbLinkParser(HTMLParser):
    """Extract public CFPB result links from the ordinary search page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._href: str | None = None
        self._text: list[str] = []
        self._div_depth = 0
        self._result_depths: list[int] = []
        self.links: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        lowered = tag.casefold()
        values = dict(attrs)
        if lowered == "div":
            self._div_depth += 1
            classes = (values.get("class") or "").split()
            if "search-result" in classes:
                self._result_depths.append(self._div_depth)
            return
        if lowered != "a" or not self._result_depths:
            return
        href = values.get("href")
        if isinstance(href, str):
            self._href = href
            self._text = []

    def handle_data(self, data: str) -> None:
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag: str) -> None:
        lowered = tag.casefold()
        if lowered == "div":
            if self._result_depths and self._result_depths[-1] == self._div_depth:
                self._result_depths.pop()
            self._div_depth = max(0, self._div_depth - 1)
            return
        if lowered != "a" or self._href is None:
            return
        title = " ".join("".join(self._text).split())
        self.links.append((self._href, title))
        self._href = None
        self._text = []


class OfficialFederalSearchTransport:
    """Direct discovery over CFPB search and the Federal Register v1 API."""

    backend = "official_federal"
    transport_version = "1"

    def __init__(
        self,
        *,
        max_results: int = 5,
        timeout_seconds: float = 15.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        if max_results < 1 or timeout_seconds <= 0:
            raise ValueError("official search limits must be positive")
        self.max_results = max_results
        self.timeout_seconds = timeout_seconds
        self.transport = transport
        self.last_external_calls = 0
        self.last_errors: list[str] = []

    def search(self, query: str) -> list[SearchHit]:
        if not query.strip():
            raise ValueError("search query must be non-empty")
        hits: list[SearchHit] = []
        errors: list[str] = []
        self.last_errors = errors
        self.last_external_calls = 0
        with httpx.Client(timeout=self.timeout_seconds, transport=self.transport, trust_env=False) as client:
            try:
                self.last_external_calls += 1
                response = client.get("https://www.consumerfinance.gov/search/", params={"q": query})
                response.raise_for_status()
                parser = _CfpbLinkParser()
                parser.feed(response.text)
                for href, title in parser.links:
                    url = urljoin("https://www.consumerfinance.gov/search/", href)
                    parsed = urlsplit(url)
                    if parsed.hostname != "www.consumerfinance.gov" or parsed.path.rstrip("/") == "/search":
                        continue
                    hits.append(SearchHit(title or url, url, source="cfpb"))
            except Exception as exc:
                errors.append(f"CFPB: {type(exc).__name__}: {exc}")
            try:
                self.last_external_calls += 1
                response = client.get(
                    "https://www.federalregister.gov/api/v1/documents.json",
                    params={
                        "per_page": self.max_results,
                        "order": "relevance",
                        "conditions[term]": query,
                    },
                )
                response.raise_for_status()
                payload = response.json()
                items = payload.get("results", []) if isinstance(payload, Mapping) else []
                for item in items if isinstance(items, list) else []:
                    if not isinstance(item, Mapping):
                        continue
                    document_number = item.get("document_number")
                    publication_date = item.get("publication_date")
                    if (
                        isinstance(document_number, str) and document_number.strip()
                        and isinstance(publication_date, str) and len(publication_date) == 10
                    ):
                        date_path = publication_date.replace("-", "/")
                        url = (
                            "https://www.federalregister.gov/documents/full_text/text/"
                            f"{date_path}/{quote(document_number, safe='')}.txt"
                        )
                    else:
                        url = item.get("html_url")
                    if not isinstance(url, str) or not url.strip():
                        continue
                    title = item.get("title")
                    abstract = item.get("abstract") or ""
                    normalized_title = title.strip() if isinstance(title, str) and title.strip() else url
                    hits.append(SearchHit(
                        normalized_title,
                        url,
                        abstract.strip() if isinstance(abstract, str) else "",
                        source="federal_register",
                    ))
            except Exception as exc:
                errors.append(f"Federal Register: {type(exc).__name__}: {exc}")
        unique: list[SearchHit] = []
        seen: set[str] = set()
        for hit in hits:
            if hit.url in seen:
                continue
            seen.add(hit.url)
            unique.append(hit)
            if len(unique) >= self.max_results:
                break
        if not unique and len(errors) == 2:
            raise RuntimeError("; ".join(errors))
        return unique


def build_search_transports(ids: Sequence[str], *, max_results: int) -> list[SearchTransport]:
    """Build only the explicitly selected transports, in their frozen order."""
    builders = {
        "official_federal": lambda: OfficialFederalSearchTransport(max_results=max_results),
    }
    try:
        return [builders[transport_id]() for transport_id in ids]
    except KeyError as exc:
        raise ValueError(f"unknown search transport: {exc.args[0]}") from exc
