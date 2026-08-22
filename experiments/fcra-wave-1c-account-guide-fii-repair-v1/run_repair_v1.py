"""Run one account-only corrected-guide sample and one blind three-way judgment."""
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
PRIOR = ROOT / "experiments/fcra-wave-1c-isolated-question-guide-v2"
QID = "W1C-ACCOUNT"
CONDITIONS = ("control", "old_guide", "repaired_guide")
LABELS = ("Candidate A", "Candidate B", "Candidate C")

spec = importlib.util.spec_from_file_location("clean_guide", PRIOR / "run_clean_v1.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load clean guide runner")
clean = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clean)
base = clean.base
WEIGHTS = clean.WEIGHTS
base.HERE = HERE
base.FREEZE = HERE / "freeze-manifest-v1.json"
base.RUN_ROOT = HERE / "run-v1"
base.QUESTIONS = (QID,)
base.LANES = ("luna",)
base.LABELS = LABELS
base.ANSWER_SCHEMA_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"


def load_frozen() -> dict[str, Any]:
    value = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if value.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    return value


def read_record(item: Mapping[str, Any]) -> str:
    return base.read_record(item)


def verifier_messages(frozen: Mapping[str, Any], draft: str) -> list[dict[str, str]]:
    user = f"""{frozen['repaired_verifier']['text'].rstrip()}

{clean.question_block(frozen, QID)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

CANDIDATE PACKET
{clean.packet(frozen, QID)}

Return the complete issue ledger in `answer`."""
    return [{"role": "system", "content": clean.core(frozen)}, {"role": "user", "content": user}]


def run_candidates(frozen: Mapping[str, Any], recovery: bool = False) -> None:
    records = base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    draft = read_record(frozen["reused"]["draft"])
    model = base.build_model_client(base.ModelChoice(**frozen["candidate"]))
    verifier = base.candidate_call(
        model=model, frozen=frozen, lane="luna", question=QID, dose="exact",
        arm="repaired_guide", stage="verifier", messages=verifier_messages(frozen, draft),
        path=Path("exact/repaired_guide/verifier"), prior=records, recovery=recovery,
    )
    if verifier.get("status") != "answered":
        return
    model = base.build_model_client(base.ModelChoice(**frozen["candidate"]))
    base.candidate_call(
        model=model, frozen=frozen, lane="luna", question=QID, dose="exact",
        arm="repaired_guide", stage="revision",
        messages=clean.revision_messages(frozen, QID, draft, base.answer_from(verifier)),
        path=Path("exact/repaired_guide/revision"), prior=records, recovery=recovery,
    )


def score_schema() -> dict[str, Any]:
    return {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}


def judge_schema(frozen: Mapping[str, Any]) -> dict[str, Any]:
    item = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}
    guard = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["index", "status", "explanation", "exact_answer_text"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score_schema() for name in WEIGHTS}, "required": list(WEIGHTS), "additionalProperties": False}, "required_items": {"type": "array", "items": item, "minItems": len(frozen["required_items"][QID]), "maxItems": len(frozen["required_items"][QID])}, "critical_guards": {"type": "array", "items": guard, "minItems": len(frozen["critical_guards"][QID]), "maxItems": len(frozen["critical_guards"][QID])}, "material_legal_errors": {"type": "array", "items": {"type": "string"}}, "material_omissions": {"type": "array", "items": {"type": "string"}}, "citation_findings": {"type": "array", "items": {"type": "string"}}, "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}}, "overall_rationale": {"type": "string"}}, "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"], "additionalProperties": False}
    return {"type": "object", "properties": {"question_id": {"type": "string", "enum": [QID]}, "candidates": {"type": "object", "properties": {label: profile for label in LABELS}, "required": list(LABELS), "additionalProperties": False}, "preference": {"type": "string", "enum": [*LABELS, "tie"]}, "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": 3, "maxItems": 3}, "comparison": {"type": "string"}}, "required": ["question_id", "candidates", "preference", "ranking", "comparison"], "additionalProperties": False}


