#!/usr/bin/env python3
"""Preflight and execute the frozen no-model retrieval schedule."""

from __future__ import annotations

import argparse
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
from time import perf_counter
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

# The required direct command uses macOS Python 3.9. The already-installed
# compatibility module supplies the Python 3.11 stdlib name expected by the
# unchanged AltBench host. No dependency is installed or added by this probe.
try:
    import tomllib as _tomllib  # noqa: F401
except ModuleNotFoundError:
    import tomli as _tomllib

    sys.modules["tomllib"] = _tomllib

from altbench.contracts import SourceRecord  # noqa: E402
from altbench.memory import _lexical_candidates  # noqa: E402
from altbench.plugins import PluginCatalog, resolve_plugins, retrieval_candidates  # noqa: E402


PLUGIN_ID = "sqlite-law-retrieval"
PLUGIN_REFERENCE = f"plugin:{PLUGIN_ID}"
PLUGIN_SETTINGS = {"max_results": 10, "max_chunk_chars": 1_800}
HARNESS_SHA256 = "5b367e02a2bbaaf1fbb17f704410f6545c18ed82d37e2b70921912a21b31c623"
RAW_PATH = EXPERIMENT / "raw-results-v1.json"
TRACE_PATH = EXPERIMENT / "host-trace-v1.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(name: str) -> Any:
    return json.loads((EXPERIMENT / name).read_text(encoding="utf-8"))


def load_sources() -> tuple[list[SourceRecord], dict[str, str]]:
    manifest = read_json("sources-v1.json")
    records: list[SourceRecord] = []
    laws: dict[str, str] = {}
    for item in manifest["sources"]:
        path = ROOT / item["path"]
        text = path.read_text(encoding="utf-8")
        if sha256(path) != item["sha256"]:
            raise ValueError(f"source hash changed: {item['id']}")
        if len(text) != item["characters"] or len(text.split()) != item["words"]:
            raise ValueError(f"source size changed: {item['id']}")
        records.append(
            SourceRecord(
                id=item["id"],
                kind="local_text",
                name=Path(item["path"]).name,
                origin=item["path"],
                final_url=None,
                text=text,
                sha256=item["sha256"],
                loaded_at="2026-08-24T00:00:00Z",
            )
        )
        laws[item["id"]] = item["law"]
    if len(records) != 13 or [record.id for record in records] != [f"FULL{i:02d}" for i in range(1, 14)]:
        raise ValueError("source manifest must contain ordered FULL01 through FULL13")
    return records, laws


def verify_freeze() -> dict[str, Any]:
    freeze = read_json("freeze-manifest-v1.json")
    if freeze.get("status") not in {"frozen; not run", "complete"}:
        raise ValueError("freeze status is not executable")
    for relative, expected in freeze.get("frozen_files", {}).items():
        path = ROOT / relative
        if not path.is_file() or sha256(path) != expected:
            raise ValueError(f"frozen file mismatch: {relative}")
    if sha256(ROOT / "config/harness.toml") != HARNESS_SHA256:
        raise ValueError("starter Harness changed")
    records, _laws = load_sources()
    historical = json.loads(
        (ROOT / "experiments/jit-luna-four-question-full-clean-context-v1/freeze-manifest-v1.json").read_text(encoding="utf-8")
    )
    questions = read_json("questions-v1.json")
    if any(questions[qid] != historical["questions"][qid] for qid in questions):
        raise ValueError("question copy differs from the historical freeze")
    schedule = read_json("schedule-v1.json")
    if len(schedule["question_order"]) * len(schedule["arms"]) != 12:
        raise ValueError("schedule does not contain 12 cells")
    routes = read_json("routes-v1.json")
    if set(routes) != set(schedule["question_order"]):
        raise ValueError("known-law route map does not match the schedule")
    catalog = PluginCatalog(ROOT / "plugins")
    plugin = catalog.discover().get(PLUGIN_ID)
    if plugin is None or not plugin.ready or plugin.version != "0.1.0" or plugin.slot != "retriever":
        raise ValueError("frozen SQLite retriever is unavailable")
    resolved = resolve_plugins(
        catalog,
        stage_refs=(),
        source_refs=(),
        transport_refs=(),
        retriever_refs=(PLUGIN_REFERENCE,),
        reranker_ref=None,
        configured_settings={PLUGIN_ID: PLUGIN_SETTINGS},
    )
    if len(resolved.retrievers) != 1:
        raise ValueError("SQLite retriever did not resolve through the host")
    if len(records) != 13:
        raise ValueError("source count changed")
    return freeze


def validate_candidate(candidate: dict[str, Any], by_id: dict[str, SourceRecord]) -> None:
    source = by_id.get(candidate.get("source_id"))
    if source is None:
        raise ValueError("candidate has unknown source")
    start, end = candidate.get("start"), candidate.get("end")
    if not isinstance(start, int) or not isinstance(end, int) or not 0 <= start < end <= len(source.text):
        raise ValueError("candidate has invalid offsets")
    if candidate.get("text") != source.text[start:end]:
        raise ValueError("candidate text differs from the frozen source")


