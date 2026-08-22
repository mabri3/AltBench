"""Run updated candidates and blind six-answer same-judge comparisons."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/jit-revision-v16-answerable-rest-v1/run_experiment_v1.py"
spec = importlib.util.spec_from_file_location("jit_v16_runner", PRIOR)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load prior runner")
base = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = base
spec.loader.exec_module(base)
base.HERE = HERE

QUESTIONS = base.QUESTIONS
LANES = base.LANES
WEIGHTS = base.WEIGHTS
ARMS = (
    "new_luna_jit", "new_gemini_jit", "old_luna_jit",
    "old_gemini_jit", "prior_control", "prior_isolated",
)
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDEF")
digest = base.digest
text_digest = base.text_digest
append = base.append
latest = base.latest
read_record = base.read_record
request_for = base.request_for
question_block = base.question_block
parse_answer = base.parse_answer


def load_frozen() -> dict[str, Any]:
    return base.load_frozen()


def score_schema() -> dict[str, Any]:
    return base.score_schema()


def judge_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    old_arms, old_labels = base.ARMS, base.LABELS
    try:
        base.ARMS, base.LABELS = ARMS, LABELS
        schema = base.judge_schema(frozen, qid)
        schema["properties"]["ranking"]["minItems"] = len(ARMS)
        schema["properties"]["ranking"]["maxItems"] = len(ARMS)
        return schema
    finally:
        base.ARMS, base.LABELS = old_arms, old_labels


def answer_texts(frozen: Mapping[str, Any], qid: str) -> dict[str, str] | None:
    values: dict[str, str] = {}
    for lane, arm in (("luna", "new_luna_jit"), ("gemini", "new_gemini_jit")):
        record = latest(HERE / f"candidate-manifest-{lane}-v1.jsonl").get(f"{lane}:{qid}:revision")
        if not record or record.get("status") != "answered":
            return None
        values[arm] = (ROOT / record["artifact_dir"] / "answer.md").read_text()
    values["old_luna_jit"] = read_record(frozen["old_jit_answers"][qid]["luna"])
    values["old_gemini_jit"] = read_record(frozen["old_jit_answers"][qid]["gemini"])
    values["prior_control"] = read_record(frozen["prior_answers"][qid]["control"])
    values["prior_isolated"] = read_record(frozen["prior_answers"][qid]["isolated"])
    return values


def judge_prompt(frozen: Mapping[str, Any], qid: str, answers: Mapping[str, str]) -> str:
    mapping = frozen["schedule"][qid]["label_map"]
    required = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["required_items"][qid], 1))
    guards = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["critical_guards"][qid], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[arm]}" for label, arm in mapping.items())
    return f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, prompt, treatment, experiment, runtime, or token identity. Use only this question's fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

For each candidate, return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the best candidate or tie and rank all six labels.

{question_block(frozen, qid)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{read_record(frozen['packets'][qid]).rstrip()}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""


def normalize_judgment(value: Mapping[str, Any], frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    mapping = frozen["schedule"][qid]["label_map"]
    reverse = {label: arm for label, arm in mapping.items()}
    if set(value["candidates"]) != set(LABELS) or set(value["ranking"]) != set(LABELS):
        raise RuntimeError("invalid judge labels")
    profiles: dict[str, Any] = {}
    for label, arm in mapping.items():
        profile = value["candidates"][label]
        if [x["index"] for x in profile["required_items"]] != list(range(1, len(frozen["required_items"][qid]) + 1)):
            raise RuntimeError("invalid required-item indexes")
        if [x["index"] for x in profile["critical_guards"]] != list(range(1, len(frozen["critical_guards"][qid]) + 1)):
            raise RuntimeError("invalid guard indexes")
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        profiles[arm] = profile
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {"profiles": profiles, "preference": preference, "ranking": [reverse[x] for x in value["ranking"]], "comparison": value["comparison"]}


def run_judge(frozen: Mapping[str, Any], qid: str) -> dict[str, Any] | None:
    answers = answer_texts(frozen, qid)
    if answers is None:
        return None
    manifest = HERE / "judge-manifest-sol-v1.jsonl"
    key = f"sol:{qid}:judge"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    prompt = judge_prompt(frozen, qid, answers)
    for attempt in range(1, 4):
        artifact = HERE / "run-v1" / "judge" / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path, output_path = artifact / "schema.json", artifact / "output.json"
        schema_path.write_text(json.dumps(judge_schema(frozen, qid), indent=2) + "\n")
        (artifact / "input.txt").write_text(prompt)
        started = {"cell_key": key, "status": "started", "question": qid, "attempt": attempt,
                   **frozen["judge"], "mapping": frozen["schedule"][qid]["label_map"],
                   "answer_sha256": {arm: text_digest(answer) for arm, answer in answers.items()},
                   "prompt_sha256": text_digest(prompt)}
        append(manifest, started)
        command = ["codex", "exec", "--model", frozen["judge"]["model"], "-c",
                   'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check",
                   "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()),
                   "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f"altbench-jit-v17-{qid.lower()}-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            normalized = normalize_judgment(json.loads(output_path.read_text()), frozen, qid)
            record = {**started, "status": "complete", **normalized,
                      "returncode": completed.returncode,
                      "latency_ms": round((time.monotonic() - began) * 1000, 3),
                      "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}",
                      "returncode": completed.returncode, "retryable": completed.returncode != 0,
                      "latency_ms": round((time.monotonic() - began) * 1000, 3),
                      "artifact_dir": str(artifact.relative_to(ROOT))}
        append(manifest, record)
        print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "complete":
            return record
        if record.get("retryable") and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**record, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def parallel(calls: list[tuple[Any, ...]], fn: Any, workers: int) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(fn, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all"), default="all")
    args = parser.parse_args()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    frozen = load_frozen()
    base.load_playmaker_provider_env()
    if args.phase in {"candidates", "all"}:
        base.run_candidates(frozen)
    if args.phase in {"judge", "all"}:
        parallel([(frozen, qid) for qid in QUESTIONS], run_judge, 4)


if __name__ == "__main__":
    main()
