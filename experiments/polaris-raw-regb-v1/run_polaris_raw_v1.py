"""Run Polaris raw answers and one absolute Sol Medium score sequentially."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
from pathlib import Path
from typing import Any, Mapping

from altbench.contracts import ModelChoice
from altbench.judge import CodexJudgeRunner, DIMENSION_WEIGHTS
from altbench.providers import build_model_client, load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
CANDIDATES = HERE / "candidate-manifest-v1.jsonl"
JUDGMENTS = HERE / "judge-manifest-v1.jsonl"
RUN_ROOT = HERE / "run-v1"
PROBE = HERE / "preflight" / "probe-v1.json"


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


def append(path: Path, value: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(value), sort_keys=True) + "\n")


def state(path: Path) -> dict[str, dict[str, Any]]:
    values: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                values[item["cell_key"]] = item
    return values


def load_frozen(*, require_frozen: bool = True) -> dict[str, Any]:
    value = json.loads(FREEZE.read_text(encoding="utf-8"))
    if require_frozen and value.get("status") != "frozen":
        raise RuntimeError("Experiment is not frozen")
    for relative, expected in value["artifacts"].items():
        path = ROOT / relative
        if sha256_bytes(path.read_bytes()) != expected:
            raise RuntimeError(f"Frozen artifact changed: {relative}")
    for matter, item in value["matters"].items():
        if sha256_text(item["question"]) != item["question_sha256"]:
            raise RuntimeError(f"Frozen question changed: {matter}")
        if sha256_bytes((ROOT / item["authority_path"]).read_bytes()) != item["authority_sha256"]:
            raise RuntimeError(f"Frozen evaluator authority changed: {matter}")
    return value


def parse_answer(raw: str) -> tuple[str, bool]:
    text = raw.strip()
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        return text, False
    if isinstance(parsed, Mapping) and isinstance(parsed.get("answer"), str):
        return parsed["answer"].strip(), True
    return text, False


def candidate_messages(frozen: Mapping[str, Any], matter: str) -> list[dict[str, str]]:
    core = (ROOT / frozen["core_prompt_path"]).read_text(encoding="utf-8")
    return [
        {"role": "system", "content": core},
        {"role": "user", "content": frozen["matters"][matter]["question"]},
    ]


def candidate_call(frozen: Mapping[str, Any], matter: str) -> dict[str, Any]:
    key = f"polaris-raw-regb-v1:{matter}:P0"
    artifact = RUN_ROOT / matter / "candidate"
    artifact.mkdir(parents=True, exist_ok=True)
    messages = candidate_messages(frozen, matter)
    (artifact / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
    schema = json.loads((ROOT / frozen["answer_schema_path"]).read_text(encoding="utf-8"))
    client = build_model_client(ModelChoice("polaris", "polaris-advisor", "default"))
    transient = ("timeout", "timed out", "429", "rate", "connection", "unavailable", "temporar")
    for attempt in (1, 2):
        started = {"cell_key": key, "kind": "candidate", "matter_id": matter, "condition": "P0", "attempt": attempt, "status": "started", "source_ids": []}
        append(CANDIDATES, started)
        begin = time.monotonic()
        try:
            result = client.call(messages, schema=schema)
            raw = result.text or ""
            answer, schema_valid = parse_answer(raw)
            (artifact / f"raw-output-attempt-{attempt}.txt").write_text(raw, encoding="utf-8")
            if answer:
                (artifact / "answer.md").write_text(answer, encoding="utf-8")
            record = {**started, "status": "answered" if answer else "no_answer", "schema_valid": schema_valid, "answer_sha256": sha256_text(answer) if answer else None, "answer_words": len(answer.split()), "latency_ms": round((time.monotonic() - begin) * 1000, 3), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "artifact_dir": str(artifact.relative_to(ROOT))}
            append(CANDIDATES, record)
            return record
        except Exception as exc:
            message = f"{type(exc).__name__}: {exc}"
            record = {**started, "status": "provider_error", "error": message, "latency_ms": round((time.monotonic() - begin) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
            append(CANDIDATES, record)
            if attempt == 2 or not any(token in message.lower() for token in transient):
                return record
    raise AssertionError("unreachable")


def judge_prompt(frozen: Mapping[str, Any], matter: str, answer: str) -> str:
    item = frozen["matters"][matter]
    checks = "\n".join(f"{index}. {value}" for index, value in enumerate(item["checklist"], 1))
    authority = (ROOT / item["authority_path"]).read_text(encoding="utf-8")
    return f"""You are an isolated legal-work judge. Score Candidate A independently. Do not infer model, provider, or experiment identity. The candidate received the matter but no legal source packet. Score only what the answer says. Verify every legal claim against the exact evaluator authority and fixed facts. Do not add law outside this Regulation B universe.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length. Put every incorrect or missing required item and any critical-guard breach in material_findings.

MATTER
{item['question']}

EXACT EVALUATOR AUTHORITY — NOT SEEN BY CANDIDATE
{authority}

