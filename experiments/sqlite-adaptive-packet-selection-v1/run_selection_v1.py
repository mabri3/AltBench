#!/usr/bin/env python3
"""Run four independent selection-only Luna calls over frozen public inputs."""

from __future__ import annotations

import hashlib
import json
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client

INPUTS = HERE / "selection-candidate-inputs-v1.json"
RESOLVED = HERE / "resolved-prompts-v1.json"
SCHEMA = HERE / "selection-schema-v1.json"
PACKETS = HERE / "selected-packets-v1.json"
TRACE = HERE / "model-trace-v1.json"
EVENTS = HERE / "model-events-v1.jsonl"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
EVENT_LOCK = threading.Lock()


class MalformedSelectionOutput(ValueError):
    pass


class SelectionValidationError(ValueError):
    pass


def read(path: Path) -> dict:
    return json.loads(path.read_text())


def digest_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def append_event(record: dict) -> None:
    line = json.dumps(record, ensure_ascii=False) + "\n"
    with EVENT_LOCK:
        with EVENTS.open("a", encoding="utf-8") as handle:
            handle.write(line)


def parse_output(raw: str) -> list[str]:
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise MalformedSelectionOutput(str(exc)) from exc
    if isinstance(value, dict) and isinstance(value.get("answer"), str):
        try:
            nested = json.loads(value["answer"])
        except json.JSONDecodeError as exc:
            raise MalformedSelectionOutput("answer wrapper did not contain JSON") from exc
        value = nested
    if not isinstance(value, dict) or set(value) != {"unit_ids"}:
        raise MalformedSelectionOutput("output must contain only unit_ids")
    ids = value["unit_ids"]
    if not isinstance(ids, list) or not ids or not all(isinstance(item, str) for item in ids):
        raise MalformedSelectionOutput("unit_ids must be a non-empty string list")
    return ids


def reconstruct(unit_ids: list[str], item: dict) -> dict:
    if len(unit_ids) != len(set(unit_ids)):
        raise SelectionValidationError("duplicate unit ID")
    by_id = {unit["unit_id"]: unit for unit in item["selectable_units"]}
    unknown = [unit_id for unit_id in unit_ids if unit_id not in by_id]
    if unknown:
        raise SelectionValidationError(f"unknown unit ID: {unknown[0]}")
    chosen = [by_id[unit_id] for unit_id in unit_ids]
    characters = sum(unit["characters"] for unit in chosen)
    if characters > 8000:
        raise SelectionValidationError(f"packet has {characters} characters; maximum is 8000")
    spans = []
    for unit in chosen:
        span = {key: unit[key] for key in ("source_id", "start", "end", "text", "text_sha256")}
        span["unit_ids"] = [unit["unit_id"]]
        if spans and spans[-1]["source_id"] == span["source_id"] and spans[-1]["end"] == span["start"]:
            spans[-1]["end"] = span["end"]
            spans[-1]["text"] += span["text"]
            spans[-1]["text_sha256"] = digest_text(spans[-1]["text"])
            spans[-1]["unit_ids"].append(unit["unit_id"])
        else:
            spans.append(span)
    return {
        "status": "valid_packet",
        "ordered_unit_ids": unit_ids,
        "packet_characters": characters,
        "unit_count": len(chosen),
        "span_count": len(spans),
        "spans": spans,
    }


def one_attempt(qid: str, attempt: int, item: dict, messages: list[dict], schema: dict) -> dict:
    started = time.monotonic()
    raw = ""
    parsed_ids = None
    packet = None
    error = None
    error_category = None
    metrics: dict[str, Any] = {}
    diagnostics: list[Any] = []
    call_started = time.monotonic()
    try:
        model = build_model_client(ModelChoice("chatgpt", "gpt-5.6-luna", "medium"))
        result = model.call(messages, schema=schema)
        raw = result.text or ""
        metrics = dict(result.metrics)
        diagnostics = list(result.diagnostics)
        if not raw.strip():
            raise MalformedSelectionOutput("empty model output")
        parsed_ids = parse_output(raw)
        packet = reconstruct(parsed_ids, item)
    except SelectionValidationError as exc:
        error = f"{type(exc).__name__}: {exc}"
        error_category = "invalid_selection"
    except (MalformedSelectionOutput, RuntimeError) as exc:
        error = f"{type(exc).__name__}: {exc}"
        error_category = "technical"
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"
        error_category = "technical"
    call = {
        "question_id": qid,
        "attempt": attempt,
        "call_number": 1,
        "provider": "chatgpt",
        "model": "gpt-5.6-luna",
        "effort": "medium",
        "messages": messages,
        "messages_sha256": digest_text(json.dumps(messages, sort_keys=True, ensure_ascii=False)),
        "raw_output": raw,
        "raw_output_sha256": digest_text(raw),
        "parsed_unit_ids": parsed_ids,
        "packet": packet,
        "metrics": metrics,
        "diagnostics": diagnostics,
        "error": error,
        "error_category": error_category,
        "latency_ms": round((time.monotonic() - call_started) * 1000, 3),
    }
    append_event(call)
    return {
        "question_id": qid,
        "attempt": attempt,
        "status": "valid_packet" if packet else "no_valid_packet",
        "technical_failure_observed": error_category == "technical",
        "packet": packet,
        "model_calls": 1,
        "session_latency_ms": round((time.monotonic() - started) * 1000, 3),
        "calls": [call],
    }


def main() -> None:
    for path in (PACKETS, TRACE, EVENTS):
        if path.exists():
            raise FileExistsError(f"output already exists: {path.name}")
    inputs = read(INPUTS)
    resolved_data = read(RESOLVED)
    schema = read(SCHEMA)
    items = {item["question_id"]: item for item in inputs["questions"]}
    prompts = {row["question_id"]: row["messages"] for row in resolved_data["prompts"]}
    primary = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(one_attempt, qid, 1, items[qid], prompts[qid], schema): qid for qid in ORDER}
        for future in as_completed(futures):
            primary.append(future.result())
    primary.sort(key=lambda row: ORDER.index(row["question_id"]))
    retries = []
    for session in primary:
        if session["status"] == "no_valid_packet" and session["technical_failure_observed"]:
            qid = session["question_id"]
            retries.append(one_attempt(qid, 2, items[qid], prompts[qid], schema))
    retry_by_qid = {row["question_id"]: row for row in retries}
    final = [session if session["status"] == "valid_packet" else retry_by_qid.get(session["question_id"], session) for session in primary]
    attempts = primary + retries
    PACKETS.write_text(json.dumps({
        "schema_version": 1,
        "status": "selection-only packets frozen",
        "sessions": [{key: value for key, value in session.items() if key != "calls"} for session in final],
    }, indent=2, ensure_ascii=False) + "\n")
    TRACE.write_text(json.dumps({
        "schema_version": 1,
        "status": "selection-only model trace frozen",
        "attempts": attempts,
    }, indent=2, ensure_ascii=False) + "\n")
    valid = sum(session["status"] == "valid_packet" for session in final)
    print(f"SELECTION RUN COMPLETE: {valid}/4 valid packets; {len(attempts)} model calls")
    if valid < 4:
        raise RuntimeError("one or more questions produced no valid selection packet")


if __name__ == "__main__":
    main()
