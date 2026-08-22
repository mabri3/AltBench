"""Run one lane of the frozen focused-rules matched-budget transfer test."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import time
import urllib.request
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import httpx

from altbench.contracts import ModelCallResult, ModelChoice, RunState, SourceRecord, StageContext
from altbench.judge import DIMENSION_WEIGHTS
from altbench.memory import FullContextMemoryStrategy
from altbench.providers import build_model_client as standard_model_client, load_playmaker_provider_env
from altbench.stages import PromptStage
from playmaker.providers.base import schema_instruction


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RUN_ROOT = HERE / "run-v1"
PREFIX = "focused-rules-matched-budget-transfer-v1"
LANES = ("luna", "deepseek", "gemini")
ARMS = ("G", "R")
ANSWER_SCHEMA = ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json"
MEMO_SCHEMA = HERE / "memo-only-schema-v1.json"
BOOTSTRAP_URL = "http://127.0.0.1:8765/api/bootstrap"


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


def append(path: Path, record: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True) + "\n")


def state(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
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
        if sha256_bytes((ROOT / relative).read_bytes()) != expected:
            raise RuntimeError(f"Frozen artifact changed: {relative}")
    for source in frozen["sources"]:
        if sha256_bytes((ROOT / source["raw_path"]).read_bytes()) != source["raw_sha256"]:
            raise RuntimeError(f"Frozen raw source changed: {source['id']}")
        if sha256_bytes((ROOT / source["text_path"]).read_bytes()) != source["sha256"]:
            raise RuntimeError(f"Frozen source text changed: {source['id']}")
    return frozen


class DeepSeekMaxClient:
    def __init__(self, choice: ModelChoice):
        load_playmaker_provider_env()
        key = os.environ.get("DEEPSEEK_API_KEY")
        if not key:
            raise ValueError("DeepSeek max requires DEEPSEEK_API_KEY")
        self.choice = choice
        self.key = key

    def call(self, messages: Sequence[Mapping[str, str]], schema: dict[str, Any] | None = None) -> ModelCallResult:
        prepared = [dict(item) for item in messages]
        if schema is not None:
            prepared.insert(0, {"role": "system", "content": schema_instruction(schema)})
        payload: dict[str, Any] = {
            "model": self.choice.model, "messages": prepared,
            "reasoning_effort": "max", "thinking": {"type": "enabled"},
        }
        if schema is not None:
            payload["response_format"] = {"type": "json_object"}
        started = time.monotonic()
        with httpx.Client(timeout=600) as client:
            response = client.post("https://api.deepseek.com/chat/completions", headers={"Authorization": f"Bearer {self.key}"}, json=payload)
        response.raise_for_status()
        body = response.json()
        choice = body["choices"][0]
        content: Any = choice.get("message", {}).get("content") or ""
        if isinstance(content, list):
            content = "".join(item.get("text", "") for item in content if isinstance(item, Mapping))
        if not isinstance(content, str):
            content = str(content)
        metrics: dict[str, Any] = {
            "latency_ms": round((time.monotonic() - started) * 1000, 3),
            "finish_reason": choice.get("finish_reason"), "requested_reasoning_effort": "max",
        }
        usage = body.get("usage", {})
        if isinstance(usage, Mapping):
            for source, target in (("prompt_tokens", "input_tokens"), ("completion_tokens", "output_tokens"), ("total_tokens", "total_tokens")):
                if isinstance(usage.get(source), (int, float)):
                    metrics[target] = usage[source]
            details = usage.get("completion_tokens_details", {})
            if isinstance(details, Mapping) and isinstance(details.get("reasoning_tokens"), (int, float)):
                metrics["reasoning_tokens"] = details["reasoning_tokens"]
        return ModelCallResult(text=content, metrics=metrics, diagnostics=() if content.strip() else ("empty output",))


def client(frozen: Mapping[str, Any], lane: str):
    item = frozen["models"][lane]
    choice = ModelChoice(item["provider"], item["model"], item["effort"])
    return DeepSeekMaxClient(choice) if lane == "deepseek" else standard_model_client(choice)


def source_record(source: Mapping[str, Any]) -> SourceRecord:
    return SourceRecord(
        id=source["id"], kind="url", name=source["name"], origin=source["origin"],
        final_url=source["final_url"], text=(ROOT / source["text_path"]).read_text(encoding="utf-8"),
        sha256=source["sha256"], loaded_at=source["loaded_at"],
    )


def local_record(source_id: str, name: str, text: str, frozen: Mapping[str, Any]) -> SourceRecord:
    return SourceRecord(id=source_id, kind="local_text", name=name, origin=f"frozen:{source_id}", final_url=None, text=text, sha256=sha256_text(text), loaded_at=frozen["frozen_at"])


def packets(frozen: Mapping[str, Any], matter_id: str) -> tuple[dict[str, SourceRecord], dict[str, SourceRecord]]:
    matter = frozen["matters"][matter_id]
    wanted = set(matter["source_ids"])
    official = {item["id"]: source_record(item) for item in frozen["sources"] if item["id"] in wanted}
    rules = local_record(f"rules-{matter_id}", f"Matched rule summary for {matter_id}", matter["rules"], frozen)
    return official, {rules.id: rules}


def question(frozen: Mapping[str, Any], matter_id: str) -> str:
    item = frozen["matters"][matter_id]
    return f"{item['question']}\n\nFixed facts: {item['fixed_facts']}"


def stage_messages(*, prompt: str, question_text: str, sources: Mapping[str, SourceRecord], history: list[dict[str, str]] | None = None, name: str) -> list[dict[str, str]]:
    run_state = RunState(run_id=f"{PREFIX}-{name}", arm="staged", question=question_text, sources=dict(sources), history=history or [{"role": "user", "content": question_text}])
    memory = FullContextMemoryStrategy().prepare(name, run_state)
    context = StageContext(name=name, prompt=prompt, run_state=run_state, memory=memory, search_enabled=False, fetch_selection_enabled=False)
    request = PromptStage(name, model=None)._request(context)
    return [{"role": "system", "content": prompt}, {"role": "user", "content": request}]


def parse_field(raw: str, field: str) -> dict[str, Any]:
    errors: list[str] = []
    value: Any = None
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON: {exc}")
    output = value.get(field) if isinstance(value, Mapping) else None
    if not isinstance(output, str) or not output.strip():
        output = raw.strip() or None
        errors.append(f"missing non-empty {field}")
    return {field: output.strip() if output else None, "schema_valid": not errors, "parse_errors": errors}


def genuine_connection_failure(exc: Exception) -> bool:
    value = f"{type(exc).__name__}: {exc}".casefold()
    return any(token in value for token in ("connect", "connection", "timeout", "timed out", "429", "502", "503", "504", "temporar", "unavailable", "rate limit"))


def call_and_record(*, lane: str, kind: str, matter_id: str, condition: str, messages: list[dict[str, str]], schema_path: Path, artifact_dir: Path, manifest: Path, frozen: Mapping[str, Any], extra: Mapping[str, Any]) -> dict[str, Any]:
    key = f"{PREFIX}:{lane}:{matter_id}:{kind}:{condition}"
    prior = state(manifest).get(key)
    if prior and prior.get("status") == "answered":
        return prior
    limit = int(frozen["connection_retry_limit"])
    attempt = int(prior.get("attempt", 0) + 1) if prior else 1
    while True:
        current_dir = artifact_dir / f"attempt-{attempt}"
        current_dir.mkdir(parents=True, exist_ok=True)
        started = {"cell_key": key, "status": "started", "kind": kind, "lane": lane, "matter_id": matter_id, "condition": condition, "attempt": attempt, **dict(extra)}
        append(manifest, started)
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        (current_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
        (current_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        try:
            result = client(frozen, lane).call(messages, schema=schema)
            raw = result.text or ""
            field = "memo" if kind == "memo" else "answer"
            parsed = parse_field(raw, field)
            output = parsed[field]
            (current_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
            (current_dir / "parsed-output.json").write_text(json.dumps(parsed, indent=2) + "\n", encoding="utf-8")
            if output:
                (current_dir / f"{field}.md").write_text(output, encoding="utf-8")
            words = len(output.split()) if output else 0
            cap = frozen["memo_word_limit"] if kind == "memo" else frozen["final_word_limit"]
            record = {**started, "status": "answered" if output else "no_answer", f"{field}_sha256": sha256_text(output) if output else None, f"{field}_words": words, "word_limit": cap, "word_limit_compliant": bool(output) and words <= cap, "schema_valid": parsed["schema_valid"], "parse_errors": parsed["parse_errors"], "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "artifact_dir": str(current_dir.relative_to(ROOT))}
        except Exception as exc:
            retryable = genuine_connection_failure(exc)
            record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable_connection_failure": retryable, "artifact_dir": str(current_dir.relative_to(ROOT))}
        append(manifest, record)
        print(f"{kind.upper()}_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "provider_error" and record["retryable_connection_failure"] and attempt <= limit:
            attempt += 1
            continue
        return record


def output_text(record: Mapping[str, Any], field: str) -> str:
    if record.get("status") != "answered":
        raise RuntimeError(f"Required {field} is unavailable: {record.get('cell_key')}")
    path = ROOT / record["artifact_dir"] / f"{field}.md"
    value = path.read_text(encoding="utf-8")
    if sha256_text(value) != record.get(f"{field}_sha256"):
        raise RuntimeError(f"Stored {field} changed: {record.get('cell_key')}")
    return value


def run_candidates(lane: str, frozen: Mapping[str, Any]) -> None:
    manifest = candidate_manifest(lane)
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    shared = (HERE / "shared-answer-instructions-v1.md").read_text(encoding="utf-8")
    final_audit = (HERE / "final-audit-instructions-v1.md").read_text(encoding="utf-8")
    for block in frozen["schedule"]["blocks"]:
        matter_id = block["matter_id"]
        q = question(frozen, matter_id)
        official, rules = packets(frozen, matter_id)
        full = {**official, **rules}
        answer_prompt = f"{core.rstrip()}\n\n---\n\n{shared.rstrip()}"
        draft_messages = stage_messages(prompt=answer_prompt, question_text=q, sources=full, name="draft")
        draft = call_and_record(lane=lane, kind="draft", matter_id=matter_id, condition="A", messages=draft_messages, schema_path=ANSWER_SCHEMA, artifact_dir=RUN_ROOT / lane / matter_id / "draft-A", manifest=manifest, frozen=frozen, extra={"source_ids": list(full)})
        draft_text = output_text(draft, "answer")
        memos: dict[str, dict[str, Any]] = {}
        for arm in frozen["schedule"]["memo_orders"][f"{lane}:{matter_id}"]:
            prompt_name = "generic-memo-instructions-v1.md" if arm == "G" else "focused-rules-memo-instructions-v1.md"
            prompt = (HERE / prompt_name).read_text(encoding="utf-8")
            messages = stage_messages(prompt=prompt, question_text=q, sources=rules, name=f"memo-{arm}")
            memos[arm] = call_and_record(lane=lane, kind="memo", matter_id=matter_id, condition=arm, messages=messages, schema_path=MEMO_SCHEMA, artifact_dir=RUN_ROOT / lane / matter_id / f"memo-{arm}", manifest=manifest, frozen=frozen, extra={"source_ids": list(rules), "context_sha256": sha256_text(q + "\n" + frozen["matters"][matter_id]["rules"])})
        for arm in frozen["schedule"]["final_orders"][f"{lane}:{matter_id}"]:
            memo = output_text(memos[arm], "memo")
            turn = f"Audit and revise the exact preceding draft. Return the complete final answer.\n\nINTERNAL ASSOCIATE MEMO — reasoning aid, not authority:\n<associate_memo>\n{memo}\n</associate_memo>"
            history = [{"role": "user", "content": q}, {"role": "assistant", "content": draft_text}, {"role": "user", "content": turn}]
            prompt = f"{core.rstrip()}\n\n---\n\n{shared.rstrip()}\n\n---\n\n{final_audit.rstrip()}"
            messages = stage_messages(prompt=prompt, question_text=q, sources=full, history=history, name=f"final-{arm}")
            call_and_record(lane=lane, kind="final", matter_id=matter_id, condition=arm, messages=messages, schema_path=ANSWER_SCHEMA, artifact_dir=RUN_ROOT / lane / matter_id / f"final-{arm}", manifest=manifest, frozen=frozen, extra={"source_ids": list(full), "draft_sha256": draft["answer_sha256"], "memo_sha256": memos[arm]["memo_sha256"]})


def score_schema(labels: tuple[str, str], matters: Mapping[str, Any]) -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    profile = {"type": "object", "properties": {
        "dimensions": {"type": "object", "properties": {name: score for name in DIMENSION_WEIGHTS}, "required": list(DIMENSION_WEIGHTS), "additionalProperties": False},
        "required_issues": {"type": "array", "items": {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "incorrect", "missing", "not_applicable"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}, "minItems": len(matters["required_issue_checks"]), "maxItems": len(matters["required_issue_checks"])},
        "critical_errors": {"type": "array", "items": {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["pass", "fail"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}, "minItems": len(matters["critical_error_guards"]), "maxItems": len(matters["critical_error_guards"])},
        "material_findings": {"type": "array", "items": {"type": "string"}},
    }, "required": ["dimensions", "required_issues", "critical_errors", "material_findings"], "additionalProperties": False}
    return {"type": "object", "properties": {"candidates": {"type": "object", "properties": {label: profile for label in labels}, "required": list(labels), "additionalProperties": False}, "preference": {"type": "string", "enum": [labels[0], labels[1], "tie"]}, "comparison": {"type": "string"}}, "required": ["candidates", "preference", "comparison"], "additionalProperties": False}


def judge_prompt(frozen: Mapping[str, Any], matter_id: str, mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    matter = frozen["matters"][matter_id]
    source_text = "\n\n".join((ROOT / item["text_path"]).read_text(encoding="utf-8") for item in frozen["sources"] if item["id"] in set(matter["source_ids"]))
    checks = "\n".join(f"{i}. {value}" for i, value in enumerate(matter["required_issue_checks"], 1))
    guards = "\n".join(f"{i}. {value}" for i, value in enumerate(matter["critical_error_guards"], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[identity]}" for label, identity in mapping.items())
    return f"""You are the isolated primary legal-work judge. The two candidates answered the same matter from the same authority. Score each candidate independently, then compare them. Do not infer model or treatment identity.\n\nWeights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale.\n\nFor every required issue, return exactly one indexed status: correct, incorrect, missing, or not_applicable. For every critical-error guard, return pass unless the candidate commits the forbidden error; otherwise return fail. Prefer the better legal work overall or tie.\n\nMATTER\n{question(frozen, matter_id)}\n\nPRIMARY AUTHORITY\n{source_text}\n\nREQUIRED ISSUE CHECKS\n{checks}\n\nCRITICAL-ERROR GUARDS\n{guards}\n\nCANDIDATES\n{candidates}\n"""


def normalized_profile(value: Mapping[str, Any]) -> dict[str, Any]:
    dimensions = {}
    for name, weight in DIMENSION_WEIGHTS.items():
        item = value["dimensions"][name]
        dimensions[name] = {"score": float(item["score"]), "rationale": str(item["rationale"])}
    aggregate = round(sum(dimensions[name]["score"] * weight for name, weight in DIMENSION_WEIGHTS.items()), 3)
    return {"dimensions": dimensions, "aggregate": aggregate, "required_issues": value["required_issues"], "critical_errors": value["critical_errors"], "material_findings": value["material_findings"]}


def run_judges(lane: str, frozen: Mapping[str, Any]) -> None:
    candidates = state(candidate_manifest(lane))
    manifest = judge_manifest(lane)
    existing = state(manifest)
    for block in frozen["schedule"]["blocks"]:
        matter_id = block["matter_id"]
        key = f"{PREFIX}:{lane}:{matter_id}:judge:R-G"
        if existing.get(key, {}).get("status") == "complete":
            continue
        answers = {}
        hashes = {}
        for arm in ARMS:
            record = candidates.get(f"{PREFIX}:{lane}:{matter_id}:final:{arm}")
            if record and record.get("status") == "answered":
                answers[arm] = output_text(record, "answer")
                hashes[arm] = record["answer_sha256"]
        mapping = frozen["schedule"]["judge_pairs"][f"{lane}:{matter_id}"]
        started = {"cell_key": key, "status": "started", "kind": "judge", "lane": lane, "matter_id": matter_id, "mapping": mapping, "answer_sha256": hashes}
        append(manifest, started)
        if len(answers) != 2:
            append(manifest, {**started, "status": "missing_candidate"})
            continue
        artifact_dir = RUN_ROOT / lane / matter_id / "judge-R-G"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        prompt = judge_prompt(frozen, matter_id, mapping, answers)
        schema = score_schema(tuple(mapping), frozen["matters"][matter_id])
        prompt_path = artifact_dir / "judge-input.txt"
        schema_path = artifact_dir / "judge-output-schema.json"
        output_path = artifact_dir / "judge-output.json"
        prompt_path.write_text(prompt, encoding="utf-8")
        schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        command = ["codex", "--search", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--sandbox", "read-only", "--output-schema", str(schema_path), "--output-last-message", str(output_path), "-"]
        began = time.monotonic()
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=artifact_dir, timeout=900, check=False)
        (artifact_dir / "judge-stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact_dir / "judge-stderr.txt").write_text(completed.stderr, encoding="utf-8")
        if completed.returncode:
            record = {**started, "status": "judge_error", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        else:
            raw = json.loads(output_path.read_text(encoding="utf-8"))
            profiles = {identity: normalized_profile(raw["candidates"][label]) for label, identity in mapping.items()}
            record = {**started, "status": "complete", "profiles": profiles, "preference": mapping.get(raw["preference"], "tie"), "comparison": raw["comparison"], "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        append(manifest, record)
        print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)


def verify_models(frozen: Mapping[str, Any]) -> None:
    with urllib.request.urlopen(BOOTSTRAP_URL, timeout=60) as response:
        bootstrap = json.load(response)
    providers = {item["name"]: item for item in bootstrap["providers"]}
    for lane in ("luna", "gemini"):
        selected = frozen["models"][lane]
        provider = providers.get(selected["provider"], {})
        if selected["model"] not in provider.get("models", []) or selected["effort"] not in provider.get("efforts", []):
            raise RuntimeError(f"Exact live model unavailable: {selected}")
    load_playmaker_provider_env()
    key = os.environ.get("DEEPSEEK_API_KEY")
    if not key:
        raise RuntimeError("DEEPSEEK_API_KEY is unavailable")
    response = httpx.get("https://api.deepseek.com/models", headers={"Authorization": f"Bearer {key}"}, timeout=60)
    response.raise_for_status()
    ids = {item.get("id") for item in response.json().get("data", [])}
    if frozen["models"]["deepseek"]["model"] not in ids:
        raise RuntimeError(f"Exact DeepSeek model unavailable: {sorted(ids)}")


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    verify_models(frozen)
    matters = list(frozen["matters"])
    labels = [frozen["schedule"]["judge_pairs"][f"{lane}:{matter}"]["candidate_a"] for matter in matters]
    if Counter(labels) != Counter({"G": 2, "R": 2}):
        raise RuntimeError("Judge labels are not balanced")
    paths = set()
    for matter in matters:
        q = question(frozen, matter)
        official, rules = packets(frozen, matter)
        g = stage_messages(prompt=(HERE / "generic-memo-instructions-v1.md").read_text(), question_text=q, sources=rules, name="memo-G")
        r = stage_messages(prompt=(HERE / "focused-rules-memo-instructions-v1.md").read_text(), question_text=q, sources=rules, name="memo-R")
        for private in (*frozen["matters"][matter]["required_issue_checks"], *frozen["matters"][matter]["critical_error_guards"]):
            if private in json.dumps(g) or private in json.dumps(r):
                raise RuntimeError(f"Private evaluator control leaked: {matter}")
        if set(official) != set(frozen["matters"][matter]["source_ids"]):
            raise RuntimeError(f"Authority packet mismatch: {matter}")
        if g[1]["content"].split("ACTIVE STAGE", 1)[-1] == r[1]["content"].split("ACTIVE STAGE", 1)[-1]:
            pass
        for kind, arm in (("draft", "A"), ("memo", "G"), ("memo", "R"), ("final", "G"), ("final", "R")):
            path = RUN_ROOT / lane / matter / f"{kind}-{arm}"
            if path in paths:
                raise RuntimeError("Duplicate output path")
            paths.add(path)
    if len(paths) != 20:
        raise RuntimeError("Wrong lane output count")
    print(json.dumps({"status": "PASS", "lane": lane, "models_verified": True, "matters": 4, "candidate_calls": 20, "judge_calls": 4, "balanced_labels": True, "private_controls_absent": True}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all"), default="all")
    args = parser.parse_args()
    frozen = load_frozen()
    if args.phase == "check":
        check_only(args.lane, frozen)
    if args.phase in ("candidates", "all"):
        run_candidates(args.lane, frozen)
    if args.phase in ("judge", "all"):
        run_judges(args.lane, frozen)


if __name__ == "__main__":
    main()
