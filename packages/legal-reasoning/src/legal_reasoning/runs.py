"""Explicit schedules, immutable requests/responses and conservative interruption recovery."""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
from datetime import datetime

from .contracts import IncompleteError, ModelRunner, Request, Response, Scope, SetupError, TransportFailure
from .storage import Store, base, digest, encode, now, uid


def code_hash() -> str:
    root = Path(__file__).parent
    return digest({p.name: digest(p.read_bytes()) for p in sorted(root.glob("*.py"))})


def create_run(store: Store, scope: Scope, *, kind: str, plan: dict, schedule: list[dict], parent: str | None = None,
               run_id: str | None = None, lane: str | None = None) -> dict:
    identity = run_id or uid(kind)
    if len({c["id"] for c in schedule}) != len(schedule):
        raise SetupError("duplicate scheduled cell")
    manifest = {**base(scope, identity), "kind": kind, "created_at": now(), "plan": plan,
                "plan_hash": digest(plan), "schedule_hash": digest(schedule), "code_hash": code_hash(),
                "parent": parent or plan.get("parent_run_id"), "learner_lane_id": lane, "mode": plan["mode"],
                "next_action": f"resume {identity} using the unchanged frozen plan"}
    store.put(scope, "runs", identity, manifest)
    folder = store.path(scope, "run-files", identity)
    store.write_once(folder / "manifest.json", encode(manifest))
    store.write_once(folder / "schedule.json", encode(schedule))
    store.append(scope, {"type": "run_created", "run_id": identity, "kind": kind})
    return manifest


def inspect_run(store: Store, scope: Scope, run_id: str) -> dict:
    manifest = store.get(scope, "runs", run_id)
    folder = store.path(scope, "run-files", run_id)
    schedule = json.loads((folder / "schedule.json").read_bytes())
    cells = []
    for cell in schedule:
        p = folder / "calls" / cell["id"]
        outputs = sorted(p.glob("response-*.json"))
        failures = sorted(p.glob("failure-*.json"))
        attempts = sorted(p.glob("started-*.json"))
        if outputs:
            status = "complete"
        elif attempts:
            status = "incomplete"
        else:
            status = "pending"
        cells.append({"id": cell["id"], "role": cell["role"], "status": status, "attempts": len(attempts),
                      "failures": [json.loads(f.read_bytes()) for f in failures]})
    summary_path = folder / "summary.json"
    return {"manifest": manifest, "cells": cells,
            "summary": json.loads(summary_path.read_bytes()) if summary_path.exists() else None,
            "counts": dict(Counter(c["status"] for c in cells)), "artifact_path": str(folder)}


def finish_run(store: Store, scope: Scope, run_id: str, summary: dict) -> dict:
    folder = store.path(scope, "run-files", run_id)
    manifest = store.get(scope, "runs", run_id)
    responses = [json.loads(p.read_bytes()) for p in folder.glob("calls/*/response-*.json")]
    attempt_count = len(list(folder.glob("calls/*/started-*.json")))
    def total(name):
        values = [r.get("metrics", {}).get(name) for r in responses]
        return sum(values) if len(values) == attempt_count and values and all(type(v) in (int, float) for v in values) else None
    resources = {"calls": attempt_count,
                 "input_tokens": total("input_tokens"), "output_tokens": total("output_tokens"),
                 "cost_usd": total("cost_usd"), "latency_ms": total("latency_ms"), "user_effort_minutes": None,
                 "learning_elapsed_seconds": (datetime.fromisoformat(now()) - datetime.fromisoformat(manifest["created_at"])).total_seconds()}
    result = {**base(scope, run_id), **summary, "resources": resources, "artifact_path": str(folder)}
    store.write_once(folder / "summary.json", encode(result))
    store.write_once(folder / "summary.md", (f"# {run_id}\n\nStatus: {summary['status']}\n\n"
                     + "```json\n" + encode(result).decode() + "```\n").encode())
    store.append(scope, {"type": "run_finished", "run_id": run_id, "status": summary["status"]})
    return result


