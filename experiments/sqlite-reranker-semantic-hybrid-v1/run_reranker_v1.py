#!/usr/bin/env python3
"""Rerank the frozen BM25 top-128 candidate pools with the pinned model."""

from __future__ import annotations

import sys
from pathlib import Path
from time import perf_counter


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "plugins/cross-encoder-reranker/src"))

from comparison_common_v1 import load_pool, text_hash, write_new  # noqa: E402
import plugin as reranker_plugin  # noqa: E402


OUTPUT = HERE / "reranker-output-v1.json"
INPUT_DEPTH = 128
RESULTS = 10


def main() -> None:
    pool = load_pool()
    scorer = reranker_plugin.OnnxCrossEncoder()
    cells = []
    for cell in pool["cells"]:
        candidates = [{**item, "retriever": "sqlite-bm25"} for item in cell["candidates"][:INPUT_DEPTH]]
        started = perf_counter()
        ranked = reranker_plugin.rerank(cell["query"], candidates, {"max_results": RESULTS}, scorer)
        elapsed_ms = round((perf_counter() - started) * 1000, 3)
        output = []
        for rank, item in enumerate(ranked, 1):
            output.append({**item, "rank": rank, "text_sha256": text_hash(item["text"])})
        cells.append({"question_id": cell["question_id"], "arm": "R1-cross-encoder",
                      "query": cell["query"], "input_candidates": len(candidates),
                      "candidate_count": len(output), "elapsed_ms": elapsed_ms,
                      "candidates": output})
    write_new(OUTPUT, {"schema_version": 1, "status": "candidate output frozen",
                       "model": reranker_plugin.MODEL_REPOSITORY,
                       "model_revision": reranker_plugin.MODEL_REVISION,
                       "input_depth": INPUT_DEPTH, "cells": cells})
    print("RERANKER PASS: froze four top-ten rankings")


if __name__ == "__main__":
    main()
