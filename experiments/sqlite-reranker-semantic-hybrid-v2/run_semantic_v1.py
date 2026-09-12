#!/usr/bin/env python3
"""Semantically rank every exact chunk in the frozen shared pool."""

from __future__ import annotations

import math
from pathlib import Path
import sys
from time import perf_counter

from fastembed import TextEmbedding


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from comparison_common_v1 import candidate_key, load_pool, write_new  # noqa: E402


OUTPUT = HERE / "semantic-output-v1.json"
MODEL_NAME = "BAAI/bge-small-en-v1.5"
CACHE = ROOT / "plugins/semantic-retrieval/.venv/model-cache"


def cosine(left, right) -> float:
    numerator = sum(float(a) * float(b) for a, b in zip(left, right, strict=True))
    left_norm = math.sqrt(sum(float(value) ** 2 for value in left))
    right_norm = math.sqrt(sum(float(value) ** 2 for value in right))
    return numerator / (left_norm * right_norm) if left_norm and right_norm else 0.0


def load_model() -> TextEmbedding:
    return TextEmbedding(
        model_name=MODEL_NAME,
        cache_dir=str(CACHE),
        threads=1,
        local_files_only=True,
    )


def preflight() -> None:
    pool = load_pool()
    model = load_model()
    query = pool["cells"][0]["query"]
    passage = pool["cells"][0]["candidates"][0]["text"]
    query_vector = next(model.query_embed(query))
    passage_vector = next(model.passage_embed(passage))
    score = cosine(query_vector, passage_vector)
    if len(query_vector) != 384 or len(passage_vector) != 384 or not math.isfinite(score):
        raise ValueError("offline semantic runner preflight failed")
    print("SEMANTIC PREFLIGHT PASS: exact runner scored one frozen candidate offline")


def main() -> None:
    pool = load_pool()
    unique = {}
    for cell in pool["cells"]:
        for item in cell["candidates"]:
            unique.setdefault(candidate_key(item), item)
    model = load_model()
    keys = list(unique)
    started = perf_counter()
    vectors = list(model.passage_embed([unique[key]["text"] for key in keys], batch_size=32))
    vector_by_key = dict(zip(keys, vectors, strict=True))
    embed_ms = round((perf_counter() - started) * 1000, 3)
    cells = []
    for cell in pool["cells"]:
        query_started = perf_counter()
        query_vector = next(model.query_embed(cell["query"]))
        ranked = [(cosine(query_vector, vector_by_key[candidate_key(item)]), index, item)
                  for index, item in enumerate(cell["candidates"])]
        ranked.sort(key=lambda row: (-row[0], row[1]))
        candidates = [{**item, "rank": rank, "score": round(score, 8),
                       "retriever": "semantic-exact-1800"}
                      for rank, (score, _index, item) in enumerate(ranked, 1)]
        cells.append({"question_id": cell["question_id"], "arm": "S1-semantic",
                      "query": cell["query"], "candidate_count": len(candidates),
                      "query_and_rank_ms": round((perf_counter() - query_started) * 1000, 3),
                      "candidates": candidates})
    write_new(OUTPUT, {"schema_version": 1, "status": "candidate output frozen",
                       "model": MODEL_NAME, "unique_chunks_embedded": len(unique),
                       "passage_embedding_ms": embed_ms, "cells": cells})
    print(f"SEMANTIC PASS: embedded {len(unique)} unique chunks and froze four rankings")


if __name__ == "__main__":
    if sys.argv[1:] == ["--preflight"]:
        preflight()
    else:
        main()
