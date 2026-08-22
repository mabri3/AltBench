"""Run frozen source-free drafts, ten verifier arms, revisions, and blind judging."""

from __future__ import annotations

import argparse
from collections.abc import Mapping
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any

from altbench.contracts import ModelChoice
from altbench.judge import DIMENSION_WEIGHTS
from altbench.providers import build_model_client, load_playmaker_provider_env


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RUN_ROOT = HERE / "run-v1"
QUESTIONS = tuple(f"RB-0{i}" for i in range(1, 6))
LANES = ("luna", "gemini")
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDEFGHIJ")
ANSWER_SCHEMA_PATH = REPO / "experiments/reg-b-casebook/answer-only-schema-v1.json"


def text_digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def append(path: Path, record: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True) + "\n")


def latest(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                state[item["cell_key"]] = item
    return state


def load_frozen() -> dict[str, Any]:
    value = json.loads(FREEZE.read_text(encoding="utf-8"))
    if value.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in value["frozen_artifacts"].items():
        if sha256((REPO / relative).read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    return value


def read_record(item: Mapping[str, Any]) -> str:
    path = REPO / str(item["path"])
    if sha256(path.read_bytes()).hexdigest() != item["sha256"]:
        raise RuntimeError(f"source changed: {path}")
    return path.read_text(encoding="utf-8")


def authority(frozen: Mapping[str, Any], question: str, dose: str) -> list[tuple[str, str]]:
    if dose == "clean":
        records = frozen["doses"]["clean"]
    else:
        records = [frozen["doses"]["oracle"][question]]
    return [(Path(item["path"]).name, read_record(item)) for item in records]


def aids(frozen: Mapping[str, Any], arm: str) -> list[tuple[str, str]]:
    return [(name, read_record(frozen["aids"][name])) for name in frozen["packets"][arm]]


def render_sources(values: list[tuple[str, str]]) -> str:
    return "\n\n".join(f"Source: {name}\n{text}" for name, text in values)


def topic(frozen: Mapping[str, Any], question: str) -> str:
    text = read_record(frozen["prompts"]["topics"])
    marker = f"## {question}"
    start = text.index(marker)
    following = text.find("\n## ", start + len(marker))
    return text[start : following if following >= 0 else len(text)].strip()


def draft_messages(frozen: Mapping[str, Any], question: str) -> list[dict[str, str]]:
    core = read_record(frozen["prompts"]["core"])
    instructions = read_record(frozen["prompts"]["draft"])
    user = f"QUESTION AND FIXED FACTS\n{frozen['questions'][question]}\n\nDRAFT INSTRUCTIONS\n{instructions}\n\nReturn the complete draft in `answer`."
    return [{"role": "system", "content": core}, {"role": "user", "content": user}]


def verifier_messages(frozen: Mapping[str, Any], question: str, dose: str, arm: str, draft: str) -> list[dict[str, str]]:
    core = read_record(frozen["prompts"]["core"])
    aid_values = aids(frozen, arm)
    aid_text = "None." if not aid_values else render_sources([(f"Teaching aid: {name}", value) for name, value in aid_values])
    user = f"""QUESTION AND FIXED FACTS
{frozen['questions'][question]}

OFFICIAL AUTHORITY
{render_sources(authority(frozen, question, dose))}

INTERNAL TEACHING AIDS — NOT AUTHORITY
{aid_text}

QUESTION-SPECIFIC TOPICS
{topic(frozen, question)}

VERIFIER INSTRUCTIONS
{read_record(frozen['prompts']['verifier'])}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

Return the claim ledger in `answer`."""
    return [{"role": "system", "content": core}, {"role": "user", "content": user}]


def revision_messages(frozen: Mapping[str, Any], question: str, dose: str, arm: str, draft: str, ledger: str) -> list[dict[str, str]]:
    core = read_record(frozen["prompts"]["core"])
    aid_values = aids(frozen, arm)
    aid_text = "None." if not aid_values else render_sources([(f"Teaching aid: {name}", value) for name, value in aid_values])
    user = f"""QUESTION AND FIXED FACTS
{frozen['questions'][question]}

OFFICIAL AUTHORITY
{render_sources(authority(frozen, question, dose))}

INTERNAL TEACHING AIDS — NOT AUTHORITY
{aid_text}

SOURCE-GROUNDED AUDIT STANDARDS
{read_record(frozen['prompts']['audit'])}

FINAL-REVISION INSTRUCTIONS
{read_record(frozen['prompts']['revision'])}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT CLAIM LEDGER
{ledger}

Return the complete revised answer in `answer`."""
    return [{"role": "system", "content": core}, {"role": "user", "content": user}]


def parse_answer(raw: str) -> tuple[str | None, bool, list[str], str]:
    errors: list[str] = []
    shape = "plain_text"
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        value = None
        errors.append(f"invalid outer JSON: {exc}")
    answer = value.get("answer") if isinstance(value, Mapping) else None
    if isinstance(answer, str):
        shape = "answer_json"
        try:
            nested = json.loads(answer)
        except json.JSONDecodeError:
            nested = None
        if isinstance(nested, Mapping) and isinstance(nested.get("answer"), str) and nested["answer"].strip():
            answer = nested["answer"]
            shape = "nested_answer_json"
            errors.append("provider double-wrapped answer JSON; unwrapped once")
    if not isinstance(answer, str) or not answer.strip():
        answer = raw.strip() or None
        errors.append("missing non-empty answer field; preserved raw text")
    return answer.strip() if answer else None, shape == "answer_json", errors, shape


def retryable_error(exc: Exception) -> bool:
    text = f"{type(exc).__name__}: {exc}".casefold()
    return any(token in text for token in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))


def manifest(lane: str) -> Path:
    return HERE / f"candidate-manifest-{lane}-v1.jsonl"


def answer_from(record: Mapping[str, Any]) -> str:
    if record.get("status") != "answered":
        raise RuntimeError(f"answer unavailable: {record.get('cell_key')}")
    path = REPO / str(record["artifact_dir"]) / "answer.md"
    value = path.read_text(encoding="utf-8")
    if text_digest(value) != record["answer_sha256"]:
        raise RuntimeError(f"answer changed: {record.get('cell_key')}")
    return value


def candidate_call(*, model: Any, frozen: Mapping[str, Any], lane: str, question: str, dose: str | None, arm: str | None, stage: str, messages: list[dict[str, str]], path: Path, prior: dict[str, dict[str, Any]], recovery: bool = False) -> dict[str, Any]:
    condition = "draft" if stage == "draft" else f"{dose}:{arm}:{stage}"
    key = f"{lane}:{question}:{condition}"
    old = prior.get(key)
    if old and old.get("status") == "answered":
        print(f"SKIP {key}", flush=True)
        return old
    if old and old.get("status") == "technical_exhausted" and not recovery:
        print(f"SKIP_EXHAUSTED {key}", flush=True)
        return old
    start_attempt = int(old.get("attempt", 0)) + 1 if old else 1
    maximum = start_attempt if recovery else 3
    schema = json.loads(ANSWER_SCHEMA_PATH.read_text(encoding="utf-8"))
    for attempt in range(start_attempt, maximum + 1):
        artifact_dir = RUN_ROOT / lane / question / path / f"attempt-{attempt}"
        artifact_dir.mkdir(parents=True, exist_ok=False)
        started = {
            "cell_key": key, "status": "started", "lane": lane, "question": question,
            "dose": dose, "arm": arm, "stage": stage, "attempt": attempt,
            "message_sha256": text_digest(json.dumps(messages, sort_keys=True, ensure_ascii=False)),
        }
        append(manifest(lane), started)
        (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        began = time.monotonic()
        try:
            result = model.call(messages, schema=schema)
            raw = result.text or ""
            answer, schema_valid, errors, shape = parse_answer(raw)
            (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
            if answer:
                (artifact_dir / "answer.md").write_text(answer, encoding="utf-8")
            record = {
                **started,
                "status": "answered" if answer else "empty_output",
                "answer_sha256": text_digest(answer) if answer else None,
                "words": len(answer.split()) if answer else 0,
                "schema_valid": schema_valid,
                "wrapper_shape": shape,
                "parse_errors": errors,
                "metrics": dict(result.metrics),
                "diagnostics": list(result.diagnostics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact_dir.relative_to(REPO)),
            }
        except Exception as exc:
            record = {
                **started,
                "status": "provider_error",
                "error": f"{type(exc).__name__}: {exc}",
                "retryable": retryable_error(exc),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact_dir.relative_to(REPO)),
            }
        append(manifest(lane), record)
        prior[key] = record
        print("CANDIDATE_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "answered":
            return record
        if attempt < maximum:
            time.sleep(2 ** min(attempt, 3))
    exhausted = {**prior[key], "status": "technical_exhausted", "cell_key": key}
    append(manifest(lane), exhausted)
    prior[key] = exhausted
    return exhausted


def run_candidates(frozen: Mapping[str, Any], lane: str, recovery: bool = False) -> None:
    path = manifest(lane)
    prior = latest(path)
    model = build_model_client(ModelChoice(**frozen["models"][lane]))
    for question in QUESTIONS:
        draft_record = candidate_call(model=model, frozen=frozen, lane=lane, question=question, dose=None, arm=None, stage="draft", messages=draft_messages(frozen, question), path=Path("draft"), prior=prior, recovery=recovery)
        if draft_record.get("status") != "answered":
            continue
        draft = answer_from(draft_record)
        for condition in frozen["schedule"][f"{lane}:{question}"]["condition_order"]:
            dose, arm = condition.split(":")
            ledger_record = candidate_call(model=model, frozen=frozen, lane=lane, question=question, dose=dose, arm=arm, stage="verifier", messages=verifier_messages(frozen, question, dose, arm, draft), path=Path(dose) / arm / "verifier", prior=prior, recovery=recovery)
            if ledger_record.get("status") != "answered":
                continue
            ledger = answer_from(ledger_record)
            candidate_call(model=model, frozen=frozen, lane=lane, question=question, dose=dose, arm=arm, stage="revision", messages=revision_messages(frozen, question, dose, arm, draft, ledger), path=Path(dose) / arm / "revision", prior=prior, recovery=recovery)


def judge_schema() -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    issue = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score for name in DIMENSION_WEIGHTS}, "required": list(DIMENSION_WEIGHTS), "additionalProperties": False}, "required_issues": {"type": "array", "items": issue, "minItems": 8, "maxItems": 8}, "material_findings": {"type": "array", "items": {"type": "string"}}}, "required": ["dimensions", "required_issues", "material_findings"], "additionalProperties": False}
    return {"type": "object", "properties": {"candidates": {"type": "object", "properties": {label: profile for label in LABELS}, "required": list(LABELS), "additionalProperties": False}, "preference": {"type": "string", "enum": [*LABELS, "tie"]}, "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": 10, "maxItems": 10}, "comparison": {"type": "string"}}, "required": ["candidates", "preference", "ranking", "comparison"], "additionalProperties": False}


