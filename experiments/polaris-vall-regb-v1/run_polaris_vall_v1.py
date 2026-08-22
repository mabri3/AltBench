"""Run frozen Polaris VALL stages and blind paired Sol judgments."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Mapping

from altbench.contracts import ModelChoice
from altbench.judge import DIMENSION_WEIGHTS
from altbench.providers import build_model_client, load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
CANDIDATES = HERE / "candidate-manifest-v1.jsonl"
JUDGMENTS = HERE / "judge-manifest-v1.jsonl"
RUN_ROOT = HERE / "run-v1"
PROBE = HERE / "preflight/probe-v1.json"
APPEND_LOCK = threading.Lock()


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


def append(path: Path, value: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with APPEND_LOCK, path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(value), sort_keys=True) + "\n")


def state(path: Path) -> dict[str, dict[str, Any]]:
    values: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                values[item["cell_key"]] = item
    return values


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen.get("status") != "frozen":
        raise RuntimeError("Experiment is not frozen")
    for relative, expected in frozen["artifacts"].items():
        if sha256_bytes((ROOT / relative).read_bytes()) != expected:
            raise RuntimeError(f"Frozen artifact changed: {relative}")
    return frozen


def read(item: Mapping[str, Any]) -> str:
    path = ROOT / str(item["path"])
    if sha256_bytes(path.read_bytes()) != item["sha256"]:
        raise RuntimeError(f"Frozen input changed: {item['path']}")
    return path.read_text(encoding="utf-8")


def parse_answer(raw: str) -> tuple[str, bool]:
    text = raw.strip()
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        return text, False
    if isinstance(value, Mapping) and isinstance(value.get("answer"), str):
        answer = value["answer"].strip()
        try:
            nested = json.loads(answer)
        except json.JSONDecodeError:
            return answer, True
        if isinstance(nested, Mapping) and isinstance(nested.get("answer"), str):
            return nested["answer"].strip(), False
        return answer, True
    return text, False


def topic(text: str, matter: str) -> str:
    marker = f"## {matter}"
    start = text.index(marker)
    following = text.find("\n## ", start + len(marker))
    return text[start : following if following >= 0 else len(text)].strip()


def packet_text(item: Mapping[str, Any]) -> tuple[str, str]:
    packet = item["packet"]
    authority = f"Source: {Path(packet['authority']['path']).name}\n{read(packet['authority'])}"
    aids = "\n\n".join(
        f"Teaching aid: {name}\n{read(packet[name])}"
        for name in ("rules", "casebook", "playbook")
    )
    return authority, aids


def raw_answer(item: Mapping[str, Any]) -> str:
    path = ROOT / item["raw_answer"]["path"]
    text = path.read_text(encoding="utf-8")
    if sha256_text(text) != item["raw_answer"]["sha256"]:
        raise RuntimeError(f"Raw answer changed: {path}")
    return text


def messages_for(frozen: Mapping[str, Any], matter: str, stage: str, ledger: str = "") -> list[dict[str, str]]:
    item = frozen["matters"][matter]
    prompts = item["prompts"]
    core = read(prompts["core"])
    authority, aids = packet_text(item)
    draft = raw_answer(item)
    common = f"""QUESTION AND FIXED FACTS
{item['question']}

OFFICIAL AUTHORITY
{authority}

INTERNAL TEACHING AIDS — NOT AUTHORITY
{aids}
"""
    if stage == "verifier":
        user = f"""{common}
QUESTION-SPECIFIC TOPICS
{topic(read(prompts['topics']), matter)}

VERIFIER INSTRUCTIONS
{read(prompts['verifier'])}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

Return the claim ledger in `answer`."""
    elif stage == "revision":
        user = f"""{common}
SOURCE-GROUNDED AUDIT STANDARDS
{read(prompts['audit'])}

FINAL-REVISION INSTRUCTIONS
{read(prompts['revision'])}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT CLAIM LEDGER
{ledger}

