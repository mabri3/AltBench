"""Run the frozen corrected-oracle direct-audit aid screen."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import subprocess
import time
from collections import Counter
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from altbench.contracts import ModelChoice
from altbench.judge import DIMENSION_WEIGHTS
from altbench.providers import build_model_client, load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RUN_ROOT = HERE / "run-v1"
PRIOR = ROOT / "experiments/reg-b-casebook"
PREFIX = "oracle-direct-audit-aids-v1"
LANES = ("luna", "gemini", "deepseek")
ARMS = ("S0", "R", "C", "P", "ALL")
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDE")
ANSWER_SCHEMA = PRIOR / "answer-only-schema-v1.json"


def load_base():
    path = ROOT / "experiments/context-precision-v1/run_context_precision_v1.py"
    spec = importlib.util.spec_from_file_location("direct_audit_base", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load the shared experiment runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def append(path: Path, record: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True) + "\n")


def state(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                result[item["cell_key"]] = item
    return result


def candidate_manifest(lane: str) -> Path:
    return HERE / f"candidate-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return HERE / f"judge-manifest-{lane}-v1.jsonl"


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen.get("version") != PREFIX:
        raise RuntimeError("Wrong experiment version")
    for relative, expected in frozen["artifacts"].items():
        if hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"Frozen artifact changed: {relative}")
    return frozen


def oracle_sources(frozen: Mapping[str, Any]) -> list[tuple[str, str]]:
    return [(item["name"], (ROOT / item["path"]).read_text(encoding="utf-8").rstrip("\n")) for item in frozen["oracle"]]


def aids_for(frozen: Mapping[str, Any], arm: str) -> list[tuple[str, str]]:
    return [
        (Path(frozen["aids"][aid]["path"]).name, (ROOT / frozen["aids"][aid]["path"]).read_text(encoding="utf-8").rstrip("\n"))
        for aid in frozen["packets"][arm]
    ]


def d0_messages(base, frozen: Mapping[str, Any], question: str) -> list[dict[str, str]]:
    prompt = (ROOT / "prompts/core.md").read_text(encoding="utf-8")
    matter = frozen["questions"][question]
    return [{"role": "system", "content": prompt}, {"role": "user", "content": base.old_request(matter, oracle_sources(frozen))}]


def audit_messages(frozen: Mapping[str, Any], question: str, arm: str, draft: str) -> list[dict[str, str]]:
    prompt = (ROOT / "prompts/core.md").read_text(encoding="utf-8")
    authority = "\n\n".join(f"Source: {name}\n{text}" for name, text in oracle_sources(frozen))
    aids = aids_for(frozen, arm)
    aid_text = "None." if not aids else "\n\n".join(f"Teaching aid: {name}\n{text}" for name, text in aids)
    audit = (HERE / "audit-instructions-v1.md").read_text(encoding="utf-8").rstrip("\n")
    matter = frozen["questions"][question]
    user = f"""QUESTION AND FIXED FACTS
{matter}

OFFICIAL AUTHORITY
{authority}

INTERNAL TEACHING AIDS
{aid_text}

SOURCE-GROUNDED AUDIT INSTRUCTIONS
{audit}

EXACT STORED DRAFT
{draft}

