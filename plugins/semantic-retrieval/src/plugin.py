from __future__ import annotations

import json
import math
from pathlib import Path
import sys
from typing import Any, Iterable

from fastembed import TextEmbedding


PROTOCOL_VERSION = 1
MODEL_NAME = "BAAI/bge-small-en-v1.5"
DEFAULT_MAX_RESULTS = 8
DEFAULT_CHUNK_CHARS = 900
DEFAULT_MAX_CHUNKS = 256
MAX_RESULTS_LIMIT = 20
MIN_CHUNK_CHARS = 200
MAX_CHUNK_CHARS = 4_000
MAX_CHUNKS_LIMIT = 512


def _bounded_int(
    settings: dict[str, Any], name: str, default: int, minimum: int, maximum: int
) -> int:
    value = settings.get(name, default)
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an integer from {minimum} to {maximum}")
    try:
        result = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be an integer from {minimum} to {maximum}") from exc
    if result < minimum or result > maximum:
        raise ValueError(f"{name} must be an integer from {minimum} to {maximum}")
    return result


def _chunks(text: str, chunk_chars: int) -> Iterable[tuple[int, int]]:
    """Yield deterministic, overlapping character slices without rewriting source text."""
    if not text:
        return
    overlap = min(150, chunk_chars // 5)
    start = 0
    while start < len(text):
        hard_end = min(len(text), start + chunk_chars)
        end = hard_end
        if hard_end < len(text):
            floor = start + (chunk_chars * 3 // 4)
            break_at = max(text.rfind("\n", floor, hard_end), text.rfind(" ", floor, hard_end))
            if break_at > start:
                end = break_at + 1
        if end > start:
            yield start, end
        if end >= len(text):
            break
        start = max(start + 1, end - overlap)


def _cosine(left: list[float], right: list[float]) -> float:
    numerator = sum(a * b for a, b in zip(left, right, strict=True))
    left_norm = math.sqrt(sum(value * value for value in left))
    right_norm = math.sqrt(sum(value * value for value in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return float(numerator / (left_norm * right_norm))


def retrieve(payload: dict[str, Any], settings: dict[str, Any]) -> dict[str, Any]:
    query = payload.get("query")
    sources = payload.get("sources")
    if not isinstance(query, str) or not isinstance(sources, list):
        raise ValueError("retrieve needs a text query and a sources list")
    max_results = _bounded_int(settings, "max_results", DEFAULT_MAX_RESULTS, 1, MAX_RESULTS_LIMIT)
    chunk_chars = _bounded_int(
        settings, "chunk_chars", DEFAULT_CHUNK_CHARS, MIN_CHUNK_CHARS, MAX_CHUNK_CHARS
    )
    max_chunks = _bounded_int(settings, "max_chunks", DEFAULT_MAX_CHUNKS, 1, MAX_CHUNKS_LIMIT)

    source_chunks: list[list[tuple[int, int, str, int, str]]] = []
    for source_index, source in enumerate(sources):
        if not isinstance(source, dict) or not isinstance(source.get("id"), str) or not isinstance(source.get("text"), str):
            raise ValueError("each source needs text id and text fields")
        text = source["text"]
        source_chunks.append([
            (source_index, start, source["id"], end, text[start:end])
            for start, end in _chunks(text, chunk_chars)
        ])
    chunks: list[tuple[int, int, str, int, str]] = []
    round_index = 0
    while len(chunks) < max_chunks:
        added = False
        for chunks_for_source in source_chunks:
            if round_index < len(chunks_for_source):
                chunks.append(chunks_for_source[round_index])
                added = True
                if len(chunks) >= max_chunks:
                    break
        if not added:
            break
        round_index += 1
    if not query.strip() or not chunks:
        return {"candidates": [], "model": MODEL_NAME, "chunks_scored": 0}

    cache_dir = Path(__file__).resolve().parent.parent / ".venv" / "model-cache"
    model = TextEmbedding(model_name=MODEL_NAME, cache_dir=str(cache_dir), threads=1)
    query_vector = list(next(model.query_embed(query)))
    passage_vectors = model.passage_embed([item[4] for item in chunks], batch_size=32)
    ranked: list[tuple[float, int, int, str, int, str]] = []
    for chunk, vector in zip(chunks, passage_vectors, strict=True):
        source_index, start, source_id, end, text = chunk
        score = _cosine(query_vector, list(vector))
        ranked.append((score, source_index, start, source_id, end, text))
    ranked.sort(key=lambda item: (-item[0], item[1], item[2]))

    candidates = [
        {
            "source_id": source_id,
            "start": start,
            "end": end,
            "text": text,
            "score": round(score, 8),
        }
        for score, _source_index, start, source_id, end, text in ranked[:max_results]
    ]
    return {"candidates": candidates, "model": MODEL_NAME, "chunks_scored": len(chunks)}


def respond(request: dict[str, Any]) -> dict[str, Any]:
    request_id = request.get("id")
    if request.get("protocol_version") != PROTOCOL_VERSION:
        raise ValueError("unsupported protocol version")
    if request.get("operation") != "retrieve":
        raise ValueError("unsupported operation")
    settings = request.get("settings", {})
    payload = request.get("payload", {})
    if not isinstance(settings, dict) or not isinstance(payload, dict):
        raise ValueError("settings and payload must be objects")
    return {
        "protocol_version": PROTOCOL_VERSION,
        "id": request_id,
        "ok": True,
        "result": retrieve(payload, settings),
        "metrics": {"tokens": 0, "cost": 0},
    }


def main() -> None:
    try:
        request = json.loads(sys.stdin.readline())
        if not isinstance(request, dict):
            raise ValueError("request must be a JSON object")
        response = respond(request)
    except Exception as exc:
        request_id = request.get("id") if isinstance(locals().get("request"), dict) else None
        response = {
            "protocol_version": PROTOCOL_VERSION,
            "id": request_id,
            "ok": False,
            "error": f"{type(exc).__name__}: {exc}",
        }
    print(json.dumps(response, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
