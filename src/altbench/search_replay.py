"""Replay frozen search queries without candidate-model or judge calls."""

from __future__ import annotations

import argparse
from dataclasses import asdict
from datetime import UTC, datetime
import json
from pathlib import Path
import time
import uuid
from typing import Any, Sequence

from .contracts import SourceInput
from .search import build_search_transports
from .sources import DirectSourceLoader
from .trace import JsonlTrace


def extract_queries(events_path: Path, limit: int) -> list[str]:
    """Return the first unique recorded queries, preserving their exact wording."""
    if limit < 1:
        raise ValueError("query limit must be positive")
    queries: list[str] = []
    seen: set[str] = set()
    for line in events_path.read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict) or event.get("type") not in {"search_attempt", "search_error"}:
            continue
        query = event.get("query")
        if not isinstance(query, str) or not query.strip() or query in seen:
            continue
        seen.add(query)
        queries.append(query)
        if len(queries) >= limit:
            break
    return queries


def _attempt(
    query: str,
    transports: Sequence[Any],
    loader: DirectSourceLoader,
    trace: JsonlTrace,
    *,
    label: str,
    max_fetches: int = 3,
) -> dict[str, Any]:
    attempts: list[dict[str, Any]] = []
    fetches_used = 0
    fetchable = False
    for transport in transports:
        transport_id = getattr(transport, "backend", "unknown")
        transport_version = getattr(
            transport, "transport_version", getattr(transport, "package_version", "unknown")
        )
        started = time.monotonic()
        error: str | None = None
        hits = []
        fetches: list[dict[str, Any]] = []
        try:
            hits = list(transport.search(query))
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
        if error is None:
            for hit in hits:
                if fetches_used >= max_fetches:
                    break
                fetches_used += 1
                try:
                    source = loader.load(SourceInput("discovered_url", hit.url, hit.title))
                    fetches.append({
                        "url": hit.url, "status": "loaded", "source": asdict(source),
                    })
                    fetchable = True
                    break
                except Exception as exc:
                    fetches.append({
                        "url": hit.url, "status": "error",
                        "error": f"{type(exc).__name__}: {exc}",
                    })
        status = "error" if error else ("fetchable" if fetchable else ("empty" if not hits else "not_fetchable"))
        attempt = {
            "label": label,
            "query": query,
            "transport_id": transport_id,
            "transport_version": str(transport_version),
            "latency_ms": round((time.monotonic() - started) * 1000, 3),
            "result_count": len(hits),
            "hits": [asdict(hit) for hit in hits],
            "status": status,
            "error": error,
            "diagnostics": list(getattr(transport, "last_errors", [])),
            "fetches": fetches,
            "external_calls": int(getattr(transport, "last_external_calls", 1)) + len(fetches),
        }
        attempts.append(attempt)
        trace.append({"type": "replay_search_attempt", **attempt})
        if fetchable:
            break
    return {"query": query, "fetchable": fetchable, "attempts": attempts}


def run_replay(
    *,
    project_root: Path,
    run_id: str,
    limit: int,
    transport_ids: Sequence[str],
) -> tuple[Path, dict[str, Any]]:
    source_run = project_root / ".altbench" / "runs" / run_id
    events_path = source_run / "events.jsonl"
    if not events_path.is_file():
        raise ValueError(f"source run does not exist: {run_id}")
    queries = extract_queries(events_path, limit)
    if not queries:
        raise ValueError("source run contains no recorded search queries")
    replay_id = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    replay_dir = project_root / ".altbench" / "replays" / replay_id
    trace = JsonlTrace(replay_dir)
    trace.append({
        "type": "replay_started", "replay_id": replay_id, "source_run_id": run_id,
        "queries": queries, "transport_order": list(transport_ids),
    })
    loader = DirectSourceLoader()
    independent: dict[str, list[dict[str, Any]]] = {}
    for transport_id in transport_ids:
        transport = build_search_transports([transport_id], max_results=5)
        independent[transport_id] = [
            _attempt(query, transport, loader, trace, label=f"independent:{transport_id}")
            for query in queries
        ]
    combined = [
        _attempt(
            query,
            build_search_transports(transport_ids, max_results=5),
            loader,
            trace,
            label="combined:first_fetchable",
        )
        for query in queries
    ]

    def metrics(items: Sequence[dict[str, Any]]) -> dict[str, Any]:
        attempts = [attempt for item in items for attempt in item["attempts"]]
        return {
            "queries": len(items),
            "fetchable_queries": sum(1 for item in items if item["fetchable"]),
            "attempts": len(attempts),
            "external_calls": sum(attempt["external_calls"] for attempt in attempts),
            "latency_ms": round(sum(attempt["latency_ms"] for attempt in attempts), 3),
            "statuses": [attempt["status"] for attempt in attempts],
        }

    summary = {
        "replay_id": replay_id,
        "source_run_id": run_id,
        "queries": queries,
        "transport_order": list(transport_ids),
        "per_transport": {name: metrics(items) for name, items in independent.items()},
        "combined": metrics(combined),
        "cash_cost_usd": {name: 0.0 for name in transport_ids},
        "cost_note": None,
    }
    trace.append({"type": "replay_finished", "summary": summary})
    trace.write_artifact("summary.json", json.dumps(summary, indent=2))
    return replay_dir, summary


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", required=True, help="source run ID")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--transports", required=True, help="comma-separated explicit transport IDs")
    args = parser.parse_args(argv)
    transport_ids = [item.strip() for item in args.transports.split(",") if item.strip()]
    if not transport_ids:
        parser.error("--transports must contain at least one transport ID")
    project_root = Path(__file__).resolve().parents[2]
    try:
        replay_dir, summary = run_replay(
            project_root=project_root,
            run_id=args.run,
            limit=args.limit,
            transport_ids=transport_ids,
        )
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps({"artifact": str(replay_dir), **summary}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