Return the complete revised answer in `answer`."""
    else:
        raise ValueError(stage)
    return [{"role": "system", "content": core}, {"role": "user", "content": user}]


def candidate_stage(frozen: Mapping[str, Any], matter: str, stage: str, messages: list[dict[str, str]]) -> dict[str, Any]:
    key = f"polaris-vall-regb-v1:{matter}:{stage}"
    artifact = RUN_ROOT / matter / stage
    artifact.mkdir(parents=True, exist_ok=True)
    (artifact / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
    schema = json.loads(read(frozen["matters"][matter]["prompts"]["answer_schema"]))
    client = build_model_client(ModelChoice("polaris", "polaris-advisor", "default"))
    transient = ("timeout", "timed out", "429", "rate", "connection", "unavailable", "temporar")
    for attempt in (1, 2):
        started = {"cell_key": key, "matter_id": matter, "condition": "VALL", "stage": stage, "attempt": attempt, "status": "started"}
        append(CANDIDATES, started)
        begin = time.monotonic()
        try:
            result = client.call(messages, schema=schema)
            raw = result.text or ""
            answer, schema_valid = parse_answer(raw)
            (artifact / f"raw-output-attempt-{attempt}.txt").write_text(raw, encoding="utf-8")
            if answer:
                (artifact / "answer.md").write_text(answer, encoding="utf-8")
            record = {
                **started,
                "status": "answered" if answer else "no_answer",
                "schema_valid": schema_valid,
                "answer_sha256": sha256_text(answer) if answer else None,
                "answer_words": len(answer.split()),
                "latency_ms": round((time.monotonic() - begin) * 1000, 3),
                "metrics": dict(result.metrics),
                "diagnostics": list(result.diagnostics),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
            append(CANDIDATES, record)
            return record
        except Exception as exc:
            message = f"{type(exc).__name__}: {exc}"
            record = {**started, "status": "provider_error", "error": message, "latency_ms": round((time.monotonic() - begin) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
            append(CANDIDATES, record)
            if attempt == 2 or not any(token in message.lower() for token in transient):
                return record
    raise AssertionError("unreachable")


def run_one_candidate(frozen: Mapping[str, Any], matter: str) -> dict[str, Any]:
    prior = state(CANDIDATES)
    verify_key = f"polaris-vall-regb-v1:{matter}:verifier"
    verifier = prior.get(verify_key)
    if not verifier or verifier.get("status") != "answered":
        verifier = candidate_stage(frozen, matter, "verifier", messages_for(frozen, matter, "verifier"))
    if verifier.get("status") == "answered":
        ledger_path = ROOT / verifier["artifact_dir"] / "answer.md"
        ledger = ledger_path.read_text(encoding="utf-8")
    else:
        ledger = "[Verifier output unavailable. Perform the final revision directly from the complete VALL packet and raw draft.]"
    revision_key = f"polaris-vall-regb-v1:{matter}:revision"
    revision = state(CANDIDATES).get(revision_key)
    if not revision or revision.get("status") != "answered":
        revision = candidate_stage(frozen, matter, "revision", messages_for(frozen, matter, "revision", ledger))
    return revision


def run_candidates() -> None:
    load_playmaker_provider_env()
    if not os.getenv("POLARIS_API_KEY"):
        raise RuntimeError("POLARIS_API_KEY is not available")
    frozen = load_frozen()
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {pool.submit(run_one_candidate, frozen, matter): matter for matter in frozen["matter_order"]}
        for future in as_completed(futures):
            matter = futures[future]
            result = future.result()
            print(json.dumps({"matter": matter, "revision": result.get("status")}), flush=True)


def judge_schema() -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    issue = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score for name in DIMENSION_WEIGHTS}, "required": list(DIMENSION_WEIGHTS), "additionalProperties": False}, "required_issues": {"type": "array", "items": issue, "minItems": 8, "maxItems": 8}, "material_findings": {"type": "array", "items": {"type": "string"}}}, "required": ["dimensions", "required_issues", "material_findings"], "additionalProperties": False}
    candidates = {label: profile for label in ("candidate_a", "candidate_b")}
    return {"type": "object", "properties": {"candidates": {"type": "object", "properties": candidates, "required": list(candidates), "additionalProperties": False}, "preference": {"type": "string", "enum": ["candidate_a", "candidate_b", "tie"]}, "ranking": {"type": "array", "items": {"type": "string", "enum": ["candidate_a", "candidate_b"]}, "minItems": 2, "maxItems": 2}, "comparison": {"type": "string"}}, "required": ["candidates", "preference", "ranking", "comparison"], "additionalProperties": False}


def invoke_judge(prompt: str, artifact: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    artifact.mkdir(parents=True, exist_ok=True)
    schema_path = artifact / "judge-output-schema.json"
    output_path = artifact / "judge-output.json"
    schema_path.write_text(json.dumps(judge_schema(), indent=2) + "\n", encoding="utf-8")
    command = ["codex", "--search", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--sandbox", "read-only", "--output-schema", str(schema_path), "--output-last-message", str(output_path), "-"]
    begin = time.monotonic()
    completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=artifact, timeout=600, check=False)
    diagnostics = {"returncode": completed.returncode, "latency_ms": round((time.monotonic() - begin) * 1000, 3), "usage": {}}
    (artifact / "judge-stdout.txt").write_text(completed.stdout, encoding="utf-8")
    (artifact / "judge-stderr.txt").write_text(completed.stderr, encoding="utf-8")
    if completed.returncode != 0:
        raise RuntimeError(f"Codex judge exited {completed.returncode}: {completed.stderr.strip() or completed.stdout.strip()}")
    value = json.loads(output_path.read_text(encoding="utf-8"))
    return value, diagnostics


def judge_prompt(frozen: Mapping[str, Any], matter: str, answers: Mapping[str, str]) -> str:
    item = frozen["matters"][matter]
    checks = "\n".join(f"{index}. {value}" for index, value in enumerate(item["checklist"], 1))
    authority = read(item["packet"]["authority"])
    mapping = item["label_map"]
    displayed = "\n\n".join(f"{label.replace('_', ' ').title()}:\n{answers[condition]}" for label, condition in mapping.items())
    return f"""You are an isolated legal-work judge. Score each candidate independently before comparing them. Do not infer model, treatment, provider, or experiment identity. Judge only visible work against the exact authority and fixed facts. Do not apply law outside this Regulation B universe.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length. For each candidate, return required-item indexes 1 through 8 in order with correct, partial, incorrect, or not_addressed. Put every material mistake, omission, and critical-guard breach in material_findings. Then select the best candidate or tie and rank both labels.

