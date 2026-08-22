"""Freeze, preflight, and score the exact JIT version 7 final once."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
V7 = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/jit-branch-map-account-smoke-v5/score_final_v1.py"
spec = importlib.util.spec_from_file_location("jit_v5_scorer", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load frozen scorer")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
base.ROOT = ROOT
base.V5 = V7
base.HERE = V7 / "sol-score-v1"
base.ANSWER = V7 / "run-v1/luna/W1C-ACCOUNT/exact/jit/revision/attempt-1/answer.md"


def prepare() -> None:
    base.prepare()
    path = base.HERE / "freeze-manifest-v1.json"
    frozen = json.loads(path.read_text())
    frozen["v7_freeze_sha256"] = frozen.pop("v5_freeze_sha256")
    path.write_text(json.dumps(frozen, indent=2) + "\n")


def check() -> None:
    frozen = json.loads((base.HERE / "freeze-manifest-v1.json").read_text())
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"} or frozen["expected_calls"] != {"sol_successes": 1, "candidate_successes": 0}:
        raise RuntimeError("model or count mismatch")
    if base.digest(base.ANSWER) != frozen["answer"]["sha256"] or base.digest(V7 / "freeze-manifest-v1.json") != frozen["v7_freeze_sha256"]:
        raise RuntimeError("frozen answer or run changed")
    if base.text_digest((base.HERE / "prompt-v1.txt").read_text()) != frozen["prompt_sha256"] or base.digest(base.HERE / "judge-schema-v1.json") != frozen["schema_sha256"]:
        raise RuntimeError("prompt or schema changed")
    if (base.HERE / "judge-manifest-sol-v1.jsonl").exists() or (base.HERE / "run-v1").exists():
        raise RuntimeError("score output exists")
    print(json.dumps({"status": "PASS", "answer_exact": True, "authority_exact": True, "judge_exact": True, "candidate_calls": 0, "planned_sol_successes": 1, "outputs_absent": True}, indent=2))


def run() -> None:
    frozen = json.loads((base.HERE / "freeze-manifest-v1.json").read_text())
    prompt_text = (base.HERE / "prompt-v1.txt").read_text()
    for attempt in range(1, 4):
        artifact = base.HERE / "run-v1" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        output = artifact / "output.json"
        started = {"cell_key": "sol:W1C-ACCOUNT:jit-v7-score", "status": "started", "attempt": attempt}
        base.append(started)
        began = time.monotonic()
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str((base.HERE / "judge-schema-v1.json").resolve()), "--output-last-message", str(output.resolve()), "-"]
        with tempfile.TemporaryDirectory(prefix="altbench-jit-v7-score-") as temporary:
            completed = subprocess.run(command, input=prompt_text, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        try:
            if completed.returncode != 0 or not output.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}: {completed.stderr[-500:]}")
            value = json.loads(output.read_text())
            profile = value["candidate"]
            if [x["index"] for x in profile["required_items"]] != list(range(1, 7)) or [x["index"] for x in profile["critical_guards"]] != list(range(1, 5)):
                raise RuntimeError("invalid item indexes")
            aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in base.WEIGHTS.items()), 3)
            record = {**started, "status": "complete", "aggregate": aggregate, "profile": profile, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        base.append(record)
        print("SCORE_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "complete":
            (base.HERE / "analysis-v1.json").write_text(json.dumps(record, indent=2) + "\n")
            return
        if base.retryable(record.get("error", "")) and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        raise RuntimeError(record.get("error", "score failed"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "check", "run"))
    args = parser.parse_args()
    {"prepare": prepare, "check": check, "run": run}[args.phase]()


if __name__ == "__main__":
    main()
