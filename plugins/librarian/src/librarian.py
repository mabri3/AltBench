"""Bounded, local authority routing for the Librarian command plugin."""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import re
from typing import Any, Mapping, Sequence
import unicodedata
from urllib.parse import urlsplit


PROTOCOL_VERSION = 1
DEFAULT_MAX_RESULTS = 5
MAX_RESULTS = 10
MAX_QUERY_LENGTH = 500
MAX_TITLE_LENGTH = 300
MAX_URL_LENGTH = 2048
MAX_SNIPPET_LENGTH = 1000
MAX_ERROR_LENGTH = 500

AUTHORITY_FIELDS = frozenset(
    {
        "id",
        "law",
        "citation",
        "title",
        "authority_type",
        "url",
        "source_status",
        "edition_or_status",
        "checked_on",
        "topics",
        "aliases",
        "summary",
    }
)
ISSUE_FIELDS = frozenset(
    {"id", "title", "phrases", "terms", "authority_ids", "routing_note"}
)
TEXT_AUTHORITY_FIELDS = AUTHORITY_FIELDS - {"topics", "aliases"}
TEXT_ISSUE_FIELDS = ISSUE_FIELDS - {"phrases", "terms", "authority_ids"}
STOP_WORDS = frozenset(
    {
        "a",
        "an",
        "and",
        "are",
        "can",
        "do",
        "does",
        "for",
        "how",
        "i",
        "in",
        "is",
        "it",
        "may",
        "of",
        "or",
        "should",
        "the",
        "to",
        "us",
        "we",
        "what",
        "when",
        "whether",
        "with",
    }
)
ISSUE_GENERIC_TERMS = frozenset(
    {"action", "adverse", "application", "based", "consumer", "credit", "notice", "report"}
)


class CatalogError(ValueError):
    """The checked-in catalog does not satisfy the bounded data contract."""


@dataclass(frozen=True)
class Authority:
    id: str
    law: str
    citation: str
    title: str
    authority_type: str
    url: str
    source_status: str
    edition_or_status: str
    checked_on: str
    topics: tuple[str, ...]
    aliases: tuple[str, ...]
    summary: str

    @property
    def output_title(self) -> str:
        return f"{self.citation} — {self.title}"

    @property
    def searchable_text(self) -> str:
        return " ".join(
            (self.law, self.citation, self.title, *self.topics, *self.aliases)
        )

    @property
    def is_withdrawn(self) -> bool:
        return self.source_status == "withdrawn_guidance"


@dataclass(frozen=True)
class Issue:
    id: str
    title: str
    phrases: tuple[str, ...]
    terms: tuple[str, ...]
    authority_ids: tuple[str, ...]
    routing_note: str


def _normalize(value: str) -> str:
    """Make common legal citation spellings compare as the same phrase."""
    value = unicodedata.normalize("NFKC", value).casefold()
    value = value.replace("§", " section ")
    value = re.sub(r"\bu\s*\.?\s*s\s*\.?\s*c\s*\.?", " usc ", value)
    value = re.sub(r"\bc\s*\.?\s*f\s*\.?\s*r\s*\.?", " cfr ", value)
    value = re.sub(r"\bsections?\b", " ", value)
    return " ".join(re.findall(r"[^\W_]+", value, flags=re.UNICODE))


def _tokens(value: str) -> frozenset[str]:
    return frozenset(token for token in _normalize(value).split() if token not in STOP_WORDS)


def _contains_phrase(query: str, phrase: str) -> bool:
    normalized = _normalize(phrase)
    return bool(normalized) and f" {normalized} " in f" {query} "


def _is_citation_request(query: str, authority: Authority) -> bool:
    if _contains_phrase(query, authority.citation):
        return True
    return any(
        _contains_phrase(query, alias)
        and re.fullmatch(r"(?:cfpb )?(?:circular|bulletin) \d{4} \d{2}", _normalize(alias))
        for alias in authority.aliases
    )


def _read_jsonl(path: Path, label: str) -> list[dict[str, Any]]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise CatalogError(f"could not read {label} catalog: {exc}") from exc
    rows: list[dict[str, Any]] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            raise CatalogError(f"{label} catalog has an empty line at {line_number}")
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise CatalogError(f"invalid {label} JSONL at line {line_number}") from exc
        if not isinstance(row, dict):
            raise CatalogError(f"{label} catalog line {line_number} must be an object")
        rows.append(row)
    if not rows:
        raise CatalogError(f"{label} catalog is empty")
    return rows


def _required_text(row: Mapping[str, Any], field: str, label: str) -> str:
    value = row[field]
    if not isinstance(value, str) or not value.strip():
        raise CatalogError(f"{label} {field} must be non-empty text")
    if "\n" in value or "\r" in value:
        raise CatalogError(f"{label} {field} must be one line")
    return value


