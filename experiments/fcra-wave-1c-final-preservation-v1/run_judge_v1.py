"""Blindly compare the final-preservation answer with the frozen prior answer."""
from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OLD = ROOT / "experiments/fcra-wave-1c-isolated-paths-v1"
QUESTION = "W1C-COUNTEROFFER"

spec = importlib.util.spec_from_file_location("oldrun", OLD / "run_isolated_paths_v1.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
frozen = old.load_frozen()


def run(lane: str) -> None:
    prior_answer = (OLD / "run-v1" / lane / QUESTION / "treatment/revision/attempt-1/answer.md").read_text()
    new_answer = (HERE / "run-v1" / lane / QUESTION / "final_verification/attempt-1/answer.md").read_text()
    mapping = {"Candidate A": "prior", "Candidate B": "better"} if lane == "luna" else {"Candidate A": "better", "Candidate B": "prior"}
    answers = {"prior": prior_answer, "better": new_answer}
    prompt = old.judge_prompt(frozen, QUESTION, mapping, answers)
    artifact_dir = HERE / "run-v1" / lane / QUESTION / "judge/attempt-1"
    artifact_dir.mkdir(parents=True, exist_ok=False)
    schema_path = artifact_dir / "schema.json"
    output_path = artifact_dir / "output.json"
    schema_path.write_text(json.dumps(old.v3.judge_schema(), indent=2) + "\n")
    (artifact_dir / "input.txt").write_text(prompt)
    with tempfile.TemporaryDirectory(prefix="altbench-final-preservation-judge-") as temporary:
        command = [
            "codex", "exec", "--model", "gpt-5.6-sol",
            "-c", 'model_reasoning_effort="medium"', "--ephemeral",
            "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-schema", str(schema_path.resolve()),
            "--output-last-message", str(output_path.resolve()), "-",
        ]
        began = time.monotonic()
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
    (artifact_dir / "stdout.txt").write_text(completed.stdout)
    (artifact_dir / "stderr.txt").write_text(completed.stderr)
    if completed.returncode != 0 or not output_path.exists():
        raise RuntimeError(f"Sol returned {completed.returncode}: {completed.stderr[-1000:]}")
    judgment = old.v3.normalize_judgment(json.loads(output_path.read_text()), mapping)
    record = {
        "schema_version": 1,
        "lane": lane,
        "question": QUESTION,
        "mapping": mapping,
        "latency_ms": round((time.monotonic() - began) * 1000, 3),
        "judgment": judgment,
    }
    (artifact_dir / "normalized.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=("luna", "gemini"), required=True)
    run(parser.parse_args().lane)
