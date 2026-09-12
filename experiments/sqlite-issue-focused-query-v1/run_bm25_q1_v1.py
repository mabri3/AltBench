#!/usr/bin/env python3
"""Run unchanged SQLite BM25 with frozen Q1 queries."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from candidate_common_v1 import load_controls, load_queries, write_new

SPEC = importlib.util.spec_from_file_location(
    "rank_depth", ROOT / "experiments/sqlite-bm25-rank-depth-v1/run_rank_depth_v1.py"
)
rank_depth = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(rank_depth)
OUTPUT = HERE / "bm25-q1-output-v1.json"


def build() -> dict:
    pool, _r0, _s0 = load_controls()
    queries = load_queries()
    sources, laws = rank_depth.load_sources()
    cells = []
    for control in pool["cells"]:
        question_id = control["question_id"]
        allowed_ids = set(control["source_ids"])
        selected = [source for source in sources if source["id"] in allowed_ids]
        q0_ranked, _ = rank_depth.rank(queries[question_id]["q0"], selected)
        if [(x["source_id"], x["start"], x["end"], x["text_sha256"]) for x in q0_ranked] != [
            (x["source_id"], x["start"], x["end"], x["text_sha256"]) for x in control["candidates"]
        ]:
            raise ValueError(f"Q0 BM25 parity failed for {question_id}")
        ranked, metrics = rank_depth.rank(queries[question_id]["q1"], selected)
        cells.append({"question_id": question_id, "arm": "B1", "query": queries[question_id]["q1"],
                      "source_ids": control["source_ids"], "candidate_count": len(ranked),
                      "candidates": ranked, **metrics})
    return {"schema_version": 1, "status": "candidate output frozen", "model_calls": 0,
            "network_calls": 0, "ranker": "unchanged SQLite FTS5 BM25", "cells": cells}


if __name__ == "__main__":
    data = build()
    if sys.argv[1:] == ["--preflight"]:
        print("BM25 PREFLIGHT PASS: all four Q0 rankings reproduce exactly")
    else:
        write_new(OUTPUT, data)
        print("BM25 PASS: froze four Q1 rankings")