def _required_strings(row: Mapping[str, Any], field: str, label: str) -> tuple[str, ...]:
    value = row[field]
    if not isinstance(value, list) or not value:
        raise CatalogError(f"{label} {field} must be a non-empty text list")
    if any(not isinstance(item, str) or not item.strip() for item in value):
        raise CatalogError(f"{label} {field} must be a non-empty text list")
    if len(set(value)) != len(value):
        raise CatalogError(f"{label} {field} must not contain duplicates")
    return tuple(value)


def _validate_url(url: str, label: str) -> None:
    if len(url) > MAX_URL_LENGTH:
        raise CatalogError(f"{label} url is too long")
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
        raise CatalogError(f"{label} url must be credential-free https")


def _validate_routing_text(value: str, field: str, label: str) -> None:
    if any(mark in value for mark in ('"', "'", "“", "”", "‘", "’")):
        raise CatalogError(f"{label} {field} must not contain a quotation")
    if re.search(r"\b(always|certain|definitely|must|never|required|shall)\b", value, re.IGNORECASE):
        raise CatalogError(f"{label} {field} must not state a legal conclusion as certain")


@dataclass(frozen=True)
class LibrarianCatalog:
    authorities: tuple[Authority, ...]
    issues: tuple[Issue, ...]
    authority_by_id: Mapping[str, Authority]

    @classmethod
    def from_directory(cls, path: str | Path) -> "LibrarianCatalog":
        directory = Path(path)
        authority_rows = _read_jsonl(directory / "authorities.jsonl", "authority")
        issue_rows = _read_jsonl(directory / "issues.jsonl", "issue")

        authorities: list[Authority] = []
        seen_authorities: set[str] = set()
        for row in authority_rows:
            if set(row) != AUTHORITY_FIELDS:
                raise CatalogError("authority catalog records must have exact required fields")
            label = "authority record"
            values = {field: _required_text(row, field, label) for field in TEXT_AUTHORITY_FIELDS}
            authority_id = values["id"]
            if authority_id in seen_authorities:
                raise CatalogError(f"duplicate authority id: {authority_id}")
            seen_authorities.add(authority_id)
            _validate_url(values["url"], label)
            _validate_routing_text(values["summary"], "summary", label)
            authority = Authority(
                **values,
                topics=_required_strings(row, "topics", label),
                aliases=_required_strings(row, "aliases", label),
            )
            if len(authority.output_title) > MAX_TITLE_LENGTH:
                raise CatalogError("authority title exceeds the output limit")
            authorities.append(authority)

        authority_by_id = {authority.id: authority for authority in authorities}
        issues: list[Issue] = []
        seen_issues: set[str] = set()
        for row in issue_rows:
            if set(row) != ISSUE_FIELDS:
                raise CatalogError("issue catalog records must have exact required fields")
            label = "issue record"
            values = {field: _required_text(row, field, label) for field in TEXT_ISSUE_FIELDS}
            issue_id = values["id"]
            if issue_id in seen_issues:
                raise CatalogError(f"duplicate issue id: {issue_id}")
            seen_issues.add(issue_id)
            _validate_routing_text(values["routing_note"], "routing_note", label)
            authority_ids = _required_strings(row, "authority_ids", label)
            for authority_id in authority_ids:
                if authority_id not in authority_by_id:
                    raise CatalogError(f"unknown authority id: {authority_id}")
            issues.append(
                Issue(
                    **values,
                    phrases=_required_strings(row, "phrases", label),
                    terms=_required_strings(row, "terms", label),
                    authority_ids=authority_ids,
                )
            )
        return cls(tuple(authorities), tuple(issues), authority_by_id)

    def search(self, query: str, max_results: int) -> list[dict[str, str]]:
        normalized_query = _normalize(query)
        query_tokens = _tokens(query)
        ranked: dict[str, dict[str, Any]] = {}

        for authority in self.authorities:
            citation_exact = _is_citation_request(normalized_query, authority)
            if authority.is_withdrawn and not citation_exact:
                continue
            alias_exact = any(_contains_phrase(normalized_query, alias) for alias in authority.aliases)
            overlap = len(query_tokens & _tokens(authority.searchable_text))
            if not (citation_exact or alias_exact or overlap >= 2):
                continue
            score = overlap * 10
            if citation_exact:
                score += 10000
            if alias_exact:
                score += 9000
            ranked[authority.id] = {
                "score": score,
                "order_bonus": 0.0,
                "issues": [],
            }

        for issue in self.issues:
            exact_phrases = [phrase for phrase in issue.phrases if _contains_phrase(normalized_query, phrase)]
            matching_terms = query_tokens & _tokens(" ".join(issue.terms))
            if not exact_phrases and (
                len(matching_terms) < 2
                or not matching_terms - ISSUE_GENERIC_TERMS
            ):
                continue
            issue_score = len(matching_terms) * 100 + len(exact_phrases) * 1000
            for position, authority_id in enumerate(issue.authority_ids):
                authority = self.authority_by_id[authority_id]
                if authority.is_withdrawn and not _is_citation_request(normalized_query, authority):
                    continue
                entry = ranked.setdefault(
                    authority_id,
                    {"score": 0, "order_bonus": 0.0, "issues": []},
                )
                entry["score"] += issue_score
                entry["order_bonus"] += (len(issue.authority_ids) - position) / 1000
                entry["issues"].append(issue)

        ordered = sorted(
            ranked.items(),
            key=lambda item: (-item[1]["score"], -item[1]["order_bonus"], item[0]),
        )
        return [self._hit(authority_id, details["issues"]) for authority_id, details in ordered[:max_results]]

    def _hit(self, authority_id: str, matched_issues: Sequence[Issue]) -> dict[str, str]:
        authority = self.authority_by_id[authority_id]
        issue_ids = ", ".join(issue.id for issue in matched_issues)
        notes = " ".join(issue.routing_note for issue in matched_issues)
        parts = [
            authority.law,
            authority.authority_type,
            authority.summary,
            "Unreviewed routing help; read the fetched source before answering.",
        ]
        if authority.is_withdrawn:
            parts.append(
                f"WITHDRAWN: {authority.edition_or_status}; do not treat this as current guidance."
            )
        if issue_ids:
            parts.append(f"matched issue cards: {issue_ids}; {notes}")
        snippet = " · ".join(part for part in parts if part)
        if len(snippet) > MAX_SNIPPET_LENGTH:
            raise CatalogError("catalog routing output exceeds the snippet limit")
        title = authority.output_title
        if len(title) > MAX_TITLE_LENGTH:
            raise CatalogError("catalog title exceeds the output limit")
        return {"title": title, "url": authority.url, "snippet": snippet}


