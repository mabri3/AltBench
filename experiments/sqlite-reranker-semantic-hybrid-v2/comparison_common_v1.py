"""Candidate-only shared inputs for the retrieval comparison."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
POOL_PATH = ROOT / "experiments/sqlite-bm25-rank-depth-v1/raw-results-v1.json"
PARITY_PATH = ROOT / "experiments/sqlite-bm25-rank-depth-v1/top10-parity-v1.json"
QUESTION_ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def candidate_key(item: dict[str, Any]) -> tuple[str, int, int]:
    return item["source_id"], item["start"], item["end"]


def text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_pool() -> dict[str, Any]:
    parity = read_json(PARITY_PATH)
    if parity.get("status") != "pass" or not all(row["exact_match"] for row in parity["rows"]):
        raise ValueError("stored BM25 top-ten parity is not valid")
    pool = read_json(POOL_PATH)
    cells = pool.get("cells", [])
    if [cell["question_id"] for cell in cells] != list(QUESTION_ORDER):
        raise ValueError("shared pool must contain four ordered questions")
    if sum(len(cell["candidates"]) for cell in cells) != 444:
        raise ValueError("shared pool must contain 444 candidates")
    for cell in cells:
        candidates = cell["candidates"]
        keys = [candidate_key(item) for item in candidates]
        if len(candidates) != cell["chunks_indexed"] or len(keys) != len(set(keys)):
            raise ValueError("shared pool is incomplete or duplicated")
        for rank, item in enumerate(candidates, 1):
            if item["rank"] != rank or item["text_sha256"] != text_hash(item["text"]):
                raise ValueError("shared candidate order or text hash failed")
    return pool


def write_new(path: Path, value: Any) -> None:
    if path.exists():
        raise FileExistsError(f"output already exists: {path.name}")
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