PRIVATE REQUIRED ITEMS
{checks}

CRITICAL GUARD
{item['critical_guard']}

CANDIDATE A
{answer}

Score only Candidate A."""


def normalize_profile(value: Any) -> dict[str, Any]:
    if not isinstance(value, Mapping) or not isinstance(value.get("dimensions"), Mapping):
        raise ValueError("Judge profile missing")
    dimensions: dict[str, Any] = {}
    for name in DIMENSION_WEIGHTS:
        raw = value["dimensions"].get(name)
        if not isinstance(raw, Mapping) or not isinstance(raw.get("score"), (int, float)):
            raise ValueError(f"Judge dimension missing: {name}")
        dimensions[name] = {"score": float(raw["score"]), "rationale": str(raw.get("rationale", ""))}
    aggregate = sum(dimensions[name]["score"] * weight for name, weight in DIMENSION_WEIGHTS.items())
    findings = value.get("material_findings", [])
    return {"dimensions": dimensions, "aggregate": round(aggregate, 3), "material_findings": [str(x) for x in findings] if isinstance(findings, list) else []}


def judge_call(frozen: Mapping[str, Any], matter: str, candidate: Mapping[str, Any]) -> dict[str, Any]:
    key = f"polaris-raw-regb-v1:{matter}:judge:P0"
    artifact = RUN_ROOT / matter / "judge"
    answer_path = ROOT / candidate["artifact_dir"] / "answer.md"
    answer = answer_path.read_text(encoding="utf-8")
    if sha256_text(answer) != candidate["answer_sha256"]:
        raise RuntimeError(f"Candidate answer changed: {matter}")
    prompt = judge_prompt(frozen, matter, answer)
    artifact.mkdir(parents=True, exist_ok=True)
    (artifact / "judge-input.txt").write_text(prompt, encoding="utf-8")
    started = {"cell_key": key, "kind": "judge", "matter_id": matter, "condition": "P0", "status": "started", "answer_sha256": candidate["answer_sha256"]}
    append(JUDGMENTS, started)
    try:
        raw, diagnostics = CodexJudgeRunner(schema_labels=("candidate_a",))(prompt, artifact)
        profile = normalize_profile(raw.get("candidates", {}).get("candidate_a"))
        record = {**started, "status": "complete", "profile": profile, "comparison": str(raw.get("comparison", "")), "judge_latency_ms": diagnostics.get("latency_ms"), "judge_usage": diagnostics.get("usage", {}), "artifact_dir": str(artifact.relative_to(ROOT))}
    except Exception as exc:
        record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact.relative_to(ROOT))}
    append(JUDGMENTS, record)
    return record


def probe() -> None:
    load_playmaker_provider_env()
    if not os.getenv("POLARIS_API_KEY"):
        raise RuntimeError("POLARIS_API_KEY is not available")
    frozen = load_frozen(require_frozen=False)
    messages = [{"role": "system", "content": "Return a short plain-text answer."}, {"role": "user", "content": "Reply with the word ready."}]
    result = build_model_client(ModelChoice("polaris", "polaris-advisor", "default")).call(messages, schema=None)
    if not (result.text or "").strip():
        raise RuntimeError("Polaris probe returned no text")
    probe_dir = HERE / "preflight" / "judge-probe"
    payload, _ = CodexJudgeRunner(schema_labels=("candidate_a",))("Score Candidate A. Candidate A: ready", probe_dir)
    if "candidate_a" not in payload.get("candidates", {}):
        raise RuntimeError("Judge probe returned no candidate")
    PROBE.parent.mkdir(parents=True, exist_ok=True)
    PROBE.write_text(json.dumps({"polaris": "pass", "judge": "pass"}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"polaris": "pass", "judge": "pass"}))


def run() -> None:
    frozen = load_frozen()
    candidate_state = state(CANDIDATES)
    judge_state = state(JUDGMENTS)
    for matter in frozen["matter_order"]:
        candidate_key = f"polaris-raw-regb-v1:{matter}:P0"
        candidate = candidate_state.get(candidate_key)
        if candidate is None:
            candidate = candidate_call(frozen, matter)
            candidate_state[candidate_key] = candidate
        if candidate.get("status") != "answered":
            print(f"NO_SCORE {matter} {candidate.get('status')}", flush=True)
            continue
        judge_key = f"polaris-raw-regb-v1:{matter}:judge:P0"
        judgment = judge_state.get(judge_key)
        if judgment is None:
            judgment = judge_call(frozen, matter, candidate)
            judge_state[judge_key] = judgment
        print(json.dumps({"matter": matter, "candidate": candidate.get("status"), "judge": judgment.get("status"), "score": judgment.get("profile", {}).get("aggregate")}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe", action="store_true")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if args.probe == args.run:
        raise SystemExit("Choose exactly one of --probe or --run")
    if args.probe:
        probe()
    else:
        run()


if __name__ == "__main__":
    main()

