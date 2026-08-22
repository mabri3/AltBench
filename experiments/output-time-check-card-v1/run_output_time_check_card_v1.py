"""Run the frozen shared-control output-time check-card probe."""

from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import subprocess
import time
from collections.abc import Mapping
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/oracle-direct-audit-aids-v1"
FREEZE = HERE / "freeze-manifest-v1.json"
RUN_ROOT = HERE / "run-v1"
PREFIX = "output-time-check-card-v1"
LANES = ("luna", "gemini", "deepseek")
QUESTIONS = ("H1", "H2", "H3", "H4", "H5")
LABELS = ("Candidate A", "Candidate B")


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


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
                row = json.loads(line)
                result[row["cell_key"]] = row
    return result


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen.get("version") != PREFIX:
        raise RuntimeError("Wrong frozen experiment")
    for relative, expected in frozen["artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"Frozen artifact changed: {relative}")
    return frozen


def control_text(frozen: Mapping[str, Any], lane: str, question: str, condition: str) -> str:
    record = frozen["controls"][f"{lane}:{question}"][condition]
    path = ROOT / record["path"]
    value = path.read_text(encoding="utf-8")
    if sha256_text(value) != record["sha256"]:
        raise RuntimeError(f"Control changed: {lane}:{question}:{condition}")
    return value


def candidate_manifest(lane: str) -> Path:
    return HERE / f"candidate-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return HERE / f"judge-manifest-{lane}-v1.jsonl"


def candidate_output(row: Mapping[str, Any]) -> str:
    if row.get("status") != "answered":
        raise RuntimeError(f"Treatment unavailable: {row.get('cell_key')}")
    path = ROOT / row["artifact_dir"] / "answer.md"
    value = path.read_text(encoding="utf-8")
    if sha256_text(value) != row["answer_sha256"]:
        raise RuntimeError(f"Treatment changed: {row.get('cell_key')}")
    return value


def treatment_messages(direct, old: Mapping[str, Any], question: str, draft: str) -> list[dict[str, str]]:
    messages = copy.deepcopy(direct.audit_messages(old, question, "S0", draft))
    card = (HERE / "check-card-v1.md").read_text(encoding="utf-8").rstrip("\n")
    messages[-1]["content"] += f"\n\nSILENT OUTPUT-TIME CHECK\n{card}"
    return messages


def run_candidates(direct, frozen: Mapping[str, Any], lane: str) -> None:
    old = json.loads((PRIOR / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    call_frozen = copy.deepcopy(old)
    call_frozen["packets"]["K"] = []
    call_frozen["connection_retry_limit"] = frozen["connection_retry_limit"]
    direct.RUN_ROOT = RUN_ROOT
    manifest = candidate_manifest(lane)
    prior = state(manifest)
    schema = json.loads((ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json").read_text(encoding="utf-8"))
    model = direct.build_model_client(direct.ModelChoice(**frozen["models"][lane]))
    for question in QUESTIONS:
        draft = control_text(frozen, lane, question, "D0")
        key = f"{PREFIX}:{lane}:{question}:K"
        direct.call_candidate(
            model,
            schema,
            manifest,
            prior,
            key,
            lane,
            question,
            "K",
            treatment_messages(direct, old, question, draft),
            call_frozen,
            sha256_text(draft),
        )


def judge_schema(check_count: int) -> dict[str, Any]:
    score = {
        "type": "object",
        "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}},
        "required": ["score", "rationale"],
        "additionalProperties": False,
    }
    issue = {
        "type": "object",
        "properties": {
            "index": {"type": "integer"},
            "status": {"type": "string", "enum": ["correct", "incorrect", "missing", "not_applicable"]},
            "explanation": {"type": "string"},
        },
        "required": ["index", "status", "explanation"],
        "additionalProperties": False,
    }
    profile = {
        "type": "object",
        "properties": {
            "dimensions": {
                "type": "object",
                "properties": {name: score for name in ("legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")},
                "required": ["legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality"],
                "additionalProperties": False,
            },
            "required_issues": {"type": "array", "items": issue, "minItems": check_count, "maxItems": check_count},
            "material_findings": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["dimensions", "required_issues", "material_findings"],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {
            "candidates": {"type": "object", "properties": {label: profile for label in LABELS}, "required": list(LABELS), "additionalProperties": False},
            "preference": {"type": "string", "enum": [*LABELS, "tie"]},
            "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": 2, "maxItems": 2},
            "comparison": {"type": "string"},
        },
        "required": ["candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False,
    }


def judge_prompt(direct, base, frozen: Mapping[str, Any], question: str, mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    weights = direct.DIMENSION_WEIGHTS
    checks = "\n".join(f"{index}. {item}" for index, item in enumerate(frozen["checklists"][question], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[arm]}" for label, arm in mapping.items())
    authority = "\n\n".join(f"Source: {Path(item['path']).name}\n{(ROOT / item['path']).read_text(encoding='utf-8')}" for item in frozen["oracle"])
    rules = (ROOT / "experiments/reg-b-casebook/matched-rule-summary-v2.md").read_text(encoding="utf-8")
    return f"""You are an isolated legal-work judge. Score each candidate independently before comparing them. Do not infer model, treatment, provider, or experiment identity. Judge only the visible work and the supplied-authority boundary.

Weights: legal accuracy {weights['legal_accuracy']:.0%}; material issue coverage {weights['material_issue_coverage']:.0%}; practical usefulness and actionability {weights['practical_usefulness_actionability']:.0%}; source support and traceability {weights['source_support_traceability']:.0%}; communication quality {weights['communication_quality']:.0%}. Give each dimension a 0-100 score and concise rationale.

For every required issue, return exactly one indexed status in order: correct, incorrect, missing, or not_applicable. After both independent scores are complete, select the better answer or tie and rank the two neutral labels from best to worst. The two ranking labels must be unique.

MATTER
{frozen['questions'][question]}

SUPPLIED OFFICIAL AUTHORITY
{authority}

MATCHED RULE SUMMARY FOR EVALUATION
{rules}

REQUIRED ISSUE CHECKS
{checks}

CANDIDATES
{candidates}
"""


def normalize(direct, value: Mapping[str, Any], mapping: Mapping[str, str]) -> dict[str, Any]:
    if set(value["ranking"]) != set(LABELS):
        raise RuntimeError("Judge ranking does not contain two unique labels")
    profiles = {}
    for label, arm in mapping.items():
        item = value["candidates"][label]
        issues = item["required_issues"]
        if [entry["index"] for entry in issues] != list(range(1, len(issues) + 1)):
            raise RuntimeError(f"Invalid issue indexes for {label}")
        dimensions = {name: {"score": float(item["dimensions"][name]["score"]), "rationale": str(item["dimensions"][name]["rationale"])} for name in direct.DIMENSION_WEIGHTS}
        profiles[arm] = {
            "dimensions": dimensions,
            "aggregate": round(sum(dimensions[name]["score"] * weight for name, weight in direct.DIMENSION_WEIGHTS.items()), 3),
            "required_issues": issues,
            "material_findings": item["material_findings"],
        }
    reverse = {label: arm for label, arm in mapping.items()}
    return {
        "profiles": profiles,
        "preference": "tie" if value["preference"] == "tie" else reverse[value["preference"]],
        "ranking": [reverse[label] for label in value["ranking"]],
        "comparison": value["comparison"],
    }


def run_judgments(direct, base, frozen: Mapping[str, Any], lane: str) -> None:
    manifest = judge_manifest(lane)
    existing = state(manifest)
    candidates = state(candidate_manifest(lane))
    for question in QUESTIONS:
        key = f"{PREFIX}:{lane}:{question}:judge"
        if existing.get(key, {}).get("status") == "complete":
            print(f"SKIP {key}", flush=True)
            continue
        treatment = candidate_output(candidates[f"{PREFIX}:{lane}:{question}:K"])
        answers = {"S0": control_text(frozen, lane, question, "S0"), "K": treatment}
        mapping = frozen["schedule"][f"{lane}:{question}"]["label_map"]
        artifact_dir = RUN_ROOT / lane / question / "judge"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        prompt = judge_prompt(direct, base, frozen, question, mapping, answers)
        schema = judge_schema(len(frozen["checklists"][question]))
        input_path = artifact_dir / "review-input.txt"
        schema_path = artifact_dir / "review-schema.json"
        output_path = artifact_dir / "review-output.json"
        input_path.write_text(prompt, encoding="utf-8")
        schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        started = {
            "cell_key": key,
            "status": "started",
            "lane": lane,
            "question": question,
            "mapping": mapping,
            "answer_sha256": {arm: sha256_text(answer) for arm, answer in answers.items()},
            "prompt_sha256": sha256_text(prompt),
        }
        append(manifest, started)
        began = time.monotonic()
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--sandbox", "read-only", "--output-schema", str(schema_path), "--output-last-message", str(output_path), "-"]
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True)
        (artifact_dir / "review-stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact_dir / "review-stderr.txt").write_text(completed.stderr, encoding="utf-8")
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            result = normalize(direct, json.loads(output_path.read_text(encoding="utf-8")), mapping)
            record = {**started, "status": "complete", **result, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        append(manifest, record)
        existing[key] = record
        print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)


def preflight(frozen: Mapping[str, Any], lane: str) -> None:
    if frozen["expected_calls"] != {"check_card_candidates": 15, "sol_judgments": 15, "total": 30, "opus": 0}:
        raise RuntimeError("Expected-call boundary changed")
    for question in QUESTIONS:
        mapping = frozen["schedule"][f"{lane}:{question}"]["label_map"]
        if set(mapping) != set(LABELS) or set(mapping.values()) != {"S0", "K"}:
            raise RuntimeError(f"Invalid label map: {lane}:{question}")
        control_text(frozen, lane, question, "D0")
        control_text(frozen, lane, question, "S0")
    print(json.dumps({"status": "PASS", "lane": lane, "new_candidates": 5, "judgments": 5, "total_all_lanes": 30}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all"), default="all")
    args = parser.parse_args()
    direct = load_module(PRIOR / "run_oracle_direct_audit_aids_v1.py", "check_card_direct_runner")
    base = direct.load_base()
    direct.load_playmaker_provider_env()
    frozen = load_frozen()
    if args.phase == "check":
        preflight(frozen, args.lane)
    if args.phase in ("candidates", "all"):
        run_candidates(direct, frozen, args.lane)
    if args.phase in ("judge", "all"):
        run_judgments(direct, base, frozen, args.lane)


if __name__ == "__main__":
    main()