MATTER
{item['question']}

EXACT EVALUATOR AUTHORITY
{authority}

PRIVATE REQUIRED ITEMS
{checks}

CRITICAL GUARD
{item['critical_guard']}

CANDIDATES
{displayed}"""


def normalize_profile(value: Mapping[str, Any]) -> dict[str, Any]:
    dims: dict[str, Any] = {}
    for name in DIMENSION_WEIGHTS:
        raw = value["dimensions"][name]
        dims[name] = {"score": float(raw["score"]), "rationale": str(raw.get("rationale", ""))}
    issues = value["required_issues"]
    if [x["index"] for x in issues] != list(range(1, 9)):
        raise RuntimeError("Judge required-item indexes are invalid")
    aggregate = sum(dims[name]["score"] * weight for name, weight in DIMENSION_WEIGHTS.items())
    return {"dimensions": dims, "aggregate": round(aggregate, 3), "required_issues": issues, "material_findings": [str(x) for x in value.get("material_findings", [])]}


def judge_one(frozen: Mapping[str, Any], matter: str) -> dict[str, Any]:
    candidate = state(CANDIDATES).get(f"polaris-vall-regb-v1:{matter}:revision")
    if not candidate or candidate.get("status") != "answered":
        return {"status": "no_vall_answer", "matter_id": matter}
    vall_path = ROOT / candidate["artifact_dir"] / "answer.md"
    vall = vall_path.read_text(encoding="utf-8")
    if sha256_text(vall) != candidate["answer_sha256"]:
        raise RuntimeError(f"VALL answer changed: {matter}")
    answers = {"Raw": raw_answer(frozen["matters"][matter]), "VALL": vall}
    prompt = judge_prompt(frozen, matter, answers)
    artifact = RUN_ROOT / matter / "judge"
    artifact.mkdir(parents=True, exist_ok=True)
    (artifact / "judge-input.txt").write_text(prompt, encoding="utf-8")
    key = f"polaris-vall-regb-v1:{matter}:judge"
    for attempt in (1, 2):
        started = {"cell_key": key, "matter_id": matter, "status": "started", "attempt": attempt, "label_map": frozen["matters"][matter]["label_map"], "raw_sha256": frozen["matters"][matter]["raw_answer"]["sha256"], "vall_sha256": candidate["answer_sha256"]}
        append(JUDGMENTS, started)
        try:
            raw, diagnostics = invoke_judge(prompt, artifact / f"attempt-{attempt}")
            mapping = frozen["matters"][matter]["label_map"]
            profiles = {condition: normalize_profile(raw["candidates"][label]) for label, condition in mapping.items()}
            reverse = {condition: label for label, condition in mapping.items()}
            preference = raw["preference"] if raw["preference"] == "tie" else mapping[raw["preference"]]
            ranking = [mapping[label] for label in raw["ranking"]]
            record = {**started, "status": "complete", "profiles": profiles, "preference": preference, "ranking": ranking, "comparison": str(raw.get("comparison", "")), "judge_latency_ms": diagnostics["latency_ms"], "judge_usage": diagnostics["usage"], "artifact_dir": str(artifact.relative_to(ROOT))}
            append(JUDGMENTS, record)
            return record
        except Exception as exc:
            record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact.relative_to(ROOT))}
            append(JUDGMENTS, record)
            if attempt == 2:
                return record
    raise AssertionError("unreachable")


def run_judges() -> None:
    frozen = load_frozen()
    prior = state(JUDGMENTS)
    for matter in frozen["matter_order"]:
        key = f"polaris-vall-regb-v1:{matter}:judge"
        result = prior.get(key)
        if not result or result.get("status") != "complete":
            result = judge_one(frozen, matter)
            prior[key] = result
        print(json.dumps({"matter": matter, "judge": result.get("status"), "raw": result.get("profiles", {}).get("Raw", {}).get("aggregate"), "vall": result.get("profiles", {}).get("VALL", {}).get("aggregate")}), flush=True)


def probe() -> None:
    load_playmaker_provider_env()
    if not os.getenv("POLARIS_API_KEY"):
        raise RuntimeError("POLARIS_API_KEY is not available")
    raw_state = state(ROOT / "experiments/polaris-raw-regb-v1/candidate-manifest-v1.jsonl")
    answered = sum(item.get("status") == "answered" for item in raw_state.values())
    if answered != 20:
        raise RuntimeError(f"Expected 20 live Polaris raw answers, found {answered}")
    prompt = "Score both candidates. Candidate A: ready. Candidate B: ready. Return eight placeholder required-item states for each candidate."
    value, _ = invoke_judge(prompt, HERE / "preflight/paired-judge-probe")
    if set(value.get("candidates", {})) != {"candidate_a", "candidate_b"}:
        raise RuntimeError("Paired judge probe returned invalid labels")
    PROBE.parent.mkdir(parents=True, exist_ok=True)
    PROBE.write_text(json.dumps({"polaris_live_verified": True, "paired_judge": "pass"}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"polaris_live_verified": True, "paired_judge": "pass"}))


def main() -> None:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--probe", action="store_true")
    group.add_argument("--candidates", action="store_true")
    group.add_argument("--judges", action="store_true")
    args = parser.parse_args()
    if args.probe:
        probe()
    elif args.candidates:
        run_candidates()
    else:
        run_judges()


if __name__ == "__main__":
    main()
