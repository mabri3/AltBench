"""Candidate-only controls for the issue-focused query experiment."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
POOL = ROOT / "experiments/sqlite-bm25-rank-depth-v1/raw-results-v1.json"
PARITY = ROOT / "experiments/sqlite-bm25-rank-depth-v1/top10-parity-v1.json"
R0 = ROOT / "experiments/sqlite-reranker-semantic-hybrid-v2/reranker-output-v1.json"
S0 = ROOT / "experiments/sqlite-reranker-semantic-hybrid-v2/semantic-output-v1.json"
QUERIES = HERE / "queries-v1.json"
QUESTION_ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
EXPECTED_HASHES = {
    POOL: "51f1899afda0cdfe33b2bbebed2eee583553203315febcde461bc7da3065bf9c",
    PARITY: "0ff1a03c02b5f35729659fd8da0dd51b853da29cef1cf06406e08088975a214d",
    R0: "8147e4379587ced8d3ffc483b10adcf98c160393522957f85c3d351e54b9dbf5",
    S0: "a824df77bf925c706675937914e008fadae9c98d0f3f2b40fb6e337a14cf0572",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_new(path: Path, value: Any) -> None:
    if path.exists():
        raise FileExistsError(f"output already exists: {path.name}")
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def key(item: dict[str, Any]) -> tuple[str, int, int]:
    return item["source_id"], item["start"], item["end"]


def load_queries() -> dict[str, dict[str, Any]]:
    data = read_json(QUERIES)
    if data.get("status") != "frozen" or data.get("private_evaluator_material_opened_before_freeze") is not False:
        raise ValueError("queries are not validly frozen")
    queries = {row["question_id"]: row for row in data["queries"]}
    if tuple(queries) != QUESTION_ORDER:
        raise ValueError("query order changed")
    for row in queries.values():
        if row["review"] != "pass" or len(row["q1"].split()) > 45:
            raise ValueError("query construction boundary failed")
    return queries


def load_controls() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    for path, expected in EXPECTED_HASHES.items():
        if sha256(path) != expected:
            raise ValueError(f"stored control hash changed: {path}")
    parity = read_json(PARITY)
    if parity.get("status") != "pass" or not all(row["exact_match"] for row in parity["rows"]):
        raise ValueError("stored BM25 parity failed")
    pool, r0, s0 = read_json(POOL), read_json(R0), read_json(S0)
    if [cell["question_id"] for cell in pool["cells"]] != list(QUESTION_ORDER):
        raise ValueError("BM25 pool question order changed")
    if sum(len(cell["candidates"]) for cell in pool["cells"]) != 444:
        raise ValueError("semantic pool is not the frozen 444 candidates")
    expected_depths = dict(zip(QUESTION_ORDER, (128, 128, 57, 79)))
    for cell in pool["cells"]:
        if min(128, len(cell["candidates"])) != expected_depths[cell["question_id"]]:
            raise ValueError("frozen reranker pool depth changed")
        seen = set()
        for rank, item in enumerate(cell["candidates"], 1):
            if item["rank"] != rank or item["text_sha256"] != text_hash(item["text"]) or key(item) in seen:
                raise ValueError("candidate provenance failed")
            seen.add(key(item))
    return pool, r0, s0
