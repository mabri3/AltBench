"""Run the frozen three-question Wave 1C v2 VALL smoke."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Mapping

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RUN_ROOT = HERE / "run-v1"
MANIFEST = HERE / "run-manifest-v1.jsonl"
PREFIX = "fcra-wave-1c-combined-vall-v2"


def digest_text(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def append(record: Mapping[str, Any]) -> None:
    with MANIFEST.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True) + "\n")


def states() -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    if MANIFEST.exists():
        for line in MANIFEST.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                result[item["cell_key"]] = item
    return result


def read(path: str | Path) -> str:
    return (ROOT / path).read_text(encoding="utf-8") if not Path(path).is_absolute() else Path(path).read_text(encoding="utf-8")


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    for relative, expected in frozen["frozen_artifacts"].items():
        if sha256((ROOT / relative).read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    return frozen


def parse_field(raw: str, field: str) -> tuple[str | None, bool, list[str]]:
    errors: list[str] = []
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        value = None
        errors.append(f"invalid JSON: {exc}")
    text = value.get(field) if isinstance(value, Mapping) else None
    if not isinstance(text, str) or not text.strip():
        text = raw.strip() or None
        errors.append(f"missing non-empty {field}")
    return (text.strip() if text else None), not errors, errors


def retryable(exc: Exception) -> bool:
    value = f"{type(exc).__name__}: {exc}".casefold()
    return any(token in value for token in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit"))


def messages(frozen: Mapping[str, Any], question_id: str, stage: str, draft: str | None = None, ledger: str | None = None) -> list[dict[str, str]]:
    core = read("prompts/core.md").rstrip()
    matter = frozen["questions"][question_id]
    question = matter["question"]
    facts = "\n".join(f"- {fact}" for fact in matter["facts"])
    if stage == "draft":
        user = f"""{read(HERE / 'draft-prompt-v1.md').rstrip()}

QUESTION
{question}

FIXED FACTS
{facts}

Return the complete draft in `answer`."""
    else:
        packet = read(frozen["combined_packets"][question_id]["path"]).rstrip()
        stage_prompt = read(HERE / f"{stage}-prompt-v1.md").rstrip()
        ledger_block = "" if stage == "verifier" else f"\n\nVERIFIER LEDGER\n{ledger or '[Verifier unavailable after the frozen retry; independently verify every issue.]'}"
        output_instruction = "Return `findings` and `summary`." if stage == "verifier" else "Return the complete final answer in `answer`."
        user = f"""{stage_prompt}

QUESTION
{question}

FIXED FACTS
{facts}

EXACT STORED SOURCE-FREE DRAFT
{draft}
{ledger_block}

COMBINED CANDIDATE PACKET
{packet}

{output_instruction}"""
    return [{"role": "system", "content": core}, {"role": "user", "content": user}]


def candidate_call(frozen: Mapping[str, Any], question_id: str, stage: str, call_messages: list[dict[str, str]], prior: dict[str, dict[str, Any]]) -> dict[str, Any]:
    key = f"{PREFIX}:{question_id}:{stage}"
    old = prior.get(key)
    if old and old.get("status") in {"answered", "no_answer"}:
        return old
    schema_path = HERE / ("verifier-schema-v1.json" if stage == "verifier" else "answer-schema-v1.json")
    schema = json.loads(schema_path.read_text())
    field = "summary" if stage == "verifier" else "answer"
    attempt = 1
    model = build_model_client(ModelChoice(**frozen["candidate"]))
    while True:
        artifact_dir = RUN_ROOT / question_id / stage / f"attempt-{attempt}"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        (artifact_dir / "messages.json").write_text(json.dumps(call_messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        started = {"cell_key": key, "kind": "candidate", "question_id": question_id, "stage": stage, "attempt": attempt, "status": "started", "message_sha256": digest_text(json.dumps(call_messages, sort_keys=True)), "input_characters": sum(len(x["content"]) for x in call_messages)}
        append(started)
        began = time.monotonic()
        try:
            result = model.call(call_messages, schema=schema)
            raw = result.text or ""
            (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
            if stage == "verifier":
                usable = raw.strip() or None
                valid = False
                errors: list[str] = []
                try:
                    value = json.loads(raw)
                    usable = json.dumps(value, indent=2, ensure_ascii=False) if isinstance(value, Mapping) else usable
                    valid = isinstance(value, Mapping) and isinstance(value.get("findings"), list) and isinstance(value.get("summary"), str)
                    if not valid:
                        errors.append("verifier wrapper missing findings or summary")
                except json.JSONDecodeError as exc:
                    errors.append(f"invalid JSON: {exc}")
            else:
                usable, valid, errors = parse_field(raw, field)
            if usable:
                (artifact_dir / "output.md").write_text(usable, encoding="utf-8")
            record = {**started, "status": "answered" if usable else "no_answer", "schema_valid": valid, "parse_errors": errors, "output_sha256": digest_text(usable) if usable else None, "output_words": len(usable.split()) if usable else 0, "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable": retryable(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        append(record)
        prior[key] = record
        print("CANDIDATE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "provider_error" and record.get("retryable") and attempt <= frozen["retry"]["transient_provider_retry_limit"]:
            attempt += 1
            continue
        return record


def output(record: Mapping[str, Any]) -> str | None:
    if record.get("status") != "answered":
        return None
    path = ROOT / record["artifact_dir"] / "output.md"
    value = path.read_text(encoding="utf-8")
    if digest_text(value) != record["output_sha256"]:
        raise RuntimeError(f"output changed: {record['cell_key']}")
    return value


def run_candidates(frozen: Mapping[str, Any]) -> None:
    load_playmaker_provider_env()
    prior = states()
    for question_id in frozen["questions"]:
        draft_record = candidate_call(frozen, question_id, "draft", messages(frozen, question_id, "draft"), prior)
        draft = output(draft_record)
        if not draft:
            print(f"NO_DRAFT {question_id}", flush=True)
            continue
        verifier_record = candidate_call(frozen, question_id, "verifier", messages(frozen, question_id, "verifier", draft=draft), prior)
        ledger = output(verifier_record)
        candidate_call(frozen, question_id, "revision", messages(frozen, question_id, "revision", draft=draft, ledger=ledger), prior)


def judge_prompt(frozen: Mapping[str, Any], question_id: str, answer: str) -> str:
    control = frozen["evaluator_controls"][question_id]
    required = "\n".join(f"{i}. {item}" for i, item in enumerate(control["required_items"], 1))
    guards = "\n".join(f"{i}. {item}" for i, item in enumerate(control["critical_guards"], 1))
    matter = frozen["questions"][question_id]
    packet = read(frozen["combined_packets"][question_id]["path"])
    return f"""You are the isolated legal-work grader. Candidate identity is hidden. Score Candidate A only from the fixed facts and supplied authority. Teaching aids are not authority. Do not research or use law absent from the supplied packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and rationale.

