#!/usr/bin/env python3
"""Deterministic SQLite FTS5 retriever for a legal-chunking experiment."""

from __future__ import annotations

import json
import re
import sqlite3
import sys
from time import perf_counter
from typing import Any, Iterable


PROTOCOL_VERSION = 1
DEFAULT_MAX_RESULTS = 8
MIN_MAX_RESULTS = 1
MAX_MAX_RESULTS = 20
DEFAULT_MAX_CHUNK_CHARS = 1_800
MIN_MAX_CHUNK_CHARS = 200
MAX_MAX_CHUNK_CHARS = 4_000
DEFAULT_CHUNK_MODE = "current_1800"
CHUNK_MODES = frozenset(
    {"current_1800", "legal_paragraph", "legal_subparagraph"}
)
LEGAL_PARAGRAPH_BOUNDARY = re.compile(
    r"^[ \t]*(?:(?:§|Section\b|Sec\.)[ \t]+\d|\([a-z]\)[ \t]+|\d+\.[ \t]+)",
    re.MULTILINE,
)
LEGAL_SUBPARAGRAPH_BOUNDARY = re.compile(
    r"^[ \t]*(?:(?:§|Section\b|Sec\.)[ \t]+\d|\([a-z]\)[ \t]+|\d+\.[ \t]+"
    r"|\(\d+\)[ \t]+|\([ivxlcdm]+\)[ \t]+|\([A-Z]\)[ \t]+|\([IVXLCDM]+\)[ \t]+)",
    re.MULTILINE,
)
STOP_WORDS = frozenset(
    {
        "the",
        "and",
        "for",
        "that",
        "with",
        "from",
        "what",
        "when",
        "where",
        "which",
        "this",
        "into",
        "uses",
        "provide",
    }
)


def _bounded_int(
    settings: dict[str, Any], name: str, default: int, minimum: int, maximum: int
) -> int:
    value = settings.get(name, default)
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer from {minimum} to {maximum}")
    if value < minimum or value > maximum:
        raise ValueError(f"{name} must be an integer from {minimum} to {maximum}")
    return value


def _query_expression(query: str) -> str:
    terms: list[str] = []
    seen: set[str] = set()
    for token in re.findall(r"[A-Za-z0-9]+", query):
        term = token.lower()
        if len(term) < 3 or term in STOP_WORDS or term in seen:
            continue
        seen.add(term)
        terms.append(term)
    return " OR ".join(f'"{term}"' for term in terms)


def _chunk_mode(settings: dict[str, Any]) -> str:
    value = settings.get("chunk_mode", DEFAULT_CHUNK_MODE)
    if not isinstance(value, str) or value not in CHUNK_MODES:
        allowed = ", ".join(sorted(CHUNK_MODES))
        raise ValueError(f"chunk_mode must be one of: {allowed}")
    return value


def _split_long_block(
    start: int, end: int, text: str, limit: int
) -> Iterable[tuple[int, int]]:
    cursor = start
    while end - cursor > limit:
        hard_end = cursor + limit
        newline = text.rfind("\n", cursor + 1, hard_end + 1)
        piece_end = newline + 1 if newline >= cursor + 1 else hard_end
        yield cursor, piece_end
        cursor = piece_end
    if cursor < end:
        yield cursor, end


def _current_chunks(text: str, limit: int) -> Iterable[tuple[int, int]]:
    cursor = 0
    for separator in re.finditer(r"\n{2,}", text):
        start, end = cursor, separator.start()
        if text[start:end].strip():
            yield from _split_long_block(start, end, text, limit)
        cursor = separator.end()
    if text[cursor:].strip():
        yield from _split_long_block(cursor, len(text), text, limit)


def _structured_block_chunks(
    text: str,
    start: int,
    end: int,
    limit: int,
    boundary: re.Pattern[str],
) -> Iterable[tuple[int, int]]:
    starts = [start]
    starts.extend(
        match.start()
        for match in boundary.finditer(text, start, end)
        if match.start() > start
    )
    for unit_start, unit_end in zip(starts, [*starts[1:], end]):
        if text[unit_start:unit_end].strip():
            yield from _split_long_block(unit_start, unit_end, text, limit)


def _structured_chunks(
    text: str, limit: int, boundary: re.Pattern[str]
) -> Iterable[tuple[int, int]]:
    cursor = 0
    for separator in re.finditer(r"\n{2,}", text):
        yield from _structured_block_chunks(
            text, cursor, separator.start(), limit, boundary
        )
        cursor = separator.end()
    yield from _structured_block_chunks(text, cursor, len(text), limit, boundary)


