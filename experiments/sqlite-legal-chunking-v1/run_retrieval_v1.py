#!/usr/bin/env python3
"""Preflight and run the frozen no-model legal-chunking schedule."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
from time import perf_counter
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-law-level-retrieval-v1"
sys.path.insert(0, str(ROOT / "src"))

try:
    import tomllib as _tomllib  # noqa: F401
except ModuleNotFoundError:
    import tomli as _tomllib

    sys.modules["tomllib"] = _tomllib

from altbench.contracts import SourceRecord  # noqa: E402
from altbench.plugins import (  # noqa: E402
    PluginCatalog,
    resolve_plugins,
    retrieval_candidates,
)


PLUGIN_ID = "sqlite-legal-chunking"
PLUGIN_REFERENCE = f"plugin:{PLUGIN_ID}"
SHARED_SETTINGS = {"max_results": 10, "max_chunk_chars": 1_800}
HARNESS_SHA256 = "5b367e02a2bbaaf1fbb17f704410f6545c18ed82d37e2b70921912a21b31c623"
ORIGINAL_PLUGIN_SHA256 = "ac33b0ef7e3147a1c5d1c3b5787d542f261c603a9511ec20843493dc52da7e82"
PARITY_PATH = EXPERIMENT / "preflight-control-parity-v2.json"
RAW_PATH = EXPERIMENT / "raw-results-v1.json"
TRACE_PATH = EXPERIMENT / "host-trace-v1.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def prior_json(name: str) -> Any:
    return read_json(PRIOR / name)


def load_sources() -> tuple[list[SourceRecord], dict[str, str]]:
    manifest = prior_json("sources-v1.json")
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
    if [record.id for record in records] != [f"FULL{i:02d}" for i in range(1, 14)]:
        raise ValueError("source order must be FULL01 through FULL13")
    return records, laws


def verify_inherited_inputs() -> None:
    manifest = read_json(EXPERIMENT / "freeze-manifest-v1.json")
    for relative, expected in manifest["inherited_inputs"].items():
        path = ROOT / relative
        if not path.is_file() or sha256(path) != expected:
            raise ValueError(f"inherited input changed: {relative}")
    if sha256(ROOT / "config/harness.toml") != HARNESS_SHA256:
        raise ValueError("starter Harness changed")
    if sha256(ROOT / "plugins/sqlite-law-retrieval/src/plugin.py") != ORIGINAL_PLUGIN_SHA256:
        raise ValueError("frozen prior plugin changed")
    load_sources()
    schedule = read_json(EXPERIMENT / "schedule-v1.json")
    if len(schedule["question_order"]) * len(schedule["arms"]) != 12:
        raise ValueError("schedule must contain 12 cells")
    routes = prior_json("routes-v1.json")
    if set(routes) != set(schedule["question_order"]):
        raise ValueError("route map does not match questions")
    plugin = PluginCatalog(ROOT / "plugins").discover().get(PLUGIN_ID)
    if plugin is None or not plugin.ready or plugin.version != "0.1.0":
        raise ValueError("experiment plugin is unavailable")
    if plugin.slot != "retriever" or tuple(plugin.settings) != (
        "max_results",
        "max_chunk_chars",
        "chunk_mode",
    ):
        raise ValueError("experiment plugin contract changed")


def selected_sources(
    question_id: str,
    records: list[SourceRecord],
    laws: dict[str, str],
) -> list[SourceRecord]:
    allowed = set(prior_json("routes-v1.json")[question_id])
    selected = [record for record in records if laws[record.id] in allowed]
    if not selected:
        raise ValueError(f"empty supplied law subset: {question_id}")
    return selected


def resolve(mode: str, trace: list[dict[str, Any]] | None = None):
    settings = {**SHARED_SETTINGS, "chunk_mode": mode}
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
    if len(resolved.retrievers) != 1:
        raise ValueError("experiment plugin did not resolve")
    return resolved.retrievers[0]


def normalized(candidate: dict[str, Any]) -> dict[str, Any]:
    return {
        key: candidate[key]
        for key in ("source_id", "start", "end", "text", "score")
    }


def digest(value: Any) -> str:
    data = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def preflight_control_parity() -> None:
    verify_inherited_inputs()
    if PARITY_PATH.exists():
        raise FileExistsError("control parity artifact already exists")
    questions = prior_json("questions-v1.json")
    prior_raw = prior_json("raw-results-v1.json")
    records, laws = load_sources()
    rows: list[dict[str, Any]] = []
    trace: list[dict[str, Any]] = []
    for question_id in read_json(EXPERIMENT / "schedule-v1.json")["question_order"]:
        expected_cell = next(
            cell
            for cell in prior_raw["cells"]
            if cell["question_id"] == question_id
            and cell["arm"] == "S1-sqlite-plugin-known-law"
        )
        expected = [normalized(item) for item in expected_cell["candidates"]]
        selected = selected_sources(question_id, records, laws)
        observed = [
            normalized(item.as_dict())
            for item in retrieval_candidates(
                resolve("current_1800", trace),
                questions[question_id]["question"],
                selected,
            )
        ]
        rows.append(
            {
                "question_id": question_id,
                "source_ids": [record.id for record in selected],
                "expected_candidates": len(expected),
                "observed_candidates": len(observed),
                "expected_sha256": digest(expected),
                "observed_sha256": digest(observed),
                "exact_match": observed == expected,
            }
        )
    record = {
        "schema_version": 1,
        "experiment_id": "sqlite-legal-chunking-v1",
        "status": "pass" if all(row["exact_match"] for row in rows) else "fail",
        "plugin_processes": 4,
        "host_trace_events": len(trace),
        "rows": rows,
    }
    PARITY_PATH.write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    if record["status"] != "pass":
        raise ValueError("current-mode control parity failed")
    print("PREFLIGHT PASS: 4 current-mode cells match prior S1 exactly")


def verify_freeze() -> dict[str, Any]:
    verify_inherited_inputs()
    freeze = read_json(EXPERIMENT / "freeze-manifest-v1.json")
    if freeze.get("status") not in {"frozen; not run", "complete; advances", "complete; does not advance"}:
        raise ValueError("freeze status is not executable")
    for relative, expected in freeze.get("frozen_files", {}).items():
        path = ROOT / relative
        if not path.is_file() or sha256(path) != expected:
            raise ValueError(f"frozen file mismatch: {relative}")
    parity = read_json(PARITY_PATH)
    if parity.get("status") != "pass" or not all(row["exact_match"] for row in parity["rows"]):
        raise ValueError("control parity did not pass")
    return freeze


def validate_candidate(candidate: dict[str, Any], by_id: dict[str, SourceRecord]) -> None:
    source = by_id.get(candidate.get("source_id"))
    if source is None:
        raise ValueError("candidate has unknown source")
    start, end = candidate.get("start"), candidate.get("end")
    if not isinstance(start, int) or not isinstance(end, int) or not 0 <= start < end <= len(source.text):
        raise ValueError("candidate has invalid offsets")
    if candidate.get("text") != source.text[start:end]:
        raise ValueError("candidate text differs from source")


def check_outputs() -> str:
    freeze = verify_freeze()
    if RAW_PATH.exists() != TRACE_PATH.exists():
        raise ValueError("raw result and trace must appear together")
    if not RAW_PATH.exists():
        if freeze["status"] != "frozen; not run":
            raise ValueError("not-run outputs require frozen; not run status")
        return "CHECK PASS: frozen; not run"
    raw = read_json(RAW_PATH)
    trace = read_json(TRACE_PATH)
    if raw.get("status") != "raw outputs frozen" or len(raw.get("cells", [])) != 12:
        raise ValueError("raw output set is incomplete")
    if len({(cell["question_id"], cell["arm"]) for cell in raw["cells"]}) != 12:
        raise ValueError("raw cells are duplicated")
    records, _laws = load_sources()
    by_id = {record.id: record for record in records}
    for cell in raw["cells"]:
        for candidate in cell["candidates"]:
            validate_candidate(candidate, by_id)
    if len(trace.get("events", [])) != 42:
        raise ValueError("host trace must contain 42 events for 12 plugin calls")
    return "CHECK PASS: 12 raw result sets and provenance valid"


def execute() -> None:
    verify_freeze()
    if RAW_PATH.exists() or TRACE_PATH.exists():
        raise FileExistsError("frozen outputs already exist")
    questions = prior_json("questions-v1.json")
    schedule = read_json(EXPERIMENT / "schedule-v1.json")
    records, laws = load_sources()
    cells: list[dict[str, Any]] = []
    trace: list[dict[str, Any]] = []
    for question_id in schedule["question_order"]:
        selected = selected_sources(question_id, records, laws)
        by_id = {record.id: record for record in selected}
        query = questions[question_id]["question"]
        for arm in schedule["arms"]:
            mode = schedule["chunk_modes"][arm]
            event_start = len(trace)
            started = perf_counter()
            found = retrieval_candidates(resolve(mode, trace), query, selected)
            elapsed_ms = round((perf_counter() - started) * 1_000, 3)
            operation = next(
                event
                for event in reversed(trace[event_start:])
                if event.get("type") == "plugin_operation"
            )
            result = operation["response"]["result"]
            serialized = [item.as_dict() for item in found]
            for item in serialized:
                validate_candidate(item, by_id)
                item["text_sha256"] = hashlib.sha256(item["text"].encode("utf-8")).hexdigest()
            cells.append(
                {
                    "cell_id": f"{question_id}::{arm}",
                    "question_id": question_id,
                    "arm": arm,
                    "chunk_mode": mode,
                    "query": query,
                    "settings": {**SHARED_SETTINGS, "chunk_mode": mode},
                    "source_ids": [record.id for record in selected],
                    "candidates": serialized,
                    "returned_characters": sum(len(item["text"]) for item in serialized),
                    "elapsed_ms": elapsed_ms,
                    "plugin_process_latency_ms": operation["latency_ms"],
                    "chunks_indexed": result["chunks_indexed"],
                    "trace_event_start": event_start,
                    "trace_event_end": len(trace),
                }
            )
    raw = {
        "schema_version": 1,
        "experiment_id": "sqlite-legal-chunking-v1",
        "status": "raw outputs frozen",
        "completed_at": datetime.now(timezone.utc).isoformat(),
        "cells": cells,
    }
    trace_record = {
        "schema_version": 1,
        "experiment_id": "sqlite-legal-chunking-v1",
        "status": "host trace frozen",
        "events": trace,
    }
    RAW_PATH.write_text(json.dumps(raw, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    TRACE_PATH.write_text(json.dumps(trace_record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"RUN PASS: wrote {len(cells)} cells and {len(trace)} trace events")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight-control-parity", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.preflight_control_parity:
        preflight_control_parity()
    elif args.check:
        print(check_outputs())
    else:
        execute()


if __name__ == "__main__":
    main()
