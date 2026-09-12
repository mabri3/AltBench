#!/usr/bin/env python3
"""Semantically rank the exact frozen 444 candidate instances with Q1."""

from __future__ import annotations

import math
from pathlib import Path
import sys
from time import perf_counter
from fastembed import TextEmbedding

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from candidate_common_v1 import key, load_controls, load_queries, write_new

OUTPUT = HERE / "semantic-q1-output-v1.json"
MODEL = "BAAI/bge-small-en-v1.5"
CACHE = ROOT / "plugins/semantic-retrieval/.venv/model-cache"


def cosine(left, right):
    numerator = sum(float(a) * float(b) for a, b in zip(left, right, strict=True))
    ln = math.sqrt(sum(float(v) ** 2 for v in left)); rn = math.sqrt(sum(float(v) ** 2 for v in right))
    return numerator / (ln * rn) if ln and rn else 0.0


def model():
    return TextEmbedding(model_name=MODEL, cache_dir=str(CACHE), threads=1, local_files_only=True)


def preflight() -> None:
    pool, _r0, _s0 = load_controls(); scorer = model()
    qv = next(scorer.query_embed("offline query")); pv = next(scorer.passage_embed(pool["cells"][0]["candidates"][0]["text"]))
    if len(qv) != 384 or not math.isfinite(cosine(qv, pv)):
        raise ValueError("offline semantic probe failed")
    print("SEMANTIC PREFLIGHT PASS: exact pool and local model are available offline")


def main() -> None:
    pool, _r0, _s0 = load_controls(); queries = load_queries(); scorer = model()
    unique = {}
    for cell in pool["cells"]:
        for item in cell["candidates"]: unique.setdefault(key(item), item)
    keys = list(unique); started = perf_counter()
    vectors = list(scorer.passage_embed([unique[k]["text"] for k in keys], batch_size=32))
    by_key = dict(zip(keys, vectors, strict=True)); cells = []
    for cell in pool["cells"]:
        qid = cell["question_id"]; qv = next(scorer.query_embed(queries[qid]["q1"]))
        rows = [(cosine(qv, by_key[key(item)]), index, item) for index, item in enumerate(cell["candidates"])]
        rows.sort(key=lambda row: (-row[0], row[1]))
        ranked = [{**item, "rank": rank, "score": round(value, 8), "retriever": "semantic-exact-1800"}
                  for rank, (value, _index, item) in enumerate(rows, 1)]
        cells.append({"question_id": qid, "arm": "S1", "query": queries[qid]["q1"],
                      "candidate_count": len(ranked), "candidates": ranked})
    write_new(OUTPUT, {"schema_version": 1, "status": "candidate output frozen", "model": MODEL,
              "unique_chunks_embedded": len(unique), "passage_embedding_ms": round((perf_counter()-started)*1000,3),
              "network_calls": 0, "model_api_calls": 0, "cells": cells})
    print("SEMANTIC PASS: froze four Q1 rankings over the exact shared pool")


if __name__ == "__main__":
    preflight() if sys.argv[1:] == ["--preflight"] else main()
