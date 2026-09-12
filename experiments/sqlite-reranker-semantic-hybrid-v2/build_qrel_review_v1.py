#!/usr/bin/env python3
"""Build full reviewer-side qrel and provenance detail without changing scores."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import analyze_comparison_v1 as analyzer  # noqa: E402


OUTPUT = HERE / "qrel-review-v1.json"
POOL = ROOT / "experiments/sqlite-bm25-rank-depth-v1/raw-results-v1.json"


def main() -> None:
    if OUTPUT.exists():
        raise FileExistsError("qrel-review-v1.json already exists")
    raw = analyzer.read_json(analyzer.RAW)
    qrels = analyzer.read_json(analyzer.QRELS)["questions"]
    pool = analyzer.read_json(POOL)
    by_question = {
        cell["question_id"]: {
            (item["source_id"], item["start"], item["end"]): item
            for item in cell["candidates"]
        }
        for cell in pool["cells"]
    }
    cells = []
    all_provenance_valid = True
    for cell in raw["cells"]:
        candidates = cell["candidates"]
        keys = []
        provenance_valid = True
        for item in candidates:
            key = (item["source_id"], item["start"], item["end"])
            keys.append(key)
            base = by_question[cell["question_id"]].get(key)
            valid = (
                base is not None
                and item["text"] == base["text"]
                and item["text_sha256"] == base["text_sha256"]
                and item["text_sha256"]
                == hashlib.sha256(item["text"].encode("utf-8")).hexdigest()
            )
            provenance_valid = provenance_valid and valid
        provenance_valid = provenance_valid and len(keys) == len(set(keys)) == 10
        all_provenance_valid = all_provenance_valid and provenance_valid
        budgeted = analyzer.budgeted_candidates(candidates)
        details = []
        for qrel in qrels[cell["question_id"]]:
            at10 = analyzer.coverage(qrel, candidates)
            at8k = analyzer.coverage(qrel, budgeted)
            details.append({
                "qrel_id": qrel["id"],
                "coverage_at_10": round(at10, 6),
                "recovered_at_10": at10 >= 0.8,
                "coverage_at_8000_chars": round(at8k, 6),
                "recovered_at_8000_chars": at8k >= 0.8,
                "named_split_unit": qrel["id"] in analyzer.NAMED_SPLIT,
            })
        cells.append({
            "question_id": cell["question_id"],
            "arm": cell["arm"],
            "candidate_provenance_valid": provenance_valid,
            "recall_at_10": round(sum(row["recovered_at_10"] for row in details) / len(details), 6),
            "recall_at_8000_chars": round(sum(row["recovered_at_8000_chars"] for row in details) / len(details), 6),
            "qrel_details": details,
        })
    record = {
        "schema_version": 1,
        "status": "complete reviewer detail",
        "cell_count": len(cells),
        "qrel_cell_evaluations": sum(len(cell["qrel_details"]) for cell in cells),
        "all_candidate_provenance_valid": all_provenance_valid,
        "cells": cells,
    }
    if len(cells) != 16 or record["qrel_cell_evaluations"] != 188 or not all_provenance_valid:
        raise ValueError("review detail validation failed")
    OUTPUT.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("QREL REVIEW PASS: 16 cells, 188 qrel evaluations, exact provenance")


if __name__ == "__main__":
    main()
