"""Run candidates and blinded Sol reviews for the casebook factorial."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import subprocess
import time
from pathlib import Path
from typing import Any, Mapping

from altbench.judge import DIMENSION_WEIGHTS


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/reg-b-casebook"
PREFIX = "oracle-casebook-factorial-v1"
LANES = ("luna", "gemini", "deepseek")
ARMS = (
    "C_casebook",
    "CR_casebook_rules",
    "CP_casebook_playbook",
    "CRP_casebook_rules_playbook",
)
LABELS = ("Candidate A", "Candidate B", "Candidate C", "Candidate D")


def load_base():
    path = ROOT / "experiments/context-precision-v1/run_context_precision_v1.py"
    spec = importlib.util.spec_from_file_location("context_precision_for_casebook_factorial", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load base runner")
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    base.HERE = HERE
    base.FREEZE = HERE / "freeze-manifest-v1.json"
    base.RUN_ROOT = HERE / "run-v1"
    base.PREFIX = PREFIX
    base.NEW_DOSES = ("oracle",)
    base.ALL_DOSES = ("oracle",)
    base.ARMS = ARMS
    base.candidate_manifest = lambda lane: HERE / f"candidate-manifest-{lane}-v1.jsonl"
    base.judge_manifest = lambda lane: HERE / f"judge-manifest-{lane}-v1.jsonl"

    def sources_for(frozen, dose, arm):
        sources = [(item["name"], (ROOT / item["path"]).read_text(encoding="utf-8").rstrip("\n")) for item in frozen["doses"][dose]]
        sources.append(("casebook-v2.md", (ROOT / frozen["common_casebook"]["path"]).read_text(encoding="utf-8")))
        if frozen["factors"][arm]["rules"]:
            sources.append(("matched-rule-summary-v2.md", (ROOT / frozen["rules"]["path"]).read_text(encoding="utf-8")))
        if frozen["factors"][arm]["playbook"]:
            sources.append(("adverse-action-playbook-v1.md", (ROOT / frozen["playbook"]["path"]).read_text(encoding="utf-8")))
        return sources

    base.sources_for = sources_for
    return base


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def profile_schema(check_count: int) -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    issue = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "incorrect", "missing", "not_applicable"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score for name in DIMENSION_WEIGHTS}, "required": list(DIMENSION_WEIGHTS), "additionalProperties": False}, "required_issues": {"type": "array", "items": issue, "minItems": check_count, "maxItems": check_count}, "material_findings": {"type": "array", "items": {"type": "string"}}}, "required": ["dimensions", "required_issues", "material_findings"], "additionalProperties": False}
    return {"type": "object", "properties": {"candidates": {"type": "object", "properties": {label: profile for label in LABELS}, "required": list(LABELS), "additionalProperties": False}, "preference": {"type": "string", "enum": [*LABELS, "tie"]}, "comparison": {"type": "string"}}, "required": ["candidates", "preference", "comparison"], "additionalProperties": False}


def review_prompt(base, frozen: Mapping[str, Any], question: str, mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    checks = "\n".join(f"{index}. {item}" for index, item in enumerate(frozen["checklists"][question], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[arm]}" for label, arm in mapping.items())
    return f"""You are an isolated legal-work judge. Score each candidate independently, then compare all four. Do not infer model, treatment, or experiment identity. Judge only the visible work and the supplied-authority boundary.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale.

For every required issue, return exactly one indexed status: correct, incorrect, missing, or not_applicable. Use each required index exactly once and in order. Prefer the best legal work overall or tie.

MATTER
{frozen['questions'][question]}

SUPPLIED AUTHORITY
{base.authority_text(frozen, 'oracle')}

MATCHED RULE SUMMARY FOR EVALUATION
{(ROOT / frozen['rules']['path']).read_text(encoding='utf-8')}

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
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {"profiles": profiles, "preference": preference, "comparison": value["comparison"]}


def preflight(base, frozen: Mapping[str, Any], lane: str) -> None:
    counts = {arm: {label: 0 for label in LABELS} for arm in ARMS}
    for question in frozen["questions"]:
        item = frozen["schedule"][f"oracle:{lane}:{question}"]
        if sorted(item["candidate_order"]) != sorted(ARMS):
            raise RuntimeError(f"Invalid arm order for {lane}:{question}")
        if set(item["label_map"]) != set(LABELS) or set(item["label_map"].values()) != set(ARMS):
            raise RuntimeError(f"Invalid label map for {lane}:{question}")
        for label, arm in item["label_map"].items():
            counts[arm][label] += 1
    for path_record in (frozen["common_casebook"], frozen["rules"], frozen["playbook"]):
        path = ROOT / path_record["path"]
        if digest(path.read_bytes()) != path_record["sha256"]:
            raise RuntimeError(f"Source hash mismatch: {path}")
    print(json.dumps({"status": "PASS", "lane": lane, "new_candidates": 20, "sol_judgments": 5, "label_counts": counts}, indent=2))


def run_judgments(base, frozen: Mapping[str, Any], lane: str) -> None:
    manifest = base.judge_manifest(lane)
    existing = base.state(manifest)
    candidates = base.state(base.candidate_manifest(lane))
    for question in frozen["questions"]:
        key = f"{PREFIX}:{lane}:oracle:{question}:judge"
        if existing.get(key, {}).get("status") == "complete":
            print(f"SKIP {key}", flush=True)
            continue
        mapping = frozen["schedule"][f"oracle:{lane}:{question}"]["label_map"]
        answers = {}
        for arm in ARMS:
            candidate_key = f"{PREFIX}:{lane}:oracle:{question}:{arm}"
            answers[arm] = base.candidate_output(candidates[candidate_key])
        hashes = {arm: base.sha256_text(answer) for arm, answer in answers.items()}
        artifact_dir = HERE / "run-v1" / lane / "oracle" / question / "judge"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        prompt = review_prompt(base, frozen, question, mapping, answers)
        schema = profile_schema(len(frozen["checklists"][question]))
        (artifact_dir / "review-input.txt").write_text(prompt, encoding="utf-8")
        (artifact_dir / "review-schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        started = {"cell_key": key, "status": "started", "kind": "judge", "lane": lane, "dose": "oracle", "question": question, "mapping": mapping, "answer_sha256": hashes, "prompt_sha256": base.sha256_text(prompt)}
        base.append(manifest, started)
        began = time.monotonic()
        output_path = artifact_dir / "review-output.json"
        command = ["codex", "--search", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--sandbox", "read-only", "--output-schema", str(artifact_dir / "review-schema.json"), "--output-last-message", str(output_path), "-"]
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True)
        (artifact_dir / "review-stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact_dir / "review-stderr.txt").write_text(completed.stderr, encoding="utf-8")
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            output = normalize(json.loads(output_path.read_text(encoding="utf-8")), mapping)
            record = {**started, "status": "complete", **output, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        base.append(manifest, record)
        existing[key] = record
        print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all"), default="all")
    args = parser.parse_args()
    base = load_base()
    base.load_playmaker_provider_env()
    frozen = base.load_frozen()
    if args.phase == "check":
        preflight(base, frozen, args.lane)
    if args.phase in ("candidates", "all"):
        base.run_candidates(args.lane, frozen)
    if args.phase in ("judge", "all"):
        run_judgments(base, frozen, args.lane)


if __name__ == "__main__":
    main()
