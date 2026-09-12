#!/usr/bin/env python3
"""Merge stored controls and frozen Q1 outputs without evaluator access."""

from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from candidate_common_v1 import load_controls, read_json, write_new

OUTPUT = HERE / "raw-results-v1.json"


def main():
    pool, r0, s0 = load_controls()
    b1 = read_json(HERE / "bm25-q1-output-v1.json")
    r1 = read_json(HERE / "reranker-q1-output-v1.json")
    s1 = read_json(HERE / "semantic-q1-output-v1.json")
    by_source = {
        "B0": pool["cells"], "B1": b1["cells"], "R0": r0["cells"],
        "R1": r1["cells"], "S0": s0["cells"], "S1": s1["cells"]
    }
    cells = []
    for arm, source_cells in by_source.items():
        for cell in source_cells:
            candidates = cell["candidates"][:10]
            cells.append({"cell_id": f"{cell['question_id']}::{arm}", "question_id": cell["question_id"],
                          "arm": arm, "query": cell["query"], "candidate_count": len(candidates),
                          "candidates": candidates})
    write_new(OUTPUT, {"schema_version": 1, "status": "all candidate outputs frozen",
              "cell_count": len(cells), "model_api_calls": 0, "network_calls": 0,
              "legal_answer_calls": 0, "judge_calls": 0, "cells": cells})
    print(f"MERGE PASS: froze {len(cells)} question-arm cells")


if __name__ == "__main__": main()
