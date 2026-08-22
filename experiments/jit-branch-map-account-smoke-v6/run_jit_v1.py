"""Run the graceful JIT map and revision-v2 path."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import time
from typing import Any, Mapping

from altbench.contracts import ModelChoice
from altbench.jit_branch_map import reference_warnings, render_branch_map_handoff
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/jit-branch-map-account-smoke-v2/run_comparison_v1.py"
spec = importlib.util.spec_from_file_location("jit_v2_base", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load JIT runner")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
base.HERE = HERE


def revision_messages(frozen: Mapping[str, Any], draft: str, branch_map: str) -> list[dict[str, str]]:
    user = f"""{base.read_record(frozen['prompts']['revision']).rstrip()}

{base.question_block(frozen)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT JIT BRANCH MAP
{branch_map}

CANDIDATE PACKET
{base.read_record(frozen['packet']).rstrip()}

Return the complete final answer in `answer`."""
    return [
        {"role": "system", "content": base.read_record(frozen["prompts"]["core"]).rstrip()},
        {"role": "user", "content": user},
    ]


def handoff_from_record(record: Mapping[str, Any]) -> str:
    artifact = ROOT / str(record["artifact_dir"])
    map_path = artifact / "branch-map.json"
    raw_path = artifact / "raw-output.txt"
    value = json.loads(map_path.read_text()) if map_path.exists() else None
    raw = raw_path.read_text() if raw_path.exists() else ""
    diagnostics = tuple(record.get("validation_errors", ())) + tuple(record.get("reference_warnings", ()))
    return render_branch_map_handoff(value, raw, diagnostics)


def record_reference_warnings(record: Mapping[str, Any]) -> dict[str, Any]:
    artifact = ROOT / str(record["artifact_dir"])
    map_path = artifact / "branch-map.json"
    if not map_path.exists():
        return dict(record)
    warnings = reference_warnings(json.loads(map_path.read_text()), base.request_from_file())
    updated = {**record, "reference_warnings": list(warnings)}
    if warnings:
        base.append(HERE / "candidate-manifest-luna-v1.jsonl", updated)
    return updated


def run_revision(frozen: Mapping[str, Any], map_record: Mapping[str, Any]) -> dict[str, Any]:
    draft = base.read_record(frozen["stored"]["draft"])
    messages = revision_messages(frozen, draft, handoff_from_record(map_record))
    manifest = HERE / "candidate-manifest-luna-v1.jsonl"
    key = "luna:W1C-ACCOUNT:exact:jit:revision"
    prior = base.latest(manifest).get(key)
    if prior and prior.get("status") == "answered":
        return prior
    schema = json.loads(base.read_record(frozen["prompts"]["answer_schema"]))
    for attempt in range(1, 4):
        artifact = HERE / "run-v1/luna/W1C-ACCOUNT/exact/jit/revision" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n")
        started = {"cell_key": key, "status": "started", "attempt": attempt, **frozen["candidate"], "stage": "revision"}
        base.append(manifest, started)
        began = time.monotonic()
        try:
            model = build_model_client(ModelChoice(**frozen["candidate"]))
            result = model.call(messages, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw)
            answer, schema_valid, errors = base.parse_answer(raw)
            if answer:
                (artifact / "answer.md").write_text(answer)
            record = {**started, "status": "answered" if answer else "empty_output", "answer_sha256": base.text_digest(answer) if answer else None, "words": len(answer.split()) if answer else 0, "schema_valid": schema_valid, "parse_errors": errors, "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable": base.retryable_error(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        base.append(manifest, record)
        print("REVISION_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "answered":
            return record
        if (record["status"] == "empty_output" or record.get("retryable")) and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**record, "status": "technical_exhausted"}
        base.append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run"), default="run")
    args = parser.parse_args()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    frozen = base.load_frozen()
    load_playmaker_provider_env()
    map_record = record_reference_warnings(base.run_map(frozen))
    run_revision(frozen, map_record)


if __name__ == "__main__":
    main()