def check_outputs() -> str:
    freeze = verify_freeze()
    if RAW_PATH.exists() != TRACE_PATH.exists():
        raise ValueError("raw result and host trace must appear together")
    if not RAW_PATH.exists():
        if freeze["status"] != "frozen; not run":
            raise ValueError("not-run outputs require frozen; not run status")
        return "CHECK PASS: frozen; not run"
    raw = json.loads(RAW_PATH.read_text(encoding="utf-8"))
    trace = json.loads(TRACE_PATH.read_text(encoding="utf-8"))
    if raw.get("status") != "raw outputs frozen" or len(raw.get("cells", [])) != 12:
        raise ValueError("raw output set is incomplete")
    keys = {(cell["question_id"], cell["arm"]) for cell in raw["cells"]}
    if len(keys) != 12:
        raise ValueError("raw output cells are duplicated")
    records, _laws = load_sources()
    by_id = {record.id: record for record in records}
    for cell in raw["cells"]:
        for candidate in cell["candidates"]:
            validate_candidate(candidate, by_id)
    if not isinstance(trace.get("events"), list) or not trace["events"]:
        raise ValueError("host trace is empty")
    return "CHECK PASS: 12 raw result sets and provenance valid"


def execute() -> None:
    verify_freeze()
    if RAW_PATH.exists() or TRACE_PATH.exists():
        raise FileExistsError("raw outputs already exist; frozen results will not be overwritten")
    questions = read_json("questions-v1.json")
    schedule = read_json("schedule-v1.json")
    routes = read_json("routes-v1.json")
    records, laws = load_sources()
    cells: list[dict[str, Any]] = []
    trace: list[dict[str, Any]] = []

    for question_id in schedule["question_order"]:
        query = questions[question_id]["question"]
        for arm in schedule["arms"]:
            selected = records
            settings: dict[str, Any] = {"max_results": 10}
            started = perf_counter()
            event_start = len(trace)
            if arm == "L0-current-lexical-global":
                candidates = _lexical_candidates(query, tuple(records), max_results=10)
                trace.append(
                    {
                        "type": "builtin_retrieval",
                        "question_id": question_id,
                        "arm": arm,
                        "retriever": "builtin:lexical",
                        "source_ids": [record.id for record in records],
                        "max_results": 10,
                    }
                )
                plugin_latency_ms = None
                chunks_indexed = None
            else:
                if arm == "S1-sqlite-plugin-known-law":
                    allowed_laws = set(routes[question_id])
                    selected = [record for record in records if laws[record.id] in allowed_laws]
                settings = dict(PLUGIN_SETTINGS)
                resolved = resolve_plugins(
                    PluginCatalog(ROOT / "plugins"),
                    stage_refs=(),
                    source_refs=(),
                    transport_refs=(),
                    retriever_refs=(PLUGIN_REFERENCE,),
                    reranker_ref=None,
                    configured_settings={PLUGIN_ID: settings},
                    trace=trace,
                )
                candidates = retrieval_candidates(resolved.retrievers[0], query, selected)
                operation = next(
                    event for event in reversed(trace[event_start:])
                    if event.get("type") == "plugin_operation"
                )
                result = operation["response"]["result"]
                chunks_indexed = result.get("chunks_indexed")
                plugin_latency_ms = operation.get("latency_ms")
            elapsed_ms = round((perf_counter() - started) * 1_000, 3)
            serialized = [candidate.as_dict() for candidate in candidates]
            by_id = {record.id: record for record in selected}
            for candidate in serialized:
                validate_candidate(candidate, by_id)
                candidate["text_sha256"] = hashlib.sha256(candidate["text"].encode("utf-8")).hexdigest()
            cells.append(
                {
                    "cell_id": f"{question_id}::{arm}",
                    "question_id": question_id,
                    "arm": arm,
                    "query": query,
                    "settings": settings,
                    "source_ids": [record.id for record in selected],
                    "candidates": serialized,
                    "returned_characters": sum(len(candidate["text"]) for candidate in serialized),
                    "elapsed_ms": elapsed_ms,
                    "plugin_process_latency_ms": plugin_latency_ms,
                    "chunks_indexed": chunks_indexed,
                    "trace_event_start": event_start,
                    "trace_event_end": len(trace),
                }
            )

    raw = {
        "schema_version": 1,
        "experiment_id": "sqlite-law-level-retrieval-v1",
        "status": "raw outputs frozen",
        "completed_at": datetime.now(timezone.utc).isoformat(),
        "cells": cells,
    }
    trace_record = {
        "schema_version": 1,
        "experiment_id": "sqlite-law-level-retrieval-v1",
        "status": "host trace frozen",
        "events": trace,
    }
    RAW_PATH.write_text(json.dumps(raw, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    TRACE_PATH.write_text(json.dumps(trace_record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"RUN PASS: wrote {len(cells)} raw result sets and {len(trace)} host trace events")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        print(check_outputs())
    else:
        execute()


if __name__ == "__main__":
    main()
