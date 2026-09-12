#!/usr/bin/env python3
"""Run the exact short-Partner-prompt replay."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import threading
import time
from typing import Any

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v3.json"
RESOLVED = HERE / "resolved-inputs-v2.json"
MANIFEST = HERE / "selector-manifest-luna-v3.jsonl"
RUN_ROOT = HERE / "run-v3/selector"
LOCK = threading.Lock()

def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()

def read_record(record: dict[str, Any]) -> str:
    path = ROOT / record["path"]
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"frozen artifact changed: {path}")
    return path.read_text(encoding="utf-8")

def append(row: dict[str, Any]) -> None:
    with LOCK:
        with MANIFEST.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")

def latest() -> dict[str, dict[str, Any]]:
    rows = {}
    if MANIFEST.exists():
        for line in MANIFEST.read_text(encoding="utf-8").splitlines():
            if line.strip():
                row = json.loads(line)
                rows[row["cell_key"]] = row
    return rows

def messages(cell: dict[str, Any]) -> list[dict[str, str]]:
    question = cell["question"]
    facts = "\n".join(f"- {fact}" for fact in question["facts"])
    by_label = {label: read_record(cell["answers"][arm]) for label, arm in cell["labels"].items()}
    user = f"""QUESTION
{question['question']}

FIXED FACTS
{facts}

DECISION REQUESTED
{question['decision_requested']}

SUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY
{read_record(cell['authority']).rstrip()}

Candidate A
{by_label['Candidate A'].rstrip()}

Candidate B
{by_label['Candidate B'].rstrip()}
"""
    prompt = (HERE / "selector-prompt-v3.md").read_text(encoding="utf-8").rstrip()
    return [{"role": "system", "content": prompt}, {"role": "user", "content": user}]

def retryable(text: str) -> bool:
    lowered = text.casefold()
    return any(x in lowered for x in ("connect", "timeout", "429", "502", "503", "504", "rate limit", "unavailable", "temporar"))

def run_one(frozen: dict[str, Any], qid: str, cell: dict[str, Any]) -> dict[str, Any]:
    key = f"luna:{qid}:selector:v3"
    prior = latest().get(key)
    if prior and prior.get("status") in {"selected", "technical_exhausted"}:
        return prior
    payload = messages(cell)
    schema = json.loads((HERE / "selector-schema-v1.json").read_text(encoding="utf-8"))
    client = build_model_client(ModelChoice(**frozen["selector"]))
    for attempt in range(1, 4):
        artifact = RUN_ROOT / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        started = {"cell_key": key, "question": qid, "attempt": attempt, "status": "started", **frozen["selector"]}
        append(started)
        began = time.monotonic()
        try:
            result = client.call(payload, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw, encoding="utf-8")
            value = json.loads(raw)
            if value.get("selected_label") not in {"Candidate A", "Candidate B"} or not str(value.get("reasoning", "")).strip():
                raise ValueError("schema-invalid selector output")
            label = value["selected_label"]
            arm = cell["labels"][label]
            answer = read_record(cell["answers"][arm])
            (artifact / "selection.json").write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            (artifact / "selected-answer.md").write_text(answer, encoding="utf-8")
            row = {**started, "status": "selected", "selected_label": label, "selected_arm": arm, "selected_answer_sha256": sha256(answer.encode()).hexdigest(), "target_match": arm == cell["target_arm"], "reasoning": value["reasoning"].strip(), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            row = {**started, "status": "provider_or_schema_error", "error": error, "retryable": retryable(error) or isinstance(exc, (json.JSONDecodeError, ValueError)), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append(row)
        print("SELECTOR_DONE " + json.dumps(row, sort_keys=True), flush=True)
        if row["status"] == "selected":
            return row
        if attempt < 3 and row.get("retryable"):
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append(exhausted)
        return exhausted
    raise AssertionError("unreachable")

def preflight(frozen: dict[str, Any], resolved: dict[str, Any]) -> None:
    exact_prompt = "You are a Partner at a law firm and you read and review statements for logical consistency and reject those that do not follow legal reasoning or miss apply the law.\n"
    checks = {
        "identity": frozen["selector"] == {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "three_cells": len(resolved["cells"]) == 3,
        "three_calls": frozen["expected_calls"] == {"selector": 3, "judge": 0, "total_new": 3},
        "exact_prompt": (HERE / "selector-prompt-v3.md").read_text(encoding="utf-8") == exact_prompt,
        "v2_inputs": digest(RESOLVED) == frozen["v2_resolved_inputs"]["sha256"],
    }
    if not all(checks.values()):
        raise RuntimeError(f"preflight failed: {checks}")
    print(json.dumps({"status": "PASS", "checks": checks}, indent=2))

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run"), default="run")
    args = parser.parse_args()
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen input changed: {relative}")
    resolved = json.loads(RESOLVED.read_text(encoding="utf-8"))
    preflight(frozen, resolved)
    if args.phase == "check":
        return
    load_playmaker_provider_env()
    with ThreadPoolExecutor(max_workers=3) as executor:
        rows = [f.result() for f in as_completed([executor.submit(run_one, frozen, qid, cell) for qid, cell in resolved["cells"].items()])]
    if len(rows) != 3 or any(row["status"] != "selected" for row in rows):
        raise RuntimeError("selector wave did not produce all three selections")

if __name__ == "__main__":
    main()