Return every required item exactly once and in index order with status correct, partial, incorrect, or not_addressed. Return every critical guard exactly once and in index order with passed or breached plus exact answer text. Also record material errors, material omissions, unsupported/mismatched/missing citations, invented or changed facts, unstated assumptions, product decision and control indicators, the most important uncertainty, and judge uncertainty.

QUESTION
{matter['question']}

FIXED FACTS
{json.dumps(matter['facts'], indent=2)}

REQUIRED ITEMS
{required}

CRITICAL GUARDS
{guards}

SUPPLIED CANDIDATE-VISIBLE AUTHORITY AND AIDS
{packet}

CANDIDATE A
{answer}
"""


def run_judges(frozen: Mapping[str, Any]) -> None:
    prior = states()
    schema_path = HERE / "judge-schema-v1.json"
    for question_id in frozen["questions"]:
        key = f"{PREFIX}:{question_id}:judge"
        if prior.get(key, {}).get("status") == "complete":
            continue
        revision = prior.get(f"{PREFIX}:{question_id}:revision", {})
        answer = output(revision)
        if not answer:
            print(f"NO_REVISION {question_id}; not scored", flush=True)
            continue
        prompt = judge_prompt(frozen, question_id, answer)
        for attempt in (1, 2):
            artifact_dir = RUN_ROOT / question_id / "judge" / f"attempt-{attempt}"
            artifact_dir.mkdir(parents=True, exist_ok=True)
            output_path = artifact_dir / "judgment.json"
            (artifact_dir / "prompt.txt").write_text(prompt, encoding="utf-8")
            started = {"cell_key": key, "kind": "judge", "question_id": question_id, "attempt": attempt, "status": "started", "prompt_sha256": digest_text(prompt), "answer_sha256": digest_text(answer), "input_characters": len(prompt)}
            append(started)
            began = time.monotonic()
            with tempfile.TemporaryDirectory(prefix="altbench-wave1c-judge-") as temp_dir:
                command = ["codex", "exec", "--model", frozen["judge"]["model"], "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
                try:
                    completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temp_dir, timeout=900)
                    (artifact_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
                    (artifact_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
                    if completed.returncode != 0 or not output_path.exists():
                        raise RuntimeError(f"Sol returned {completed.returncode}")
                    value = json.loads(output_path.read_text(encoding="utf-8"))
                    expected_items = len(frozen["evaluator_controls"][question_id]["required_items"])
                    expected_guards = len(frozen["evaluator_controls"][question_id]["critical_guards"])
                    if [x["index"] for x in value["required_items"]] != list(range(1, expected_items + 1)):
                        raise RuntimeError("required-item indexes mismatch")
                    if [x["index"] for x in value["critical_guards"]] != list(range(1, expected_guards + 1)):
                        raise RuntimeError("critical-guard indexes mismatch")
                    scores = {name: float(item["score"]) for name, item in value["dimensions"].items()}
                    aggregate = round(sum(scores[name] * frozen["weights"][name] for name in scores), 3)
                    record = {**started, "status": "complete", "aggregate": aggregate, "scores": scores, "judgment": value, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
                except Exception as exc:
                    record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
            append(record)
            prior[key] = record
            print("JUDGE " + json.dumps(record, sort_keys=True), flush=True)
            if record["status"] == "complete" or attempt == 2:
                break


def preflight(frozen: Mapping[str, Any]) -> None:
    if frozen["candidate"] != {"provider": "neuralwatt", "model": "deepseek-ai/DeepSeek-V4-Flash", "effort": "default"}:
        raise RuntimeError("candidate is not repository default")
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge mismatch")
    if frozen["expected_calls"]["total_successful"] != 12:
        raise RuntimeError("call count mismatch")
    if set(frozen["questions"]) != {"W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"}:
        raise RuntimeError("question set mismatch")
    print(json.dumps({"status": "PASS", "candidate": frozen["candidate"], "judge": frozen["judge"], "questions": list(frozen["questions"]), "expected_calls": frozen["expected_calls"]}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all"), default="all")
    args = parser.parse_args()
    frozen = load_frozen()
    preflight(frozen)
    if args.phase in ("candidates", "all"):
        run_candidates(frozen)
    if args.phase in ("judge", "all"):
        run_judges(frozen)


if __name__ == "__main__":
    main()