_CATALOGS: dict[Path, LibrarianCatalog] = {}


def _catalog(data_dir: str | Path | None) -> LibrarianCatalog:
    directory = (
        Path(data_dir)
        if data_dir is not None
        else Path(__file__).resolve().parents[1] / "data"
    ).resolve()
    cached = _CATALOGS.get(directory)
    if cached is None:
        cached = LibrarianCatalog.from_directory(directory)
        _CATALOGS[directory] = cached
    return cached


def _bounded_error(error: object) -> str:
    text = " ".join(str(error).split()) or "invalid request"
    return text[:MAX_ERROR_LENGTH]


def _failure(request_id: str | None, error: object) -> dict[str, object]:
    return {
        "protocol_version": PROTOCOL_VERSION,
        "id": request_id,
        "ok": False,
        "error": _bounded_error(error),
        "metrics": {"tokens": 0, "cost": 0},
    }


def _validate_request(request: object) -> tuple[str, str, int]:
    if not isinstance(request, Mapping):
        raise ValueError("request must be an object")
    if set(request) != {"protocol_version", "id", "operation", "settings", "payload"}:
        raise ValueError("request must contain only the required envelope fields")
    request_id = request["id"]
    if not isinstance(request_id, str) or not request_id or len(request_id) > 200:
        raise ValueError("request id must be non-empty text up to 200 characters")
    if request["protocol_version"] != PROTOCOL_VERSION:
        raise ValueError("unsupported protocol version")
    if request["operation"] != "search":
        raise ValueError("unsupported operation")
    settings = request["settings"]
    if not isinstance(settings, Mapping) or set(settings) - {"max_results"}:
        raise ValueError("settings must contain only max_results")
    max_results = settings.get("max_results", DEFAULT_MAX_RESULTS)
    if isinstance(max_results, bool) or not isinstance(max_results, int) or not 1 <= max_results <= MAX_RESULTS:
        raise ValueError("max_results must be an integer from 1 through 10")
    payload = request["payload"]
    if not isinstance(payload, Mapping) or set(payload) != {"query"}:
        raise ValueError("payload must contain only query")
    query = payload["query"]
    if not isinstance(query, str) or not query.strip() or len(query) > MAX_QUERY_LENGTH:
        raise ValueError("query must be non-empty text up to 500 characters")
    return request_id, query, max_results


def handle_request(request: object, *, data_dir: str | Path | None = None) -> dict[str, object]:
    """Handle one bounded JSON-compatible Librarian search request."""
    request_id = request.get("id") if isinstance(request, Mapping) and isinstance(request.get("id"), str) else None
    try:
        request_id, query, max_results = _validate_request(request)
        hits = _catalog(data_dir).search(query, max_results)
    except (CatalogError, OSError, UnicodeError, ValueError, TypeError) as exc:
        return _failure(request_id, exc)
    errors = [] if hits else ["No catalog authority matched this query; continue with available evidence."]
    return {
        "protocol_version": PROTOCOL_VERSION,
        "id": request_id,
        "ok": True,
        "result": {"hits": hits, "external_calls": 0, "errors": errors},
        "metrics": {"tokens": 0, "cost": 0},
    }
