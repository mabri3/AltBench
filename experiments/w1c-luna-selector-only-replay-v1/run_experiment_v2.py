#!/usr/bin/env python3
"""Run three frozen label-swapped Luna Medium selector calls."""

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
FREEZE = HERE / "freeze-manifest-v2.json"
RESOLVED = HERE / "resolved-inputs-v2.json"
MANIFEST = HERE / "selector-manifest-luna-v2.jsonl"
RUN_ROOT = HERE / "run-v2/selector"
LOCK = threading.Lock()


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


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


def read_record(record: dict[str, Any]) -> str:
    path = ROOT / record["path"]
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"frozen artifact changed: {path}")
    return path.read_text(encoding="utf-8")


def load_frozen() -> tuple[dict[str, Any], dict[str, Any]]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen["status"] != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen input changed: {relative}")
    return frozen, json.loads(RESOLVED.read_text(encoding="utf-8"))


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
    prompt = (HERE / "selector-prompt-v1.md").read_text(encoding="utf-8").rstrip()
    return [{"role": "system", "content": prompt}, {"role": "user", "content": user}]


def retryable(text: str) -> bool:
    lowered = text.casefold()
    return any(token in lowered for token in ("connect", "timeout", "timed out", "429", "502", "503", "504", "rate limit", "quota", "unavailable", "temporar"))


def run_one(frozen: dict[str, Any], qid: str, cell: dict[str, Any]) -> dict[str, Any]:
    key = f"luna:{qid}:selector:v2"
    prior = latest().get(key)
    if prior and prior.get("status") in {"selected", "technical_exhausted"}:
        return prior
    schema = json.loads((HERE / "selector-schema-v1.json").read_text(encoding="utf-8"))
    payload = messages(cell)
    client = build_model_client(ModelChoice(**frozen["selector"]))
    for attempt in range(1, 4):
        artifact = RUN_ROOT / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        started = {"cell_key": key, "question": qid, "attempt": attempt, "status": "started", **frozen["selector"], "input_characters": len(json.dumps(payload, ensure_ascii=False))}
        append(started)
        began = time.monotonic()
        try:
            result = client.call(payload, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw, encoding="utf-8")
            value = json.loads(raw)
            if value.get("selected_label") not in {"Candidate A", "Candidate B"} or not str(value.get("reasoning", "")).strip():
                raise ValueError("schema-invalid selector output")
            selected_label = value["selected_label"]
            selected_arm = cell["labels"][selected_label]
            selected_answer = read_record(cell["answers"][selected_arm])
            (artifact / "selection.json").write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            (artifact / "selected-answer.md").write_text(selected_answer, encoding="utf-8")
            row = {**started, "status": "selected", "selected_label": selected_label, "selected_arm": selected_arm, "selected_answer_sha256": text_digest(selected_answer), "target_match": selected_arm == cell["target_arm"], "reasoning": value["reasoning"].strip(), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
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
    v1 = json.loads((HERE / "resolved-inputs-v1.json").read_text(encoding="utf-8"))
    catalog_path = (ROOT / "../../../Programs/PlayMaker/.playmaker-models.json").resolve()
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    swaps = all(
        resolved["cells"][qid]["labels"]["Candidate A"] == v1["cells"][qid]["labels"]["Candidate B"]
        and resolved["cells"][qid]["labels"]["Candidate B"] == v1["cells"][qid]["labels"]["Candidate A"]
        and resolved["cells"][qid]["answers"] == v1["cells"][qid]["answers"]
        and resolved["cells"][qid]["authority"] == v1["cells"][qid]["authority"]
        and resolved["cells"][qid]["question"] == v1["cells"][qid]["question"]
        for qid in v1["cells"]
    )
    checks = {
        "identity": frozen["selector"] == {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "model_catalog": catalog["extractor"] == {"provider": "chatgpt", "model": "gpt-5.6-luna", "reasoning": "medium"},
        "cell_count": len(resolved["cells"]) == 3,
        "expected_calls": frozen["expected_calls"] == {"selector": 3, "judge": 0, "total_new": 3},
        "exact_label_swap": swaps,
        "separation": frozen["preflight"]["candidate_evaluator_separation_passed"],
    }
    if not all(checks.values()):
        raise RuntimeError(f"preflight failed: {checks}")
    for cell in resolved["cells"].values():
        read_record(cell["authority"])
        for answer in cell["answers"].values():
            read_record(answer)
    print(json.dumps({"status": "PASS", "checks": checks}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run"), default="run")
    args = parser.parse_args()
    frozen, resolved = load_frozen()
    preflight(frozen, resolved)
    if args.phase == "check":
        return
    load_playmaker_provider_env()
    with ThreadPoolExecutor(max_workers=3) as executor:
        rows = [future.result() for future in as_completed({executor.submit(run_one, frozen, qid, cell): qid for qid, cell in resolved["cells"].items()})]
    if len(rows) != 3 or any(row["status"] != "selected" for row in rows):
        raise RuntimeError("selector wave did not produce all three selections")


if __name__ == "__main__":
    main()

