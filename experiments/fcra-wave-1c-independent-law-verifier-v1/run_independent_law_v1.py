"""Run the frozen Luna Statement A probe and five paired Sol judgments."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V3_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v3/run_wave1c_v3.py"
spec = importlib.util.spec_from_file_location("wave1c_v3", V3_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load prior Wave 1C runner")
v3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v3)
base = v3.base
base.HERE = HERE
base.FREEZE = HERE / "freeze-manifest-v1.json"
base.RUN_ROOT = HERE / "run-v1"
base.QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")
base.LANES = ("luna",)
base.LABELS = ("Candidate A", "Candidate B")
base.ANSWER_SCHEMA_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"
QUESTIONS = base.QUESTIONS
COMBINED = QUESTIONS[:3]
SINGLE = QUESTIONS[3:]
CONDITIONS = ("control", "statement_a")
LABELS = base.LABELS
WEIGHTS = v3.DIMENSION_WEIGHTS


def load_frozen() -> dict[str, Any]:
    value = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if value.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    return value


def read_record(item: Mapping[str, Any]) -> str:
    return base.read_record(item)


def question_block(frozen: Mapping[str, Any], qid: str) -> str:
    item = frozen["questions"][qid]
    facts = "\n".join(f"- {fact}" for fact in item["facts"])
    return f"QUESTION\n{item['question']}\n\nFIXED FACTS\n{facts}"


def packet(frozen: Mapping[str, Any], qid: str) -> str:
    return read_record(frozen["authority"][qid]).rstrip()


def core(frozen: Mapping[str, Any]) -> str:
    return read_record(frozen["prompts"]["core"]).rstrip()


def draft_messages(frozen: Mapping[str, Any], qid: str) -> list[dict[str, str]]:
    user = f"""{read_record(frozen['prompts']['draft']).rstrip()}

{question_block(frozen, qid)}

Return the complete draft in `answer`."""
    return [{"role": "system", "content": core(frozen)}, {"role": "user", "content": user}]


def verifier_messages(frozen: Mapping[str, Any], qid: str, condition: str, draft: str) -> list[dict[str, str]]:
    instruction = frozen["control_verifier" if condition == "control" else "treatment_verifier"]["text"].rstrip()
    user = f"""{instruction}

