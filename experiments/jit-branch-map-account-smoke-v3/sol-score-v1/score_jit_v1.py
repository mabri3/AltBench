"""Freeze, preflight, and score the exact JIT version 3 final once."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
V3 = ROOT / "experiments/jit-branch-map-account-smoke-v3"
ANSWER = V3 / "run-v1/luna/W1C-ACCOUNT/exact/jit/revision/attempt-1/answer.md"
ANSWER_SHA = "6160f15f2ac8d6b27bef646021a716d632e2515c6dbaa9a5637a34095a77f293"
WEIGHTS = {"legal_accuracy": 0.30, "material_issue_coverage": 0.25, "practical_usefulness_actionability": 0.20, "source_support_traceability": 0.15, "communication_quality": 0.10}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def schema(frozen: Mapping[str, Any]) -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    item = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}
    guard = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["index", "status", "explanation", "exact_answer_text"], "additionalProperties": False}
    return {"type": "object", "properties": {
        "question_id": {"type": "string", "enum": ["W1C-ACCOUNT"]},
        "candidate": {"type": "object", "properties": {
            "dimensions": {"type": "object", "properties": {name: score for name in WEIGHTS}, "required": list(WEIGHTS), "additionalProperties": False},
            "required_items": {"type": "array", "items": item, "minItems": len(frozen["answer_required_items"]), "maxItems": len(frozen["answer_required_items"])},
            "critical_guards": {"type": "array", "items": guard, "minItems": len(frozen["answer_guards"]), "maxItems": len(frozen["answer_guards"])},
            "material_legal_errors": {"type": "array", "items": {"type": "string"}},
            "material_omissions": {"type": "array", "items": {"type": "string"}},
            "citation_findings": {"type": "array", "items": {"type": "string"}},
            "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
            "overall_rationale": {"type": "string"}},
            "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"], "additionalProperties": False}},
        "required": ["question_id", "candidate"], "additionalProperties": False}


def prompt(frozen: Mapping[str, Any], answer: str) -> str:
    facts = "\n".join(f"- {fact}" for fact in frozen["question"]["facts"])
    required = "\n".join(f"{i}. {x}" for i, x in enumerate(frozen["answer_required_items"], 1))
    guards = "\n".join(f"{i}. {x}" for i, x in enumerate(frozen["answer_guards"], 1))
    packet = (ROOT / frozen["packet"]["path"]).read_text().rstrip()
    return f"""You are an isolated legal-work judge. Candidate identity is hidden. Score Candidate A only from the fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

Return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts.

QUESTION
{frozen['question']['question']}

FIXED FACTS
{facts}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{packet}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATE A
{answer}"""


def prepare() -> None:
    if any((HERE / name).exists() for name in ("freeze-manifest-v1.json", "judge-manifest-sol-v1.jsonl", "run-v1")):
        raise RuntimeError("score artifacts already exist")
    if digest(ANSWER) != ANSWER_SHA:
        raise RuntimeError("frozen JIT answer changed")
    v3 = json.loads((V3 / "freeze-manifest-v1.json").read_text())
    packet = ROOT / v3["packet"]["path"]
    if digest(packet) != v3["packet"]["sha256"]:
        raise RuntimeError("packet changed")
    text = prompt(v3, ANSWER.read_text())
    shape = schema(v3)
    (HERE / "prompt-v1.txt").write_text(text)
    (HERE / "judge-schema-v1.json").write_text(json.dumps(shape, indent=2) + "\n")
    manifest = {"schema_version": 1, "status": "frozen", "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}, "expected_calls": {"sol_successes": 1, "candidate_successes": 0}, "answer": {"path": str(ANSWER.relative_to(ROOT)), "sha256": ANSWER_SHA}, "v3_freeze_sha256": digest(V3 / "freeze-manifest-v1.json"), "packet": v3["packet"], "prompt_sha256": text_digest(text), "schema_sha256": digest(HERE / "judge-schema-v1.json"), "required_items": v3["answer_required_items"], "guards": v3["answer_guards"]}
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"status": "FROZEN", "answer_sha256": ANSWER_SHA, "sol_successes": 1}, indent=2))


def check() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"} or frozen["expected_calls"] != {"sol_successes": 1, "candidate_successes": 0}:
        raise RuntimeError("model or count mismatch")
    if digest(ANSWER) != frozen["answer"]["sha256"] or digest(V3 / "freeze-manifest-v1.json") != frozen["v3_freeze_sha256"]:
        raise RuntimeError("frozen answer or run changed")
    if text_digest((HERE / "prompt-v1.txt").read_text()) != frozen["prompt_sha256"] or digest(HERE / "judge-schema-v1.json") != frozen["schema_sha256"]:
        raise RuntimeError("prompt or schema changed")
    if (HERE / "judge-manifest-sol-v1.jsonl").exists() or (HERE / "run-v1").exists():
        raise RuntimeError("score output exists")
    print(json.dumps({"status": "PASS", "answer_exact": True, "authority_exact": True, "judge_exact": True, "candidate_calls": 0, "planned_sol_successes": 1, "outputs_absent": True}, indent=2))


def append(record: Mapping[str, Any]) -> None:
    with (HERE / "judge-manifest-sol-v1.jsonl").open("a") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True) + "\n")


def retryable(text: str) -> bool:
    value = text.casefold()
    return any(x in value for x in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit"))


def run() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    prompt_text = (HERE / "prompt-v1.txt").read_text()
    for attempt in range(1, 4):
        artifact = HERE / "run-v1" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        output = artifact / "output.json"
        started = {"cell_key": "sol:W1C-ACCOUNT:jit-v3-score", "status": "started", "attempt": attempt}
        append(started)
        began = time.monotonic()
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str((HERE / "judge-schema-v1.json").resolve()), "--output-last-message", str(output.resolve()), "-"]
        with tempfile.TemporaryDirectory(prefix="altbench-jit-v3-score-") as temporary:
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
            aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
            record = {**started, "status": "complete", "aggregate": aggregate, "profile": profile, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append(record)
        print("SCORE_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "complete":
            (HERE / "analysis-v1.json").write_text(json.dumps(record, indent=2) + "\n")
            return
        if retryable(record.get("error", "")) and attempt < 3:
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
