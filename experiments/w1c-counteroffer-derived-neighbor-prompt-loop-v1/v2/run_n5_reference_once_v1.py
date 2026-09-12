#!/usr/bin/env python3
"""Run the one authorized bounded N5 reference-builder attempt."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[3]
TARGET = Path(__file__).resolve().parent
RUNNER = ROOT / "experiments/derived-neighbor-prompt-loop-runner-v1.py"
QID = "W1CCOUNTEROFFER-N5"
TIMEOUT_SECONDS = 1800


def load_runner():
    spec = importlib.util.spec_from_file_location("counteroffer_runner", RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load shared runner")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    runner = load_runner()
    loop = runner.Loop(TARGET)
    loop.check_corpus()
    questions = {row["id"]: row for row in runner.read_json(TARGET / "input/questions.json")["questions"]}
    derivations = {row["id"]: row for row in runner.read_json(TARGET / "private/derivation-manifest.json")["questions"]}
    prompt = loop.reference_prompt(questions[QID], derivations[QID])
    artifact = TARGET / "corpus-build/reference-builder" / QID / "attempt-1"
    artifact.mkdir(parents=True, exist_ok=False)
    output = artifact / "output.json"
    (artifact / "input.txt").write_text(prompt, encoding="utf-8")
    command = [
        "codex", "exec", "--model", runner.GENERATOR["model"],
        "-c", f'model_reasoning_effort="{runner.GENERATOR["effort"]}"',
        "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
        "--output-schema", str((TARGET / "input/reference-builder-schema-v1.json").resolve()),
        "--output-last-message", str(output.resolve()), "-",
    ]
    began = time.monotonic()
    try:
        with tempfile.TemporaryDirectory(prefix="altbench-counteroffer-n5-") as temporary:
            completed = subprocess.run(
                command, input=prompt, text=True, capture_output=True,
                cwd=temporary, timeout=TIMEOUT_SECONDS,
            )
        stdout, stderr, returncode = completed.stdout, completed.stderr, completed.returncode
        error = None
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout or ""
        stderr = exc.stderr or ""
        if isinstance(stdout, bytes):
            stdout = stdout.decode("utf-8", errors="replace")
        if isinstance(stderr, bytes):
            stderr = stderr.decode("utf-8", errors="replace")
        returncode, error = 124, f"bounded timeout after {TIMEOUT_SECONDS} seconds"
    (artifact / "stdout.txt").write_text(stdout, encoding="utf-8")
    (artifact / "stderr.txt").write_text(stderr, encoding="utf-8")
    row = {
        "cell_key": f"reference_builder:{QID}", "attempt": 1,
        "returncode": returncode, "prompt_sha256": runner.text_digest(prompt),
        "latency_ms": round((time.monotonic() - began) * 1000, 3),
        **runner.GENERATOR, "artifact_dir": str(artifact.relative_to(ROOT)),
        "bounded_timeout_seconds": TIMEOUT_SECONDS,
    }
    if returncode == 0 and output.exists() and output.read_text(encoding="utf-8").strip():
        value = runner.read_json(output)
        if value["question_id"] != QID or value["review_status"] != "experimental_coverage_only":
            error = "reference identity or review state changed"
        else:
            row.update({"status": "complete", "output_sha256": runner.digest(output)})
            runner.append_jsonl(TARGET / "corpus-build-calls-v1.jsonl", row)
            runner.write_json(TARGET / "private/reference-records" / f"{QID}.json", {**value, "generation": row})
            return 0
    row.update({"status": "error", "error": error or stderr[-1600:] or "no nonempty output"})
    runner.append_jsonl(TARGET / "corpus-build-calls-v1.jsonl", row)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
