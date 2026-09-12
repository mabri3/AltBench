#!/usr/bin/env python3
"""Run four matched Sol High selection calls over exact frozen prior inputs."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-adaptive-packet-selection-v1"
sys.path.insert(0, str(ROOT / "src"))

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client

INPUTS = PRIOR / "selection-candidate-inputs-v1.json"
RESOLVED = PRIOR / "resolved-prompts-v1.json"
SCHEMA = PRIOR / "selection-schema-v1.json"
PACKETS = HERE / "selected-packets-v1.json"
TRACE = HERE / "model-trace-v1.json"
EVENTS = HERE / "model-events-v1.jsonl"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
CHOICE = ModelChoice("chatgpt", "gpt-5.6-sol", "high")
EVENT_LOCK = threading.Lock()


def load_prior_runner():
    path = PRIOR / "run_selection_v1.py"
    spec = importlib.util.spec_from_file_location("prior_packet_runner", path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


PRIOR_RUNNER = load_prior_runner()
MalformedSelectionOutput = PRIOR_RUNNER.MalformedSelectionOutput
SelectionValidationError = PRIOR_RUNNER.SelectionValidationError
parse_output = PRIOR_RUNNER.parse_output
reconstruct = PRIOR_RUNNER.reconstruct


def read(path: Path) -> dict:
    return json.loads(path.read_text())


def digest_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def append_event(record: dict) -> None:
    with EVENT_LOCK:
        with EVENTS.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")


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
        result = build_model_client(CHOICE).call(messages, schema=schema)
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
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"
        error_category = "technical"
    call = {
        "question_id": qid,
        "attempt": attempt,
        "call_number": 1,
        "provider": CHOICE.provider,
        "model": CHOICE.model,
        "effort": CHOICE.effort,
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
    inputs, resolved, schema = read(INPUTS), read(RESOLVED), read(SCHEMA)
    items = {row["question_id"]: row for row in inputs["questions"]}
    prompts = {row["question_id"]: row["messages"] for row in resolved["prompts"]}
    primary = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(one_attempt, qid, 1, items[qid], prompts[qid], schema): qid for qid in ORDER}
        for future in as_completed(futures):
            primary.append(future.result())
    primary.sort(key=lambda row: ORDER.index(row["question_id"]))
    retries = []
    for session in primary:
        if session["status"] == "no_valid_packet" and session["technical_failure_observed"]:
            qid = session["question_id"]
            retries.append(one_attempt(qid, 2, items[qid], prompts[qid], schema))
    retry_by_qid = {row["question_id"]: row for row in retries}
    final = [row if row["status"] == "valid_packet" else retry_by_qid.get(row["question_id"], row) for row in primary]
    attempts = primary + retries
    PACKETS.write_text(json.dumps({"schema_version": 1, "status": "H1 packets frozen before evaluator access", "sessions": [{k: v for k, v in row.items() if k != "calls"} for row in final]}, indent=2, ensure_ascii=False) + "\n")
    TRACE.write_text(json.dumps({"schema_version": 1, "status": "H1 model trace frozen", "attempts": attempts}, indent=2, ensure_ascii=False) + "\n")
    valid = sum(row["status"] == "valid_packet" for row in final)
    print(f"SELECTION RUN COMPLETE: {valid}/4 valid packets; {len(attempts)} model calls")
    if valid != 4:
        raise RuntimeError("one or more questions produced no valid selection packet")


if __name__ == "__main__":
    main()
