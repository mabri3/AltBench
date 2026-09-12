#!/usr/bin/env python3
"""Score each exact frozen top-128 BM25 pool with Q0 and Q1."""

from __future__ import annotations

from pathlib import Path
import sys
from time import perf_counter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "plugins/cross-encoder-reranker/src"))
from candidate_common_v1 import key, load_controls, load_queries, text_hash, write_new
import plugin

OUTPUT = HERE / "reranker-q1-output-v1.json"


def score(scorer, query: str, candidates: list[dict]) -> list[dict]:
    scores = scorer.score(query, [item["text"] for item in candidates])
    ranked = sorted(zip(scores, range(len(candidates)), candidates), key=lambda row: (-row[0], row[1]))
    return [{**item, "rank": rank, "score": float(value), "retriever": "sqlite-bm25",
             "text_sha256": text_hash(item["text"])}
            for rank, (value, _index, item) in enumerate(ranked, 1)]


def preflight() -> None:
    pool, _r0, _s0 = load_controls()
    scorer = plugin.OnnxCrossEncoder()
    values = scorer.score("offline query", [pool["cells"][0]["candidates"][0]["text"]])
    if len(values) != 1:
        raise ValueError("offline reranker probe failed")
    print("RERANKER PREFLIGHT PASS: exact pool and local model are available offline")


def main() -> None:
    pool, r0, _s0 = load_controls()
    queries = load_queries()
    stored = {cell["question_id"]: cell for cell in r0["cells"]}
    scorer = plugin.OnnxCrossEncoder()
    cells = []
    for cell in pool["cells"]:
        question_id = cell["question_id"]
        candidates = cell["candidates"][:128]
        started = perf_counter()
        q0 = score(scorer, queries[question_id]["q0"], candidates)
        expected = stored[question_id]["candidates"]
        if [key(x) for x in q0[:10]] != [key(x) for x in expected]:
            raise ValueError(f"stored R0 order did not reproduce for {question_id}")
        for left, right in zip(q0[:10], expected, strict=True):
            if abs(left["score"] - right["score"]) > 1e-8:
                raise ValueError(f"stored R0 score did not reproduce for {question_id}")
        q1 = score(scorer, queries[question_id]["q1"], candidates)
        cells.append({"question_id": question_id, "arm": "R1", "query": queries[question_id]["q1"],
                      "input_candidates": len(candidates), "elapsed_ms": round((perf_counter()-started)*1000, 3),
                      "q0_diagnostic_candidates": q0, "candidates": q1})
    write_new(OUTPUT, {"schema_version": 1, "status": "candidate output frozen",
              "model": plugin.MODEL_REPOSITORY, "model_revision": plugin.MODEL_REVISION,
              "input_depth": 128, "network_calls": 0, "model_api_calls": 0, "cells": cells})
    print("RERANKER PASS: reproduced R0 and froze four Q1 rankings")


if __name__ == "__main__":
    preflight() if sys.argv[1:] == ["--preflight"] else main()