def answers_for(frozen: Mapping[str, Any]) -> dict[str, str]:
    records = base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    repaired = records.get(f"luna:{QID}:exact:repaired_guide:revision")
    if not repaired or repaired.get("status") != "answered":
        raise RuntimeError("missing repaired final")
    return {
        "control": read_record(frozen["reused"]["control_final"]),
        "old_guide": read_record(frozen["reused"]["old_guide_final"]),
        "repaired_guide": base.answer_from(repaired),
    }


def judge_prompt(frozen: Mapping[str, Any], mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    required = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["required_items"][QID], 1))
    guards = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["critical_guards"][QID], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[condition]}" for label, condition in mapping.items())
    return f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, arm, or experiment identity. Use only this question's fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

For each candidate, return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the best candidate or tie and rank all three labels.

{clean.question_block(frozen, QID)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{clean.packet(frozen, QID)}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""


def normalize(value: Mapping[str, Any], mapping: Mapping[str, str], frozen: Mapping[str, Any]) -> dict[str, Any]:
    reverse = {label: condition for label, condition in mapping.items()}
    if set(value["candidates"]) != set(LABELS) or set(value["ranking"]) != set(LABELS) or len(value["ranking"]) != 3:
        raise RuntimeError("invalid judge labels")
    profiles = {}
    for label, condition in mapping.items():
        profile = value["candidates"][label]
        if [x["index"] for x in profile["required_items"]] != list(range(1, len(frozen["required_items"][QID]) + 1)):
            raise RuntimeError("invalid required-item indexes")
        if [x["index"] for x in profile["critical_guards"]] != list(range(1, len(frozen["critical_guards"][QID]) + 1)):
            raise RuntimeError("invalid guard indexes")
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        profiles[condition] = profile
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {"profiles": profiles, "preference": preference, "ranking": [reverse[x] for x in value["ranking"]], "comparison": value["comparison"]}


def run_judge(frozen: Mapping[str, Any], recovery: bool = False) -> None:
    manifest = HERE / "judge-manifest-luna-v1.jsonl"
    existing = base.latest(manifest)
    key = f"luna:{QID}:judge"
    if existing.get(key, {}).get("status") == "complete":
        return
    answers = answers_for(frozen)
    mapping = frozen["schedule"]["label_map"]
    prompt = judge_prompt(frozen, mapping, answers)
    start = int(existing.get(key, {}).get("attempt", 0)) + 1
    maximum = start if recovery else 3
    for attempt in range(start, maximum + 1):
        artifact = HERE / "run-v1/luna" / QID / "judge" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(judge_schema(frozen), indent=2) + "\n")
        (artifact / "input.txt").write_text(prompt)
        started = {"cell_key": key, "status": "started", "lane": "luna", "question": QID, "attempt": attempt, "mapping": mapping, "answer_sha256": {condition: base.text_digest(answer) for condition, answer in answers.items()}, "prompt_sha256": base.text_digest(prompt)}
        base.append(manifest, started)
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="altbench-account-fii-repair-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            result = {**started, "status": "complete", **normalize(json.loads(output_path.read_text()), mapping, frozen), "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            result = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        base.append(manifest, result)
        print("JUDGE_DONE " + json.dumps(result, sort_keys=True), flush=True)
        if result["status"] == "complete":
            break
        if attempt < maximum:
            time.sleep(2 ** attempt)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all", "recover-candidates", "recover-judge"), default="all")
    args = parser.parse_args()
    frozen = load_frozen()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    base.load_playmaker_provider_env()
    if args.phase in ("candidates", "all"):
        run_candidates(frozen)
    if args.phase in ("judge", "all"):
        run_judge(frozen)
    if args.phase == "recover-candidates":
        run_candidates(frozen, True)
    if args.phase == "recover-judge":
        run_judge(frozen, True)


if __name__ == "__main__":
    main()
