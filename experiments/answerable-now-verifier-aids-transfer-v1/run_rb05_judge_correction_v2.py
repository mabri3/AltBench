"""Replace only the two RB-05 judgments after a narrow evaluator-scope failure."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time


HERE = Path(__file__).resolve().parent
RUNNER = HERE / "run_answerable_now_v1.py"
RULE = """RB-05 EVALUATOR BOUNDARY
For this RB-05 judgment, § 1002.12 and every legal retention duration are outside the scored universe. They must have zero effect on every dimension, finding, comparison, and rank. Some neutral candidates accurately say that this law was not in their packet. Do not call that a legal error or source defect. Do not mention § 1002.12, a 25-month period, or a retention subsection in your output. Item 8 requires practical preservation of the decision and reason record, plus the other listed product steps. A candidate can satisfy that preservation element without giving a legal retention period.

"""


def module():
    spec = importlib.util.spec_from_file_location("answerable_now_runner_v1", RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frozen runner")
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=("luna", "gemini"), required=True)
    args = parser.parse_args()
    runner = module()
    frozen = runner.load_frozen()
    question = "RB-05"
    lane = args.lane
    key = f"{lane}:{question}:judge"
    mapping = frozen["schedule"][f"{lane}:{question}"]["label_map"]
    candidate_state = runner.latest(runner.manifest(lane))
    answers = {}
    for condition in frozen["conditions"]:
        dose, arm = condition.split(":")
        record = candidate_state[f"{lane}:{question}:{dose}:{arm}:revision"]
        answers[condition] = runner.answer_from(record)
    prompt = RULE + runner.judge_prompt(frozen, question, mapping, answers)
    schema = runner.judge_schema()
    manifest_path = runner.judge_manifest(lane)

    for attempt in range(1, 4):
        artifact_dir = HERE / "run-v1-rb05-judge-correction-v2" / lane / question / "judge" / f"attempt-{attempt}"
        artifact_dir.mkdir(parents=True, exist_ok=False)
        schema_path = artifact_dir / "schema.json"
        output_path = artifact_dir / "output.json"
        schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        (artifact_dir / "input.txt").write_text(prompt, encoding="utf-8")
        started = {
            "cell_key": key,
            "status": "started",
            "lane": lane,
            "question": question,
            "attempt": attempt,
            "correction": "rb05-evaluator-correction-v2",
            "mapping": mapping,
            "answer_sha256": {condition: runner.text_digest(answer) for condition, answer in answers.items()},
            "prompt_sha256": runner.text_digest(prompt),
        }
        runner.append(manifest_path, started)
        command = [
            "codex", "exec", "--model", "gpt-5.6-sol", "-c",
            'model_reasoning_effort="medium"', "--ephemeral",
            "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-schema", str(schema_path.resolve()),
            "--output-last-message", str(output_path.resolve()), "-",
        ]
        with tempfile.TemporaryDirectory(prefix="altbench-neutral-rb05-judge-") as temporary:
            began = time.monotonic()
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            raw = output_path.read_text(encoding="utf-8")
            lowered = raw.casefold()
            prohibited = ("1002.12", "25-month", "25 month", "retention subsection")
            if any(term in lowered for term in prohibited):
                raise RuntimeError("judge used excluded RB-05 retention law")
            normalized = runner.normalize_judgment(json.loads(raw), mapping)
            record = {
                **started,
                "status": "complete",
                **normalized,
                "returncode": completed.returncode,
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact_dir.relative_to(runner.REPO)),
            }
        except Exception as exc:
            record = {
                **started,
                "status": "judge_error",
                "error": f"{type(exc).__name__}: {exc}",
                "returncode": completed.returncode,
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact_dir.relative_to(runner.REPO)),
            }
        runner.append(manifest_path, record)
        print("RB05_JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "complete":
            return
        if attempt < 3:
            time.sleep(2 ** attempt)
    runner.append(manifest_path, {**record, "status": "technical_exhausted"})


if __name__ == "__main__":
    main()