def judge_prompt(frozen: Mapping[str, Any], question: str, mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    checks = "\n".join(f"{index}. {item}" for index, item in enumerate(frozen["checklists"][question], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[condition]}" for label, condition in mapping.items())
    return f"""You are an isolated legal-work judge. Score each candidate independently before ranking or comparing them. Do not infer model, authority dose, teaching aid, provider, or experiment identity. Judge only visible work against the supplied current authority and fixed facts.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length by itself.

For each required item, return exactly one indexed status in order: correct, partial, incorrect, or not_addressed. Mark partial only when the material proposition is present but incomplete. After all independent scores are complete, select the best answer or tie and rank all ten labels from best to worst.

MATTER
{frozen['questions'][question]}

SUPPLIED CURRENT OFFICIAL AUTHORITY FOR EVALUATION
{render_sources(authority(frozen, question, 'clean'))}

PRIVATE REQUIRED ITEMS
{checks}

CANDIDATES
{candidates}
"""


def normalize_judgment(value: Mapping[str, Any], mapping: Mapping[str, str]) -> dict[str, Any]:
    reverse = {label: condition for label, condition in mapping.items()}
    if set(value["candidates"]) != set(LABELS) or len(set(value["ranking"])) != 10:
        raise RuntimeError("invalid judge label coverage")
    profiles: dict[str, Any] = {}
    for label, condition in mapping.items():
        item = value["candidates"][label]
        issues = item["required_issues"]
        if [entry["index"] for entry in issues] != list(range(1, 9)):
            raise RuntimeError(f"invalid issue indexes for {label}")
        dimensions = {name: {"score": float(item["dimensions"][name]["score"]), "rationale": str(item["dimensions"][name]["rationale"])} for name in DIMENSION_WEIGHTS}
        aggregate = sum(dimensions[name]["score"] * weight for name, weight in DIMENSION_WEIGHTS.items())
        profiles[condition] = {"dimensions": dimensions, "aggregate": round(aggregate, 3), "required_issues": issues, "material_findings": item["material_findings"]}
    return {"profiles": profiles, "preference": value["preference"] if value["preference"] == "tie" else reverse[value["preference"]], "ranking": [reverse[label] for label in value["ranking"]], "comparison": value["comparison"]}


def judge_manifest(lane: str) -> Path:
    return HERE / f"judge-manifest-{lane}-v1.jsonl"


def run_judges(frozen: Mapping[str, Any], lane: str, recovery: bool = False) -> None:
    candidates = latest(manifest(lane))
    path = judge_manifest(lane)
    prior = latest(path)
    for question in QUESTIONS:
        key = f"{lane}:{question}:judge"
        old = prior.get(key)
        if old and old.get("status") == "complete":
            print(f"SKIP {key}", flush=True)
            continue
        if old and old.get("status") == "technical_exhausted" and not recovery:
            print(f"SKIP_EXHAUSTED {key}", flush=True)
            continue
        mapping = frozen["schedule"][f"{lane}:{question}"]["label_map"]
        answers: dict[str, str] = {}
        for condition in frozen["conditions"]:
            dose, arm = condition.split(":")
            record = candidates.get(f"{lane}:{question}:{dose}:{arm}:revision")
            if not record or record.get("status") != "answered":
                print(f"NO_JUDGE {key}; missing {condition}", flush=True)
                answers = {}
                break
            answers[condition] = answer_from(record)
        if not answers:
            continue
        prompt = judge_prompt(frozen, question, mapping, answers)
        start_attempt = int(old.get("attempt", 0)) + 1 if old else 1
        maximum = start_attempt if recovery else 3
        for attempt in range(start_attempt, maximum + 1):
            artifact_dir = RUN_ROOT / lane / question / "judge" / f"attempt-{attempt}"
            artifact_dir.mkdir(parents=True, exist_ok=False)
            schema_path = artifact_dir / "schema.json"
            output_path = artifact_dir / "output.json"
            schema_path.write_text(json.dumps(judge_schema(), indent=2) + "\n", encoding="utf-8")
            (artifact_dir / "input.txt").write_text(prompt, encoding="utf-8")
            started = {"cell_key": key, "status": "started", "lane": lane, "question": question, "attempt": attempt, "mapping": mapping, "answer_sha256": {condition: text_digest(answer) for condition, answer in answers.items()}, "prompt_sha256": text_digest(prompt)}
            append(path, started)
            with tempfile.TemporaryDirectory(prefix="altbench-neutral-judge-") as temporary:
                command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
                began = time.monotonic()
                completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
            (artifact_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
            (artifact_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
            try:
                if completed.returncode != 0 or not output_path.exists():
                    raise RuntimeError(f"Sol returned {completed.returncode}")
                normalized = normalize_judgment(json.loads(output_path.read_text(encoding="utf-8")), mapping)
                record = {**started, "status": "complete", **normalized, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(REPO))}
            except Exception as exc:
                record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(REPO))}
            append(path, record)
            prior[key] = record
            print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
            if record["status"] == "complete":
                break
            if attempt < maximum:
                time.sleep(2 ** min(attempt, 3))
        if prior[key]["status"] != "complete":
            exhausted = {**prior[key], "status": "technical_exhausted"}
            append(path, exhausted)
            prior[key] = exhausted


def preflight(frozen: Mapping[str, Any], lane: str) -> None:
    cells = [f"{lane}:{question}" for question in QUESTIONS]
    for cell in cells:
        schedule = frozen["schedule"][cell]
        if set(schedule["condition_order"]) != set(frozen["conditions"]):
            raise RuntimeError(f"condition mismatch: {cell}")
        if set(schedule["label_map"]) != set(LABELS) or set(schedule["label_map"].values()) != set(frozen["conditions"]):
            raise RuntimeError(f"label mismatch: {cell}")
    print(json.dumps({"status": "PASS", "lane": lane, "questions": 5, "drafts": 5, "verifiers": 50, "revisions": 50, "judges": 5}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all", "recover-candidates", "recover-judge"), default="all")
    args = parser.parse_args()
    frozen = load_frozen()
    if args.phase == "check":
        preflight(frozen, args.lane)
        return
    load_playmaker_provider_env()
    if args.phase in ("candidates", "all"):
        run_candidates(frozen, args.lane)
    if args.phase in ("judge", "all"):
        run_judges(frozen, args.lane)
    if args.phase == "recover-candidates":
        run_candidates(frozen, args.lane, recovery=True)
    if args.phase == "recover-judge":
        run_judges(frozen, args.lane, recovery=True)


if __name__ == "__main__":
    main()
