#!/usr/bin/env python3
"""Retry only the interrupted frozen FCRAAN01-N5 reference build."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import time


ROOT = Path(__file__).resolve().parents[3]
TARGET = Path(__file__).resolve().parent
CELL = "reference_builder:FCRAAN01-N5"
MODEL = "gpt-5.6-sol"
EFFORT = "high"
EXPECTED_PROMPT_SHA256 = "5e03f76bbdce528ad6d3730d4db9d01d29a561ad20d075bfc31d03fc95eebe95"
TIMEOUT_SECONDS = 420


def digest_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def append_log(row: dict[str, object]) -> None:
    path = TARGET / "corpus-build-calls-v1.jsonl"
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")


def main() -> None:
    preflight = json.loads(
        (TARGET / "validation/corpus-build-preflight-v1.json").read_text(encoding="utf-8")
    )
    if preflight["status"] != "pass":
        raise RuntimeError("corpus preflight is not passing")

    attempt_one = TARGET / "corpus-build/reference-builder/FCRAAN01-N5/attempt-1"
    attempt_two = TARGET / "corpus-build/reference-builder/FCRAAN01-N5/attempt-2"
    if attempt_two.exists():
        raise RuntimeError("attempt-2 already exists")
    prompt = (attempt_one / "input.txt").read_bytes()
    if digest_bytes(prompt) != EXPECTED_PROMPT_SHA256:
        raise RuntimeError("frozen N5 prompt hash changed")

    attempt_two.mkdir(parents=True, exist_ok=False)
    (attempt_two / "input.txt").write_bytes(prompt)
    output = attempt_two / "output.json"
    schema = (TARGET / "input/reference-builder-schema-v1.json").resolve()
    command = [
        "codex",
        "exec",
        "--model",
        MODEL,
        "-c",
        f'model_reasoning_effort="{EFFORT}"',
        "--ephemeral",
        "--skip-git-repo-check",
        "--sandbox",
        "read-only",
        "--output-schema",
        str(schema),
        "--output-last-message",
        str(output.resolve()),
        "-",
    ]
    began = time.monotonic()
    try:
        with tempfile.TemporaryDirectory(prefix="altbench-fcra-n5-retry-") as temporary:
            completed = subprocess.run(
                command,
                input=prompt.decode("utf-8"),
                text=True,
                capture_output=True,
                cwd=temporary,
                timeout=TIMEOUT_SECONDS,
            )
        stdout = completed.stdout
        stderr = completed.stderr
        returncode = completed.returncode
        error = None
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode("utf-8", errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode("utf-8", errors="replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        returncode = 124
        error = f"bounded retry timed out after {TIMEOUT_SECONDS} seconds"

    (attempt_two / "stdout.txt").write_text(stdout, encoding="utf-8")
    (attempt_two / "stderr.txt").write_text(stderr, encoding="utf-8")
    row: dict[str, object] = {
        "artifact_dir": str(attempt_two.relative_to(ROOT)),
        "attempt": 2,
        "cell_key": CELL,
        "effort": EFFORT,
        "latency_ms": round((time.monotonic() - began) * 1000, 3),
        "model": MODEL,
        "prompt_sha256": EXPECTED_PROMPT_SHA256,
        "provider": "chatgpt",
        "returncode": returncode,
    }
    if returncode == 0 and output.exists() and output.stat().st_size:
        value = json.loads(output.read_text(encoding="utf-8"))
        if value["question_id"] != "FCRAAN01-N5":
            raise RuntimeError("retry returned the wrong question identity")
        if value["review_status"] != "experimental_coverage_only":
            raise RuntimeError("retry changed the frozen review status")
        row.update({"status": "complete", "output_sha256": digest_bytes(output.read_bytes())})
        append_log(row)
        value["generation"] = row
        (TARGET / "private/reference-records/FCRAAN01-N5.json").write_text(
            json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(json.dumps(row, indent=2))
        return

    row.update({"status": "error", "error": error or stderr[-1600:]})
    append_log(row)
    print(json.dumps(row, indent=2))
    raise RuntimeError(str(row["error"]))


if __name__ == "__main__":
    main()
