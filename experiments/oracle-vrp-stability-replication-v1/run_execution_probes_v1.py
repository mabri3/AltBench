"""Verify candidate models and both six-way judge schemas before freeze."""

import argparse
import importlib.util
import json
import subprocess
import tempfile
import time
from hashlib import sha256
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "preflight/execution-probes-v1"
MODELS = {
    "luna": ModelChoice(provider="chatgpt", model="gpt-5.6-luna", effort="medium"),
    "gemini": ModelChoice(provider="antigravity", model="gemini-3.7-flash-medium", effort="medium"),
}
spec = importlib.util.spec_from_file_location("vrp_stability_probe", ROOT / "run_vrp_stability_v1.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load stability runner")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
SCHEMA = {"type": "object", "properties": {"answer": {"type": "string"}}, "required": ["answer"], "additionalProperties": False}


def add(value):
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "manifest.jsonl").open("a") as stream:
        stream.write(json.dumps(value, sort_keys=True) + "\n")


def candidate(lane):
    model = build_model_client(MODELS[lane])
    messages = [{"role": "system", "content": "Connectivity probe only."}, {"role": "user", "content": "Return probe-ok in answer."}]
    for attempt in range(1, 4):
        directory = OUT / lane / f"attempt-{attempt}"
        directory.mkdir(parents=True, exist_ok=False)
        began = time.monotonic()
        try:
            response = model.call(messages, schema=SCHEMA)
            raw = response.text or ""
            (directory / "raw-output.txt").write_text(raw)
            value = json.loads(raw)
            answer = value.get("answer")
            if isinstance(answer, str) and answer.startswith("{"):
                answer = json.loads(answer).get("answer")
            record = {"kind": "candidate_model_probe", "lane": lane, "provider": MODELS[lane].provider, "model": MODELS[lane].model, "effort": "medium", "attempt": attempt, "status": "pass" if answer == "probe-ok" else "invalid_output", "metrics": dict(response.metrics), "diagnostics": list(response.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3)}
        except Exception as exc:
            record = {"kind": "candidate_model_probe", "lane": lane, "provider": MODELS[lane].provider, "model": MODELS[lane].model, "effort": "medium", "attempt": attempt, "status": "error", "error": f"{type(exc).__name__}: {exc}", "latency_ms": round((time.monotonic() - began) * 1000, 3)}
        add(record)
        print(json.dumps(record), flush=True)
        if record["status"] == "pass":
            return
        time.sleep(2**attempt)
    raise RuntimeError(f"{lane} probe failed")


def judge(effort):
    directory = OUT / f"judge-{effort}" / "attempt-1"
    directory.mkdir(parents=True, exist_ok=False)
    schema = runner.judge_schema()
    (directory / "schema.json").write_text(json.dumps(schema, indent=2))
    output = directory / "output.json"
    prompt = "Schema probe only. For Candidates A through F use score 50, rationale probe, issues 1 through 8 correct with explanation probe, no findings. Preference Candidate A. Rank A through F. Comparison probe."
    with tempfile.TemporaryDirectory(prefix="altbench-vrp-stability-probe-") as temp_directory:
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", f'model_reasoning_effort="{effort}"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str((directory / "schema.json").resolve()), "--output-last-message", str(output.resolve()), "-"]
        began = time.monotonic()
        result = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temp_directory)
    (directory / "stdout.txt").write_text(result.stdout)
    (directory / "stderr.txt").write_text(result.stderr)
    value = json.loads(output.read_text()) if output.exists() else {}
    passed = result.returncode == 0 and set(value.get("candidates", {})) == set(runner.LABELS) and value.get("ranking") == list(runner.LABELS)
    record = {"kind": "judge_schema_probe", "provider": "chatgpt", "model": "gpt-5.6-sol", "effort": effort, "attempt": 1, "neutral_directory": True, "returncode": result.returncode, "status": "pass" if passed else "error", "schema_sha256": sha256((directory / "schema.json").read_bytes()).hexdigest(), "latency_ms": round((time.monotonic() - began) * 1000, 3)}
    add(record)
    print(json.dumps(record), flush=True)
    if not passed:
        raise RuntimeError("judge probe failed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", choices=("luna", "gemini", "judge-medium", "judge-high", "all"), default="all")
    args = parser.parse_args()
    if OUT.exists():
        raise RuntimeError("probe folder exists")
    load_playmaker_provider_env()
    if args.target in ("luna", "all"):
        candidate("luna")
    if args.target in ("gemini", "all"):
        candidate("gemini")
    if args.target in ("judge-medium", "all"):
        judge("medium")
    if args.target in ("judge-high", "all"):
        judge("high")


if __name__ == "__main__":
    main()
