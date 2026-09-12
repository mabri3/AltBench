#!/usr/bin/env python3
"""Freeze complete BM25 rankings using candidate-visible inputs only."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sqlite3
from time import perf_counter
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
INPUTS = ROOT / "experiments/sqlite-law-level-retrieval-v1"
RAW_PATH = HERE / "raw-results-v1.json"
QUESTION_ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
CHUNK_LIMIT = 1_800
STOP_WORDS = frozenset(
    {"the", "and", "for", "that", "with", "from", "what", "when", "where",
     "which", "this", "into", "uses", "provide"}
)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def query_expression(query: str) -> str:
    terms: list[str] = []
    seen: set[str] = set()
    for token in re.findall(r"[A-Za-z0-9]+", query):
        term = token.lower()
        if len(term) < 3 or term in STOP_WORDS or term in seen:
            continue
        seen.add(term)
        terms.append(term)
    return " OR ".join(f'"{term}"' for term in terms)


def split_long_block(start: int, end: int, text: str, limit: int) -> Iterable[tuple[int, int]]:
    cursor = start
    while end - cursor > limit:
        hard_end = cursor + limit
        newline = text.rfind("\n", cursor + 1, hard_end + 1)
        piece_end = newline + 1 if newline >= cursor + 1 else hard_end
        yield cursor, piece_end
        cursor = piece_end
    if cursor < end:
        yield cursor, end


def chunks(text: str, limit: int) -> Iterable[tuple[int, int]]:
    cursor = 0
    for separator in re.finditer(r"\n{2,}", text):
        start, end = cursor, separator.start()
        if text[start:end].strip():
            yield from split_long_block(start, end, text, limit)
        cursor = separator.end()
    if text[cursor:].strip():
        yield from split_long_block(cursor, len(text), text, limit)


def load_sources() -> tuple[list[dict[str, Any]], dict[str, str]]:
    manifest = read_json(INPUTS / "sources-v1.json")
    sources: list[dict[str, Any]] = []
    laws: dict[str, str] = {}
    for item in manifest["sources"]:
        path = ROOT / item["path"]
        data = path.read_bytes()
        if sha256_bytes(data) != item["sha256"]:
            raise ValueError(f"source hash changed: {item['id']}")
        text = data.decode("utf-8")
        sources.append({"id": item["id"], "text": text})
        laws[item["id"]] = item["law"]
    if [item["id"] for item in sources] != [f"FULL{i:02d}" for i in range(1, 14)]:
        raise ValueError("source order changed")
    return sources, laws


def rank(query: str, sources: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    started = perf_counter()
    db = sqlite3.connect(":memory:")
    try:
        db.execute(
            "CREATE VIRTUAL TABLE chunks USING fts5("
            "text, source_id UNINDEXED, source_order UNINDEXED, "
            "start_offset UNINDEXED, end_offset UNINDEXED, tokenize='unicode61')"
        )
        rows: list[tuple[str, str, int, int, int]] = []
        for source_order, source in enumerate(sources):
            for start, end in chunks(source["text"], CHUNK_LIMIT):
                rows.append((source["text"][start:end], source["id"], source_order, start, end))
        db.executemany(
            "INSERT INTO chunks(text, source_id, source_order, start_offset, end_offset) "
            "VALUES (?, ?, ?, ?, ?)", rows
        )
        index_ms = round((perf_counter() - started) * 1000, 3)
        expression = query_expression(query)
        query_started = perf_counter()
        found = [] if not expression else db.execute(
            "SELECT source_id, start_offset, end_offset, text, bm25(chunks) AS rank "
            "FROM chunks WHERE chunks MATCH ? "
            "ORDER BY rank ASC, source_order ASC, start_offset ASC",
            (expression,),
        ).fetchall()
        query_ms = round((perf_counter() - query_started) * 1000, 3)
    finally:
        db.close()
    candidates = [
        {"rank": i, "source_id": source_id, "start": int(start), "end": int(end),
         "text": text, "text_sha256": sha256_bytes(text.encode("utf-8")),
         "score": round(-float(score), 12)}
        for i, (source_id, start, end, text, score) in enumerate(found, 1)
    ]
    return candidates, {"chunks_indexed": len(rows), "index_ms": index_ms,
                        "query_ms": query_ms, "sqlite_version": sqlite3.sqlite_version}


def build_raw() -> dict[str, Any]:
    questions = read_json(INPUTS / "questions-v1.json")
    routes = read_json(INPUTS / "routes-v1.json")
    sources, laws = load_sources()
    cells = []
    for question_id in QUESTION_ORDER:
        allowed = set(routes[question_id])
        selected = [source for source in sources if laws[source["id"]] in allowed]
        candidates, metrics = rank(questions[question_id]["question"], selected)
        cells.append({
            "cell_id": f"{question_id}::C0-full-depth",
            "question_id": question_id,
            "query": questions[question_id]["question"],
            "source_ids": [source["id"] for source in selected],
            "candidate_count": len(candidates),
            "candidates": candidates,
            **metrics,
        })
    return {
        "schema_version": 1,
        "experiment_id": "sqlite-bm25-rank-depth-v1",
        "status": "candidate rankings frozen; parity pending",
        "settings": {"chunk_chars": CHUNK_LIMIT, "result_limit": None,
                     "ranker": "SQLite FTS5 bm25 ascending; source order; start offset"},
        "model_calls": 0,
        "network_calls": 0,
        "cells": cells,
    }


def validate_raw(path: Path = RAW_PATH) -> int:
    raw = read_json(path)
    if raw.get("status") != "candidate rankings frozen; parity pending":
        raise ValueError("unexpected raw status")
    if [cell["question_id"] for cell in raw.get("cells", [])] != list(QUESTION_ORDER):
        raise ValueError("four ordered cells are required")
    sources, _ = load_sources()
    by_id = {source["id"]: source["text"] for source in sources}
    for cell in raw["cells"]:
        if cell["candidate_count"] != len(cell["candidates"]):
            raise ValueError("candidate count mismatch")
        for rank_value, candidate in enumerate(cell["candidates"], 1):
            text = by_id[candidate["source_id"]][candidate["start"]:candidate["end"]]
            if candidate["rank"] != rank_value or candidate["text"] != text:
                raise ValueError("candidate provenance or order failed")
            if candidate["text_sha256"] != sha256_bytes(text.encode("utf-8")):
                raise ValueError("candidate hash failed")
    return len(raw["cells"])


def main() -> None:
    if RAW_PATH.exists():
        raise FileExistsError("raw-results-v1.json already exists")
    raw = build_raw()
    RAW_PATH.write_text(json.dumps(raw, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    validate_raw()
    print(f"RUN PASS: froze {len(raw['cells'])} complete rankings")


if __name__ == "__main__":
    main()