{question_block(frozen, qid)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

CANDIDATE PACKET
{packet(frozen, qid)}

Return the complete issue ledger in `answer`."""
    return [{"role": "system", "content": core(frozen)}, {"role": "user", "content": user}]


def revision_messages(frozen: Mapping[str, Any], qid: str, draft: str, ledger: str) -> list[dict[str, str]]:
    user = f"""{read_record(frozen['prompts']['revision']).rstrip()}

{question_block(frozen, qid)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT VERIFIER LEDGER
{ledger}

CANDIDATE PACKET
{packet(frozen, qid)}

Return the complete final answer in `answer`."""
    return [{"role": "system", "content": core(frozen)}, {"role": "user", "content": user}]


def call(model: Any, frozen: Mapping[str, Any], qid: str, condition: str | None, stage: str, messages: list[dict[str, str]], prior: dict[str, dict[str, Any]], recovery: bool) -> dict[str, Any]:
    return base.candidate_call(model=model, frozen=frozen, lane="luna", question=qid, dose=None if stage == "draft" else "exact", arm=condition, stage=stage, messages=messages, path=Path("draft") if stage == "draft" else Path("exact") / str(condition) / stage, prior=prior, recovery=recovery)


def run_candidates(frozen: Mapping[str, Any], recovery: bool = False) -> None:
    prior = base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    model = base.build_model_client(base.ModelChoice(**frozen["candidate"]))
    for qid in QUESTIONS:
        if qid in COMBINED:
            draft = read_record(frozen["stored_combined_controls"][qid]["draft"])
            order = ("statement_a",)
        else:
            draft_record = call(model, frozen, qid, None, "draft", draft_messages(frozen, qid), prior, recovery)
            if draft_record.get("status") != "answered":
                continue
            draft = base.answer_from(draft_record)
            order = CONDITIONS
        for condition in order:
            verifier = call(model, frozen, qid, condition, "verifier", verifier_messages(frozen, qid, condition, draft), prior, recovery)
            if verifier.get("status") != "answered":
                continue
            call(model, frozen, qid, condition, "revision", revision_messages(frozen, qid, draft, base.answer_from(verifier)), prior, recovery)


def score_schema() -> dict[str, Any]:
    return {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}


def judge_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    item = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}
    guard = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["index", "status", "explanation", "exact_answer_text"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score_schema() for name in WEIGHTS}, "required": list(WEIGHTS), "additionalProperties": False}, "required_items": {"type": "array", "items": item, "minItems": len(frozen["required_items"][qid]), "maxItems": len(frozen["required_items"][qid])}, "critical_guards": {"type": "array", "items": guard, "minItems": len(frozen["critical_guards"][qid]), "maxItems": len(frozen["critical_guards"][qid])}, "material_legal_errors": {"type": "array", "items": {"type": "string"}}, "material_omissions": {"type": "array", "items": {"type": "string"}}, "citation_findings": {"type": "array", "items": {"type": "string"}}, "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}}, "overall_rationale": {"type": "string"}}, "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"], "additionalProperties": False}
    return {"type": "object", "properties": {"question_id": {"type": "string", "enum": [qid]}, "candidates": {"type": "object", "properties": {label: profile for label in LABELS}, "required": list(LABELS), "additionalProperties": False}, "preference": {"type": "string", "enum": [*LABELS, "tie"]}, "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": 2, "maxItems": 2}, "comparison": {"type": "string"}}, "required": ["question_id", "candidates", "preference", "ranking", "comparison"], "additionalProperties": False}


def answer_for(frozen: Mapping[str, Any], qid: str, condition: str, candidates: Mapping[str, Mapping[str, Any]]) -> str:
    if condition == "control" and qid in COMBINED:
        return read_record(frozen["stored_combined_controls"][qid]["final"])
    record = candidates.get(f"luna:{qid}:exact:{condition}:revision")
    if not record or record.get("status") != "answered":
        raise RuntimeError(f"missing final: {qid}:{condition}")
    return base.answer_from(record)


def judge_prompt(frozen: Mapping[str, Any], qid: str, mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    required = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["required_items"][qid], 1))
    guards = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["critical_guards"][qid], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[condition]}" for label, condition in mapping.items())
    return f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, arm, or experiment identity. Use only the fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

For each candidate, return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the better candidate or tie and rank both labels.

{question_block(frozen, qid)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{packet(frozen, qid)}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""


def normalize(value: Mapping[str, Any], mapping: Mapping[str, str], frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    reverse = {label: condition for label, condition in mapping.items()}
    if set(value["candidates"]) != set(LABELS) or set(value["ranking"]) != set(LABELS):
        raise RuntimeError("invalid judge labels")
    profiles = {}
    for label, condition in mapping.items():
        profile = value["candidates"][label]
        if [x["index"] for x in profile["required_items"]] != list(range(1, len(frozen["required_items"][qid]) + 1)):
            raise RuntimeError("invalid item indexes")
        if [x["index"] for x in profile["critical_guards"]] != list(range(1, len(frozen["critical_guards"][qid]) + 1)):
            raise RuntimeError("invalid guard indexes")
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        profiles[condition] = profile
    return {"profiles": profiles, "preference": value["preference"] if value["preference"] == "tie" else reverse[value["preference"]], "ranking": [reverse[x] for x in value["ranking"]], "comparison": value["comparison"]}


def run_judges(frozen: Mapping[str, Any], recovery: bool = False) -> None:
    candidates = base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    manifest = HERE / "judge-manifest-luna-v1.jsonl"
    prior = base.latest(manifest)
    for qid in QUESTIONS:
        key = f"luna:{qid}:judge"
        if prior.get(key, {}).get("status") == "complete":
            continue
        answers = {condition: answer_for(frozen, qid, condition, candidates) for condition in CONDITIONS}
        mapping = frozen["schedule"][qid]
        prompt = judge_prompt(frozen, qid, mapping, answers)
        start = int(prior.get(key, {}).get("attempt", 0)) + 1
        maximum = start if recovery else 3
        for attempt in range(start, maximum + 1):
            artifact = HERE / "run-v1/luna" / qid / "judge" / f"attempt-{attempt}"
            artifact.mkdir(parents=True, exist_ok=False)
            schema_path = artifact / "schema.json"; output_path = artifact / "output.json"
            schema_path.write_text(json.dumps(judge_schema(frozen, qid), indent=2) + "\n")
            (artifact / "input.txt").write_text(prompt)
            started = {"cell_key": key, "status": "started", "lane": "luna", "question": qid, "attempt": attempt, "mapping": mapping, "answer_sha256": {c: base.text_digest(a) for c, a in answers.items()}, "prompt_sha256": base.text_digest(prompt)}
            base.append(manifest, started)
            command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
            began = time.monotonic()
            with tempfile.TemporaryDirectory(prefix="altbench-statement-a-") as tmp:
                completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=tmp)
            (artifact / "stdout.txt").write_text(completed.stdout); (artifact / "stderr.txt").write_text(completed.stderr)
            try:
                if completed.returncode != 0 or not output_path.exists():
                    raise RuntimeError(f"Sol returned {completed.returncode}")
                result = {**started, "status": "complete", **normalize(json.loads(output_path.read_text()), mapping, frozen, qid), "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
            except Exception as exc:
                result = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
            base.append(manifest, result); prior[key] = result
            print("JUDGE_DONE " + json.dumps(result, sort_keys=True), flush=True)
            if result["status"] == "complete":
                break
            if attempt < maximum:
                time.sleep(2 ** attempt)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all", "recover-candidates", "recover-judge"), default="all")
    args = parser.parse_args(); frozen = load_frozen()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True); return
    base.load_playmaker_provider_env()
    if args.phase in ("candidates", "all"): run_candidates(frozen)
    if args.phase in ("judge", "all"): run_judges(frozen)
    if args.phase == "recover-candidates": run_candidates(frozen, True)
    if args.phase == "recover-judge": run_judges(frozen, True)


if __name__ == "__main__":
    main()