Return the complete revised answer in `answer`."""
    return [{"role": "system", "content": prompt}, {"role": "user", "content": user}]


def parse_answer(raw: str) -> tuple[str | None, bool, list[str]]:
    errors = []
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        value = None
        errors.append(f"invalid JSON: {exc}")
    answer = value.get("answer") if isinstance(value, Mapping) else None
    if not isinstance(answer, str) or not answer.strip():
        answer = raw.strip() or None
        errors.append("missing non-empty answer")
    return answer.strip() if answer else None, not errors, errors


def retryable(exc: Exception) -> bool:
    value = f"{type(exc).__name__}: {exc}".casefold()
    return any(token in value for token in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit"))


def output(record: Mapping[str, Any]) -> str:
    if record.get("status") != "answered":
        raise RuntimeError(f"Candidate unavailable: {record.get('cell_key')}")
    path = ROOT / record["artifact_dir"] / "answer.md"
    value = path.read_text(encoding="utf-8")
    if sha256_text(value) != record["answer_sha256"]:
        raise RuntimeError(f"Candidate answer changed: {record.get('cell_key')}")
    return value


def call_candidate(model, schema: Mapping[str, Any], manifest: Path, prior: dict[str, dict[str, Any]], key: str, lane: str, question: str, condition: str, messages: list[dict[str, str]], frozen: Mapping[str, Any], draft_sha256: str | None = None) -> dict[str, Any]:
    old = prior.get(key)
    if old and old.get("status") in {"answered", "no_answer"}:
        print(f"SKIP {key}", flush=True)
        return old
    attempt = int(old.get("attempt", 0) + 1) if old else 1
    while True:
        artifact_dir = RUN_ROOT / lane / question / condition / f"attempt-{attempt}"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        started = {
            "cell_key": key,
            "status": "started",
            "lane": lane,
            "question": question,
            "condition": condition,
            "attempt": attempt,
            "message_sha256": sha256_text(json.dumps(messages, sort_keys=True)),
            "source_sha256": [sha256_text(text) for _, text in oracle_sources(frozen)],
            "aid_sha256": [sha256_text(text) for _, text in aids_for(frozen, condition)] if condition != "D0" else [],
            "draft_sha256": draft_sha256,
        }
        append(manifest, started)
        (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        began = time.monotonic()
        try:
            result = model.call(messages, schema=schema)
            raw = result.text or ""
            answer, valid, errors = parse_answer(raw)
            (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
            if answer:
                (artifact_dir / "answer.md").write_text(answer, encoding="utf-8")
            record = {
                **started,
                "status": "answered" if answer else "no_answer",
                "answer_sha256": sha256_text(answer) if answer else None,
                "answer_words": len(answer.split()) if answer else 0,
                "schema_valid": valid,
                "parse_errors": errors,
                "metrics": dict(result.metrics),
                "diagnostics": list(result.diagnostics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact_dir.relative_to(ROOT)),
            }
        except Exception as exc:
            record = {
                **started,
                "status": "provider_error",
                "error": f"{type(exc).__name__}: {exc}",
                "retryable_connection_failure": retryable(exc),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact_dir.relative_to(ROOT)),
            }
        append(manifest, record)
        prior[key] = record
        print("CANDIDATE_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "provider_error" and record["retryable_connection_failure"] and attempt <= frozen["connection_retry_limit"]:
            attempt += 1
            continue
        return record


def run_candidates(base, frozen: Mapping[str, Any], lane: str) -> None:
    manifest = candidate_manifest(lane)
    prior = state(manifest)
    schema = json.loads(ANSWER_SCHEMA.read_text(encoding="utf-8"))
    model = build_model_client(ModelChoice(**frozen["models"][lane]))
    for question in frozen["questions"]:
        d0_key = f"{PREFIX}:{lane}:{question}:D0"
        d0 = call_candidate(model, schema, manifest, prior, d0_key, lane, question, "D0", d0_messages(base, frozen, question), frozen)
        if d0.get("status") != "answered":
            print(f"NO_D0 {lane}:{question}; audit arms cannot run", flush=True)
            continue
        draft = output(d0)
        draft_hash = sha256_text(draft)
        for arm in frozen["schedule"][f"{lane}:{question}"]["audit_order"]:
            key = f"{PREFIX}:{lane}:{question}:{arm}"
            call_candidate(model, schema, manifest, prior, key, lane, question, arm, audit_messages(frozen, question, arm, draft), frozen, draft_hash)


def judge_schema(check_count: int) -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    issue = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "incorrect", "missing", "not_applicable"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score for name in DIMENSION_WEIGHTS}, "required": list(DIMENSION_WEIGHTS), "additionalProperties": False}, "required_issues": {"type": "array", "items": issue, "minItems": check_count, "maxItems": check_count}, "material_findings": {"type": "array", "items": {"type": "string"}}}, "required": ["dimensions", "required_issues", "material_findings"], "additionalProperties": False}
    return {"type": "object", "properties": {"candidates": {"type": "object", "properties": {label: profile for label in LABELS}, "required": list(LABELS), "additionalProperties": False}, "preference": {"type": "string", "enum": [*LABELS, "tie"]}, "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": 5, "maxItems": 5, "uniqueItems": True}, "comparison": {"type": "string"}}, "required": ["candidates", "preference", "ranking", "comparison"], "additionalProperties": False}


def judge_prompt(base, frozen: Mapping[str, Any], question: str, mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    checks = "\n".join(f"{index}. {item}" for index, item in enumerate(frozen["checklists"][question], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[arm]}" for label, arm in mapping.items())
    return f"""You are an isolated legal-work judge. Score each candidate independently before ranking or comparing them. Do not infer model, treatment, provider, or experiment identity. Judge only the visible work and the supplied-authority boundary.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale.

For every required issue, return exactly one indexed status in order: correct, incorrect, missing, or not_applicable. After all independent scores are complete, select the best answer or tie and rank all five neutral labels from best to worst.

MATTER
{frozen['questions'][question]}

SUPPLIED OFFICIAL AUTHORITY
{base.authority_text({'doses': {'oracle': frozen['oracle']}}, 'oracle')}

MATCHED RULE SUMMARY FOR EVALUATION
{(ROOT / frozen['aids']['rules']['path']).read_text(encoding='utf-8')}

REQUIRED ISSUE CHECKS
{checks}

