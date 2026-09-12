#!/usr/bin/env python3
"""Assemble baseline and treatment top tens without evaluator data."""

from __future__ import annotations

from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from comparison_common_v1 import load_pool, read_json, write_new  # noqa: E402


OUTPUT = HERE / "raw-results-v1.json"


def main() -> None:
    pool = load_pool()
    reranker = read_json(HERE / "reranker-output-v1.json")
    semantic = read_json(HERE / "semantic-output-v1.json")
    hybrid = read_json(HERE / "hybrid-output-v1.json")
    cells = []
    for index, base in enumerate(pool["cells"]):
        cells.append({"question_id": base["question_id"], "arm": "C0-bm25",
                      "candidates": base["candidates"][:10]})
        for source in (reranker, semantic, hybrid):
            cell = source["cells"][index]
            if cell["question_id"] != base["question_id"]:
                raise ValueError("question order differs")
            cells.append({"question_id": base["question_id"], "arm": cell["arm"],
                          "candidates": cell["candidates"][:10]})
    write_new(OUTPUT, {"schema_version": 1, "status": "candidate outputs frozen",
                       "cell_count": len(cells), "model_api_calls": 0,
                       "network_calls_during_scoring": 0, "cells": cells})
    print("MERGE PASS: froze 16 comparison cells")


if __name__ == "__main__":
    main()