class RecordedRunner:
    """The only experiment call path. Completed cells are replayed byte-for-byte."""
    def __init__(self, store: Store, scope: Scope, manifest: dict, runner: ModelRunner):
        self.store, self.scope, self.manifest, self.runner = store, scope, manifest, runner
        self.mode = runner.mode
        self.folder = store.path(scope, "run-files", manifest["id"])
        self.schedule = json.loads((self.folder / "schedule.json").read_bytes())
        if digest(self.schedule) != manifest["schedule_hash"] or code_hash() != manifest["code_hash"] or digest(manifest["plan"]) != manifest["plan_hash"]:
            raise SetupError("code/schedule drift requires a new run")
        if manifest["mode"] != runner.mode:
            raise SetupError("runner mode differs from frozen plan")
        self.plan = manifest["plan"]
        self.allowed = {c["id"]: c for c in self.schedule}

    def run(self, request: Request) -> Response:
        cell = self.allowed.get(request.call_id)
        if cell is None or cell["role"] != request.role or cell["model"] != request.model.model_dump() or cell["output_chars"] != request.output_chars:
            raise SetupError("call is outside frozen role/model/ceiling schedule")
        if len(request.rendered_prompt()) > self.plan["limits"]["input_chars"]:
            raise SetupError("assembled role payload exceeds frozen input ceiling")
        with self.store.lock(self.scope, "run-" + self.manifest["id"]):
            folder = self.folder / "calls" / request.call_id
            self.store.write_once(folder / "request.json", encode(request))
            self.store.write_once(folder / "rendered-prompt.txt", request.rendered_prompt().encode())
            completed = sorted(folder.glob("response-*.json"))
            if completed:
                data = completed[-1].read_bytes()
                if digest(data) != completed[-1].with_suffix(".sha256").read_text():
                    raise SetupError("completed response hash changed")
                return Response.model_validate_json(data)
            started = sorted(folder.glob("started-*.json"))
            if started:
                last = len(started)
                failure = folder / f"failure-{last}.json"
                if not failure.exists() or json.loads(failure.read_bytes())["uncertain"]:
                    raise IncompleteError("uncertain prior attempt; inspect it and use a separately authorized linked run")
                if last > self.plan["max_transport_retries"]:
                    raise IncompleteError("frozen transport retry allowance exhausted")
            while True:
                attempts = list(self.folder.glob("calls/*/started-*.json"))
                max_calls = self.plan["limits"].get("max_calls")
                if max_calls is not None and len(attempts) >= max_calls:
                    raise IncompleteError("call ceiling reached; partial evidence preserved")
                seconds = self.plan["limits"].get("wall_seconds")
                elapsed = (datetime.fromisoformat(now()) - datetime.fromisoformat(self.manifest["created_at"])).total_seconds()
                if seconds is not None and elapsed >= seconds:
                    raise IncompleteError("wall-clock ceiling reached")
                number = len(list(folder.glob("started-*.json"))) + 1
                attempt_id = f"{request.call_id}-a{number}"
                self.store.write_once(folder / f"started-{number}.json", encode({"id": attempt_id, "at": now(), "input_hash": digest(request)}))
                self._event({"type": "call_started", "call_id": request.call_id, "attempt_id": attempt_id, "role": request.role})
                try:
                    response = self.runner.run(request)
                    if response.fixture != (self.mode == "fixture"):
                        raise SetupError("runner mislabeled fixture/live evidence")
                except (Exception, KeyboardInterrupt) as exc:
                    uncertain = not isinstance(exc, TransportFailure) or exc.uncertain
                    text = exc.text if isinstance(exc, TransportFailure) else ""
                    self.store.write_once(folder / f"failure-{number}.json", encode({"type": type(exc).__name__, "uncertain": uncertain,
                        "usable_text": text, "at": now(), "attempt_id": attempt_id}))
                    self._event({"type": "call_cancelled" if isinstance(exc, KeyboardInterrupt) else "call_failed", "attempt_id": attempt_id, "uncertain": uncertain})
                    if text.strip():
                        response = Response(text=text, attempts=[{"id": attempt_id}], diagnostics=["transport failed with usable text"], fixture=self.mode == "fixture")
                    elif isinstance(exc, KeyboardInterrupt):
                        raise
                    elif not uncertain and number <= self.plan["max_transport_retries"]:
                        continue
                    else:
                        raise IncompleteError(f"{type(exc).__name__}; attempt retained as {'uncertain' if uncertain else 'failed'}") from exc
                data = encode(response)
                self.store.write_once(folder / f"response-{number}.sha256", digest(data).encode())
                self.store.write_once(folder / f"response-{number}.json", data)
                self._event({"type": "call_finished", "attempt_id": attempt_id, "output_hash": digest(response.text),
                             "fixture": response.fixture, "metrics": response.metrics})
                return response

    def _event(self, value: dict) -> None:
        receipt = self.store.append(self.scope, {"run_id": self.manifest["id"], **value})
        p = self.folder / "events.jsonl"
        with p.open("a") as handle:
            handle.write(json.dumps({"receipt": receipt, **value}) + "\n")
            handle.flush()