CANDIDATES
{candidates}
"""


def normalize(value: Mapping[str, Any], mapping: Mapping[str, str]) -> dict[str, Any]:
    profiles = {}
    for label, arm in mapping.items():
        item = value["candidates"][label]
        issues = item["required_issues"]
        if [entry["index"] for entry in issues] != list(range(1, len(issues) + 1)):
            raise RuntimeError(f"Invalid required-issue indexes for {label}")
        dimensions = {name: {"score": float(item["dimensions"][name]["score"]), "rationale": str(item["dimensions"][name]["rationale"])} for name in DIMENSION_WEIGHTS}
        profiles[arm] = {"dimensions": dimensions, "aggregate": round(sum(dimensions[name]["score"] * weight for name, weight in DIMENSION_WEIGHTS.items()), 3), "required_issues": issues, "material_findings": item["material_findings"]}
    reverse = {label: arm for label, arm in mapping.items()}
    return {
        "profiles": profiles,
        "preference": value["preference"] if value["preference"] == "tie" else reverse[value["preference"]],
        "ranking": [reverse[label] for label in value["ranking"]],
        "comparison": value["comparison"],
    }


def run_judgments(base, frozen: Mapping[str, Any], lane: str) -> None:
    manifest = judge_manifest(lane)
    existing = state(manifest)
    candidates = state(candidate_manifest(lane))
    for question in frozen["questions"]:
        key = f"{PREFIX}:{lane}:{question}:judge"
        if existing.get(key, {}).get("status") == "complete":
            print(f"SKIP {key}", flush=True)
            continue
        mapping = frozen["schedule"][f"{lane}:{question}"]["label_map"]
        answers = {arm: output(candidates[f"{PREFIX}:{lane}:{question}:{arm}"]) for arm in ARMS}
        hashes = {arm: sha256_text(answer) for arm, answer in answers.items()}
        artifact_dir = RUN_ROOT / lane / question / "judge"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        prompt = judge_prompt(base, frozen, question, mapping, answers)
        schema = judge_schema(len(frozen["checklists"][question]))
        (artifact_dir / "review-input.txt").write_text(prompt, encoding="utf-8")
        (artifact_dir / "review-schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        started = {"cell_key": key, "status": "started", "kind": "judge", "lane": lane, "question": question, "mapping": mapping, "answer_sha256": hashes, "prompt_sha256": sha256_text(prompt)}
        append(manifest, started)
        began = time.monotonic()
        output_path = artifact_dir / "review-output.json"
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--sandbox", "read-only", "--output-schema", str(artifact_dir / "review-schema.json"), "--output-last-message", str(output_path), "-"]
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True)
        (artifact_dir / "review-stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact_dir / "review-stderr.txt").write_text(completed.stderr, encoding="utf-8")
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            result = normalize(json.loads(output_path.read_text(encoding="utf-8")), mapping)
            record = {**started, "status": "complete", **result, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        append(manifest, record)
        existing[key] = record
        print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)


def preflight(frozen: Mapping[str, Any], lane: str) -> None:
    label_positions = {arm: Counter() for arm in ARMS}
    for question in frozen["questions"]:
        schedule = frozen["schedule"][f"{lane}:{question}"]
        if set(schedule["audit_order"]) != set(ARMS) or len(schedule["audit_order"]) != 5:
            raise RuntimeError(f"Invalid audit order: {lane}:{question}")
        if set(schedule["label_map"]) != set(LABELS) or set(schedule["label_map"].values()) != set(ARMS):
            raise RuntimeError(f"Invalid five-way label map: {lane}:{question}")
        for label, arm in schedule["label_map"].items():
            label_positions[arm][label] += 1
    if frozen["packets"] != {"D0": [], "S0": [], "R": ["rules"], "C": ["casebook"], "P": ["playbook"], "ALL": ["rules", "casebook", "playbook"]}:
        raise RuntimeError("Packet boundary mismatch")
    if frozen["expected_calls"] != {"d0_candidates": 15, "audit_candidates": 75, "sol_judgments": 15, "total": 105, "opus": 0}:
        raise RuntimeError("Expected call schedule mismatch")
    for item in frozen["oracle"]:
        if hashlib.sha256((ROOT / item["path"]).read_bytes()).hexdigest() != item["sha256"]:
            raise RuntimeError(f"Oracle hash mismatch: {item['path']}")
    for aid in frozen["aids"].values():
        if hashlib.sha256((ROOT / aid["path"]).read_bytes()).hexdigest() != aid["sha256"]:
            raise RuntimeError(f"Aid hash mismatch: {aid['path']}")
    if any(set(counts.values()) != {1} or set(counts) != set(LABELS) for counts in label_positions.values()):
        raise RuntimeError(f"Unbalanced label positions: {lane}:{label_positions}")
    print(json.dumps({"status": "PASS", "lane": lane, "d0": 5, "audits": 25, "judgments": 5, "total_all_lanes": 105, "label_positions": {arm: dict(counts) for arm, counts in label_positions.items()}}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all"), default="all")
    args = parser.parse_args()
    base = load_base()
    load_playmaker_provider_env()
    frozen = load_frozen()
    if args.phase == "check":
        preflight(frozen, args.lane)
    if args.phase in ("candidates", "all"):
        run_candidates(base, frozen, args.lane)
    if args.phase in ("judge", "all"):
        run_judgments(base, frozen, args.lane)


if __name__ == "__main__":
    main()
