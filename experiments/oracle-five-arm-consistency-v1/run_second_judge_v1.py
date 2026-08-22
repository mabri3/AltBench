"""Run the predeclared Sol High judgment set only when the close-result trigger fires."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any

import run_oracle_consistency_v1 as runner


HERE = Path(__file__).resolve().parent
REPO = Path(__file__).resolve().parents[2]


def second_manifest(lane: str) -> Path:
    return HERE / f"judge-manifest-second-{lane}-v1.jsonl"


def run_lane(lane: str, recovery: bool = False) -> None:
    analysis = json.loads((HERE / "analysis-v1.json").read_text(encoding="utf-8"))
    if not analysis["primary"]["second_judge_triggered"]:
        raise RuntimeError("second judge did not trigger")
    frozen = runner.base.load_frozen()
    candidates = runner.base.latest(runner.base.manifest(lane))
    path = second_manifest(lane)
    prior = runner.base.latest(path)
    for question in runner.QUESTIONS:
        key = f"{lane}:{question}:judge"
        old = prior.get(key)
        if old and old.get("status") == "complete":
            print(f"SKIP {key}", flush=True)
            continue
        if old and old.get("status") == "technical_exhausted" and not recovery:
            print(f"SKIP_EXHAUSTED {key}", flush=True)
            continue
        mapping = frozen["schedule"][f"{lane}:{question}"]["second_label_map"]
        answers: dict[str, str] = {}
        for condition in frozen["conditions"]:
            dose, arm = condition.split(":")
            record = candidates.get(f"{lane}:{question}:{dose}:{arm}:revision")
            if not record or record.get("status") != "answered":
                print(f"NO_SECOND_JUDGE {key}; missing {condition}", flush=True)
                answers = {}
                break
            answers[condition] = runner.base.answer_from(record)
        if not answers:
            continue
        prompt = runner.judge_prompt(frozen, question, mapping, answers)
        start_attempt = int(old.get("attempt", 0)) + 1 if old else 1
        maximum = start_attempt if recovery else 3
        for attempt in range(start_attempt, maximum + 1):
            artifact_dir = (
                HERE / "run-v1" / lane / question / "judge-second" / f"attempt-{attempt}"
            )
            artifact_dir.mkdir(parents=True, exist_ok=False)
            schema_path = artifact_dir / "schema.json"
            output_path = artifact_dir / "output.json"
            schema_path.write_text(
                json.dumps(runner.judge_schema(), indent=2) + "\n", encoding="utf-8"
            )
            (artifact_dir / "input.txt").write_text(prompt, encoding="utf-8")
            started: dict[str, Any] = {
                "cell_key": key,
                "status": "started",
                "lane": lane,
                "question": question,
                "attempt": attempt,
                "judge_model": "gpt-5.6-sol",
                "judge_effort": "high",
                "blind_environment": "neutral_temp",
                "mapping": mapping,
                "answer_sha256": {
                    condition: runner.base.text_digest(answer)
                    for condition, answer in answers.items()
                },
                "prompt_sha256": runner.base.text_digest(prompt),
            }
            runner.base.append(path, started)
            with tempfile.TemporaryDirectory(prefix="altbench-neutral-second-judge-") as temporary:
                command = [
                    "codex",
                    "exec",
                    "--model",
                    "gpt-5.6-sol",
                    "-c",
                    'model_reasoning_effort="high"',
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
                completed = subprocess.run(
                    command, input=prompt, text=True, capture_output=True, cwd=temporary
                )
            (artifact_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
            (artifact_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
            try:
                if completed.returncode != 0 or not output_path.exists():
                    raise RuntimeError(f"Sol returned {completed.returncode}")
                normalized = runner.normalize_judgment(
                    json.loads(output_path.read_text(encoding="utf-8")), mapping
                )
                record = {
                    **started,
                    "status": "complete",
                    **normalized,
                    "returncode": completed.returncode,
                    "latency_ms": round((time.monotonic() - began) * 1000, 3),
                    "artifact_dir": str(artifact_dir.relative_to(REPO)),
                }
            except Exception as exc:
                record = {
                    **started,
                    "status": "judge_error",
                    "error": f"{type(exc).__name__}: {exc}",
                    "returncode": completed.returncode,
                    "latency_ms": round((time.monotonic() - began) * 1000, 3),
                    "artifact_dir": str(artifact_dir.relative_to(REPO)),
                }
            runner.base.append(path, record)
            prior[key] = record
            print("SECOND_JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
            if record["status"] == "complete":
                break
            if attempt < maximum:
                time.sleep(2 ** min(attempt, 3))
        if prior[key]["status"] != "complete":
            exhausted = {**prior[key], "status": "technical_exhausted"}
            runner.base.append(path, exhausted)
            prior[key] = exhausted


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=runner.base.LANES, required=True)
    parser.add_argument("--recover", action="store_true")
    args = parser.parse_args()
    run_lane(args.lane, recovery=args.recover)


if __name__ == "__main__":
    main()
