#!/usr/bin/env python3
"""Fuse frozen full BM25 and semantic ranks with reciprocal-rank fusion."""

from __future__ import annotations

from pathlib import Path
import sys
from typing import Any


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from comparison_common_v1 import candidate_key, load_pool, read_json, write_new  # noqa: E402


SEMANTIC = HERE / "semantic-output-v1.json"
OUTPUT = HERE / "hybrid-output-v1.json"
RRF_K = 60


def fuse(lexical: list[dict[str, Any]], semantic: list[dict[str, Any]], k: int) -> list[dict[str, Any]]:
    lexical_rank = {candidate_key(item): rank for rank, item in enumerate(lexical, 1)}
    semantic_rank = {candidate_key(item): rank for rank, item in enumerate(semantic, 1)}
    if set(lexical_rank) != set(semantic_rank):
        raise ValueError("BM25 and semantic pools differ")
    rows = []
    for item in lexical:
        key = candidate_key(item)
        score = 1 / (k + lexical_rank[key]) + 1 / (k + semantic_rank[key])
        rows.append((score, lexical_rank[key], item["source_id"], item["start"], item,
                     semantic_rank[key]))
    rows.sort(key=lambda row: (-row[0], row[1], row[2], row[3]))
    return [{**item, "fusion_score": round(score, 12), "bm25_rank": lexical_rank_value,
             "semantic_rank": semantic_rank_value, "retriever": "rrf-bm25-semantic"}
            for score, lexical_rank_value, _source, _start, item, semantic_rank_value in rows]


def main() -> None:
    pool = load_pool()
    semantic = read_json(SEMANTIC)
    cells = []
    for lexical_cell, semantic_cell in zip(pool["cells"], semantic["cells"], strict=True):
        if lexical_cell["question_id"] != semantic_cell["question_id"]:
            raise ValueError("question order differs")
        ranked = fuse(lexical_cell["candidates"], semantic_cell["candidates"], RRF_K)
        candidates = [{**item, "rank": rank} for rank, item in enumerate(ranked, 1)]
        cells.append({"question_id": lexical_cell["question_id"], "arm": "H1-rrf-hybrid",
                      "candidate_count": len(candidates), "candidates": candidates})
    write_new(OUTPUT, {"schema_version": 1, "status": "candidate output frozen",
                       "method": "reciprocal-rank fusion", "rrf_k": RRF_K, "cells": cells})
    print("HYBRID PASS: froze four full fused rankings")


if __name__ == "__main__":
    main()
