"""Verify candidate models and both exact judge-schema paths before freeze."""

from __future__ import annotations

import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env


REPO = Path(__file__).resolve().parents[2]
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "preflight" / "execution-probes-v1"
RUNNER = ROOT / "run_oracle_consistency_v1.py"
MODELS = {
    "luna": ModelChoice(provider="chatgpt", model="gpt-5.6-luna", effort="medium"),
    "gemini": ModelChoice(provider="antigravity", model="gemini-3.7-flash-medium", effort="medium"),
}
ANSWER_SCHEMA = {
    "type": "object",
    "properties": {"answer": {"type": "string"}},
    "required": ["answer"],
    "additionalProperties": False,
}

spec = importlib.util.spec_from_file_location("oracle_consistency_runner_probe", RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load experiment runner")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def append(record: dict[str, Any]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "manifest.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, sort_keys=True) + "\n")


def candidate_probe(lane: str) -> None:
    messages = [
        {"role": "system", "content": "This is a connectivity and schema probe. Do not perform legal analysis."},
        {"role": "user", "content": "Return probe-ok in the answer field."},
    ]
    model = build_model_client(MODELS[lane])
    for attempt in range(1, 4):
        attempt_dir = OUT / lane / f"attempt-{attempt}"
        attempt_dir.mkdir(parents=True, exist_ok=False)
        (attempt_dir / "messages.json").write_text(
            json.dumps(messages, indent=2) + "\n", encoding="utf-8"
        )
        began = time.monotonic()
        try:
            result = model.call(messages, schema=ANSWER_SCHEMA)
            raw = result.text or ""
            (attempt_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
            parsed = json.loads(raw)
            candidate = parsed.get("answer")
            wrapper_shape = "direct"
            if isinstance(candidate, str) and candidate.strip().startswith("{"):
                try:
                    nested = json.loads(candidate)
                except json.JSONDecodeError:
                    nested = None
                if isinstance(nested, dict) and isinstance(nested.get("answer"), str):
                    candidate = nested["answer"]
                    wrapper_shape = "nested_answer_json"
            record = {
                "kind": "candidate_model_probe",
                "lane": lane,
                "provider": MODELS[lane].provider,
                "model": MODELS[lane].model,
                "effort": MODELS[lane].effort,
                "attempt": attempt,
                "status": "pass" if candidate == "probe-ok" else "invalid_output",
                "wrapper_shape": wrapper_shape,
                "output_sha256": digest(raw),
                "metrics": dict(result.metrics),
                "diagnostics": list(result.diagnostics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
            }
        except Exception as exc:
            record = {
                "kind": "candidate_model_probe",
                "lane": lane,
                "provider": MODELS[lane].provider,
                "model": MODELS[lane].model,
                "effort": MODELS[lane].effort,
                "attempt": attempt,
                "status": "error",
                "error": f"{type(exc).__name__}: {exc}",
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
            }
        append(record)
        print(json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "pass":
            return
        if attempt < 3:
            time.sleep(2**attempt)
    raise RuntimeError(f"{lane} probe failed")


def judge_probe(effort: str) -> None:
    attempt_dir = OUT / f"judge-{effort}" / "attempt-1"
    attempt_dir.mkdir(parents=True, exist_ok=False)
    schema = runner.judge_schema()
    schema_path = attempt_dir / "schema.json"
    output_path = attempt_dir / "output.json"
    schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    prompt = """This is a schema-only probe, not a legal evaluation. Return all required fields. Use score 50 and rationale probe for every dimension. For every Candidate A through E, return required issue indexes 1 through 8 in order, status correct, explanation probe, and no material findings. Set preference Candidate A, rank Candidate A through E in order, and comparison probe."""
    with tempfile.TemporaryDirectory(prefix="altbench-judge-probe-") as temporary:
        command = [
            "codex",
            "exec",
            "--model",
            "gpt-5.6-sol",
            "-c",
            f'model_reasoning_effort="{effort}"',
            "--ephemeral",
            "--skip-git-repo-check",
            "--sandbox",
            "read-only",
            "--output-schema",
            str(schema_path.resolve()),
            "--output-last-message",
            str(output_path.resolve()),
            "-",
        ]
        began = time.monotonic()
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
    (attempt_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
    (attempt_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
    value = json.loads(output_path.read_text(encoding="utf-8")) if output_path.exists() else {}
    passed = (
        completed.returncode == 0
        and set(value.get("candidates", {})) == set(runner.LABELS)
        and value.get("ranking") == list(runner.LABELS)
    )
    record = {
        "kind": "judge_schema_probe",
        "provider": "chatgpt",
        "model": "gpt-5.6-sol",
        "effort": effort,
        "attempt": 1,
        "neutral_directory": True,
        "returncode": completed.returncode,
        "status": "pass" if passed else "error",
        "schema_sha256": sha256(schema_path.read_bytes()).hexdigest(),
        "output_sha256": sha256(output_path.read_bytes()).hexdigest()
        if output_path.exists()
        else None,
        "latency_ms": round((time.monotonic() - began) * 1000, 3),
    }
    append(record)
    print(json.dumps(record, sort_keys=True), flush=True)
    if record["status"] != "pass":
        raise RuntimeError(f"judge {effort} schema probe failed")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--target", choices=("luna", "gemini", "judge-medium", "judge-high", "all"), default="all"
    )
    args = parser.parse_args()
    if OUT.exists():
        raise RuntimeError("execution probe folder already exists; preserve it and version a new probe")
    load_playmaker_provider_env()
    if args.target in ("luna", "all"):
        candidate_probe("luna")
    if args.target in ("gemini", "all"):
        candidate_probe("gemini")
    if args.target in ("judge-medium", "all"):
        judge_probe("medium")
    if args.target in ("judge-high", "all"):
        judge_probe("high")


if __name__ == "__main__":
    main()