def _chunks(text: str, limit: int, mode: str) -> Iterable[tuple[int, int]]:
    if mode == "current_1800":
        yield from _current_chunks(text, limit)
    elif mode == "legal_paragraph":
        yield from _structured_chunks(text, limit, LEGAL_PARAGRAPH_BOUNDARY)
    else:
        yield from _structured_chunks(text, limit, LEGAL_SUBPARAGRAPH_BOUNDARY)


def retrieve(payload: dict[str, Any], settings: dict[str, Any]) -> dict[str, Any]:
    query = payload.get("query")
    sources = payload.get("sources")
    if not isinstance(query, str) or not isinstance(sources, list):
        raise ValueError("retrieve needs a text query and a sources list")
    unknown_settings = set(settings) - {
        "max_results",
        "max_chunk_chars",
        "chunk_mode",
    }
    if unknown_settings:
        raise ValueError(f"unknown setting: {sorted(unknown_settings)[0]}")
    max_results = _bounded_int(
        settings, "max_results", DEFAULT_MAX_RESULTS, MIN_MAX_RESULTS, MAX_MAX_RESULTS
    )
    max_chunk_chars = _bounded_int(
        settings,
        "max_chunk_chars",
        DEFAULT_MAX_CHUNK_CHARS,
        MIN_MAX_CHUNK_CHARS,
        MAX_MAX_CHUNK_CHARS,
    )
    chunk_mode = _chunk_mode(settings)

    checked_sources: list[tuple[int, str, str]] = []
    source_ids: set[str] = set()
    for source_order, source in enumerate(sources):
        if (
            not isinstance(source, dict)
            or not isinstance(source.get("id"), str)
            or not source["id"].strip()
            or not isinstance(source.get("text"), str)
        ):
            raise ValueError("each source needs a non-empty text id and text field")
        if source["id"] in source_ids:
            raise ValueError("source ids must be unique")
        source_ids.add(source["id"])
        checked_sources.append((source_order, source["id"], source["text"]))

    started = perf_counter()
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute(
            "CREATE VIRTUAL TABLE chunks USING fts5("
            "text, source_id UNINDEXED, source_order UNINDEXED, "
            "start_offset UNINDEXED, end_offset UNINDEXED, tokenize='unicode61')"
        )
        rows: list[tuple[str, str, int, int, int]] = []
        for source_order, source_id, text in checked_sources:
            for start, end in _chunks(text, max_chunk_chars, chunk_mode):
                rows.append((text[start:end], source_id, source_order, start, end))
        connection.executemany(
            "INSERT INTO chunks(text, source_id, source_order, start_offset, end_offset) "
            "VALUES (?, ?, ?, ?, ?)",
            rows,
        )
        index_ms = round((perf_counter() - started) * 1_000, 3)

        expression = _query_expression(query)
        query_started = perf_counter()
        ranked = (
            []
            if not expression or not rows
            else connection.execute(
                "SELECT source_id, start_offset, end_offset, text, bm25(chunks) AS rank "
                "FROM chunks WHERE chunks MATCH ? "
                "ORDER BY rank ASC, source_order ASC, start_offset ASC LIMIT ?",
                (expression, max_results),
            ).fetchall()
        )
        query_ms = round((perf_counter() - query_started) * 1_000, 3)
    finally:
        connection.close()

    candidates = [
        {
            "source_id": source_id,
            "start": int(start),
            "end": int(end),
            "text": text,
            "score": round(-float(rank), 12),
        }
        for source_id, start, end, text, rank in ranked
    ]
    return {
        "candidates": candidates,
        "sqlite_version": sqlite3.sqlite_version,
        "chunks_indexed": len(rows),
        "index_ms": index_ms,
        "query_ms": query_ms,
        "chunk_mode": chunk_mode,
    }


def respond(request: dict[str, Any]) -> dict[str, Any]:
    if request.get("protocol_version") != PROTOCOL_VERSION:
        raise ValueError("unsupported protocol version")
    if request.get("operation") != "retrieve":
        raise ValueError("unsupported operation")
    settings = request.get("settings")
    payload = request.get("payload")
    if not isinstance(settings, dict) or not isinstance(payload, dict):
        raise ValueError("settings and payload must be objects")
    return {
        "protocol_version": PROTOCOL_VERSION,
        "id": request.get("id"),
        "ok": True,
        "result": retrieve(payload, settings),
        "metrics": {"tokens": 0, "cost": 0},
    }


def main() -> None:
    request: object = None
    try:
        request = json.loads(sys.stdin.readline())
        if not isinstance(request, dict):
            raise ValueError("request must be a JSON object")
        response = respond(request)
    except Exception as exc:
        response = {
            "protocol_version": PROTOCOL_VERSION,
            "id": request.get("id") if isinstance(request, dict) else None,
            "ok": False,
            "error": f"{type(exc).__name__}: {exc}",
        }
    print(json.dumps(response, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
