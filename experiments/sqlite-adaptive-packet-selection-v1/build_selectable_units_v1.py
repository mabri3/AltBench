#!/usr/bin/env python3
"""Build exact selectable units without access to private evaluator data."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-adaptive-multi-query-v1"
INPUTS = PRIOR / "candidate-inputs-v1.json"
TRACE = PRIOR / "model-trace-v1.json"
SOURCE_MANIFEST = ROOT / "experiments/sqlite-law-level-retrieval-v1/sources-v1.json"
OUTPUT = HERE / "selectable-units-v1.json"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")


def read(path: Path) -> dict:
    return json.loads(path.read_text())


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


def load_sources() -> tuple[dict[str, str], dict[str, dict]]:
    entries = read(SOURCE_MANIFEST)["sources"]
    texts: dict[str, str] = {}
    metadata: dict[str, dict] = {}
    for entry in entries:
        data = (ROOT / entry["path"]).read_bytes()
        if sha256_bytes(data) != entry["sha256"]:
            raise ValueError(f"source hash mismatch: {entry['id']}")
        texts[entry["id"]] = data.decode("utf-8")
        metadata[entry["id"]] = entry
    return texts, metadata


def add_span(spans: list[dict], sources: dict[str, str], allowed: set[str], *,
             source_id: str, start: int, end: int, text: str, text_sha256: str,
             origin_ref: str, origin_kind: str) -> None:
    if source_id not in allowed or source_id not in sources:
        raise ValueError(f"disallowed source in {origin_ref}: {source_id}")
    if isinstance(start, bool) or isinstance(end, bool) or not isinstance(start, int) or not isinstance(end, int):
        raise ValueError(f"invalid offset type in {origin_ref}")
    if start < 0 or end <= start or end > len(sources[source_id]):
        raise ValueError(f"invalid offsets in {origin_ref}")
    exact = sources[source_id][start:end]
    if exact != text or sha256_text(exact) != text_sha256:
        raise ValueError(f"text or hash mismatch in {origin_ref}")
    spans.append({"source_id": source_id, "start": start, "end": end,
                  "origin_ref": origin_ref, "origin_kind": origin_kind})


def question_spans(qid: str, item: dict, attempts: list[dict], sources: dict[str, str]) -> list[dict]:
    spans: list[dict] = []
    allowed = set(item["allowed_source_ids"])
    for index, span in enumerate(item["control"]["selections"], 1):
        add_span(spans, sources, allowed, **span,
                 origin_ref=f"B0:{index}", origin_kind="stored_b0_packet")
    matching = [attempt for attempt in attempts if attempt["question_id"] == qid]
    for attempt in matching:
        for call in attempt["calls"]:
            number = call["call_number"]
            result = call.get("tool_result") or {}
            if result.get("operation") == "search_sources":
                for operation_index, operation in enumerate(result.get("results", []), 1):
                    if not operation.get("ok"):
                        continue
                    for hit_index, hit in enumerate(operation.get("results", []), 1):
                        add_span(spans, sources, allowed, source_id=hit["source_id"],
                                 start=hit["start"], end=hit["end"], text=hit["text"],
                                 text_sha256=hit["text_sha256"],
                                 origin_ref=f"attempt:{attempt['attempt']}:call:{number}:search:{operation_index}:hit:{hit_index}",
                                 origin_kind="adaptive_bm25_result")
            elif result.get("operation") == "read_source":
                for read_index, read_result in enumerate(result.get("results", []), 1):
                    if not read_result.get("ok"):
                        continue
                    add_span(spans, sources, allowed, source_id=read_result["source_id"],
                             start=read_result["start"], end=read_result["end"], text=read_result["text"],
                             text_sha256=read_result["text_sha256"],
                             origin_ref=f"attempt:{attempt['attempt']}:call:{number}:read:{read_index}",
                             origin_kind="accepted_adaptive_read")
    return spans


def atomic_units(qid: str, spans: list[dict], sources: dict[str, str]) -> list[dict]:
    units: list[dict] = []
    source_ids = sorted({span["source_id"] for span in spans})
    for source_id in source_ids:
        source_spans = [span for span in spans if span["source_id"] == source_id]
        boundaries = sorted({point for span in source_spans for point in (span["start"], span["end"])})
        for start, end in zip(boundaries, boundaries[1:], strict=False):
            origins = [span for span in source_spans if span["start"] <= start and end <= span["end"]]
            if not origins:
                continue
            text = sources[source_id][start:end]
            units.append({
                "unit_id": "",
                "source_id": source_id,
                "start": start,
                "end": end,
                "characters": end - start,
                "text": text,
                "text_sha256": sha256_text(text),
                "origin_kinds": sorted({origin["origin_kind"] for origin in origins}),
                "origin_refs": sorted({origin["origin_ref"] for origin in origins}),
            })
    units.sort(key=lambda unit: (unit["source_id"], unit["start"], unit["end"]))
    for index, unit in enumerate(units, 1):
        unit["unit_id"] = f"{qid}-U{index:03d}"
    return units


def main() -> None:
    if OUTPUT.exists():
        raise FileExistsError(f"output already exists: {OUTPUT.name}")
    inputs = read(INPUTS)
    trace = read(TRACE)
    sources, metadata = load_sources()
    questions = []
    for qid in ORDER:
        item = inputs["questions"][qid]
        spans = question_spans(qid, item, trace["attempts"], sources)
        units = atomic_units(qid, spans, sources)
        source_index = []
        for entry in item["source_index"]:
            source_entry = metadata[entry["source_id"]]
            if entry["source_sha256"] != source_entry["sha256"]:
                raise ValueError(f"source metadata mismatch: {entry['source_id']}")
            source_index.append(entry)
        questions.append({
            "question_id": qid,
            "question": item["question"],
            "allowed_source_ids": item["allowed_source_ids"],
            "source_index": source_index,
            "raw_input_span_count": len(spans),
            "selectable_unit_count": len(units),
            "selectable_source_characters": sum(unit["characters"] for unit in units),
            "units": units,
        })
    output = {
        "schema_version": 1,
        "status": "frozen qrel-blind selectable units",
        "construction": "non-overlapping exact atoms formed only from stored B0 spans, adaptive BM25 results, and accepted adaptive reads",
        "source_manifest_sha256": sha256_bytes(SOURCE_MANIFEST.read_bytes()),
        "candidate_inputs_sha256": sha256_bytes(INPUTS.read_bytes()),
        "adaptive_trace_sha256": sha256_bytes(TRACE.read_bytes()),
        "questions": questions,
    }
    OUTPUT.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print("SELECTABLE UNIT BUILD PASS:", ", ".join(f"{q['question_id']}={q['selectable_unit_count']}" for q in questions))


if __name__ == "__main__":
    main()
