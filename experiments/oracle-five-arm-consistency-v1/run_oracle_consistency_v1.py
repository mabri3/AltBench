"""Run frozen drafts, five oracle verifier arms, revisions, and primary judging."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any, Mapping

from altbench.judge import DIMENSION_WEIGHTS


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = REPO / "experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py"
QUESTIONS = tuple(f"RB-{number:02d}" for number in range(6, 11))
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDE")

spec = importlib.util.spec_from_file_location("answerable_now_runner_base", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load prior frozen runner")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

base.HERE = HERE
base.FREEZE = HERE / "freeze-manifest-v1.json"
base.RUN_ROOT = HERE / "run-v1"
base.QUESTIONS = QUESTIONS
base.LABELS = LABELS


def judge_schema() -> dict[str, Any]:
    score = {
        "type": "object",
        "properties": {
            "score": {"type": "number", "minimum": 0, "maximum": 100},
            "rationale": {"type": "string"},
        },
        "required": ["score", "rationale"],
        "additionalProperties": False,
    }
    issue = {
        "type": "object",
        "properties": {
            "index": {"type": "integer"},
            "status": {
                "type": "string",
                "enum": ["correct", "partial", "incorrect", "not_addressed"],
            },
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
                "properties": {name: score for name in DIMENSION_WEIGHTS},
                "required": list(DIMENSION_WEIGHTS),
                "additionalProperties": False,
            },
            "required_issues": {
                "type": "array",
                "items": issue,
                "minItems": 8,
                "maxItems": 8,
            },
            "material_findings": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["dimensions", "required_issues", "material_findings"],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {
            "candidates": {
                "type": "object",
                "properties": {label: profile for label in LABELS},
                "required": list(LABELS),
                "additionalProperties": False,
            },
            "preference": {"type": "string", "enum": [*LABELS, "tie"]},
            "ranking": {
                "type": "array",
                "items": {"type": "string", "enum": list(LABELS)},
                "minItems": 5,
                "maxItems": 5,
            },
            "comparison": {"type": "string"},
        },
        "required": ["candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False,
    }


def judge_prompt(
    frozen: Mapping[str, Any],
    question: str,
    mapping: Mapping[str, str],
    answers: Mapping[str, str],
) -> str:
    checks = "\n".join(
        f"{index}. {item}" for index, item in enumerate(frozen["checklists"][question], 1)
    )
    candidates = "\n\n".join(
        f"{label}:\n{answers[condition]}" for label, condition in mapping.items()
    )
    return f"""You are an isolated legal-work judge. Score each candidate independently before ranking or comparing them. Do not infer model, teaching aid, provider, or experiment identity. Judge only visible work against the exact supplied current authority and fixed facts. Do not apply law outside this checklist-only universe.

The supplied current § 1002.6(a) text controls. Do not import an older effects-test rule. Distinguish legal duties from prudent product controls.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length by itself.

For each required item, return exactly one indexed status in order: correct, partial, incorrect, or not_addressed. Mark partial only when the material proposition is present but incomplete. After all independent scores are complete, select the best answer or tie and rank all five labels from best to worst.

MATTER
{frozen['questions'][question]}

EXACT CURRENT OFFICIAL AUTHORITY FOR THIS QUESTION
{base.render_sources(base.authority(frozen, question, 'oracle'))}

PRIVATE REQUIRED ITEMS
{checks}

CANDIDATES
{candidates}
"""


def normalize_judgment(
    value: Mapping[str, Any], mapping: Mapping[str, str]
) -> dict[str, Any]:
    reverse = {label: condition for label, condition in mapping.items()}
    if set(value["candidates"]) != set(LABELS) or len(set(value["ranking"])) != 5:
        raise RuntimeError("invalid judge label coverage")
    profiles: dict[str, Any] = {}
    for label, condition in mapping.items():
        item = value["candidates"][label]
        issues = item["required_issues"]
        if [entry["index"] for entry in issues] != list(range(1, 9)):
            raise RuntimeError(f"invalid issue indexes for {label}")
        dimensions = {
            name: {
                "score": float(item["dimensions"][name]["score"]),
                "rationale": str(item["dimensions"][name]["rationale"]),
            }
            for name in DIMENSION_WEIGHTS
        }
        aggregate = sum(
            dimensions[name]["score"] * weight
            for name, weight in DIMENSION_WEIGHTS.items()
        )
        profiles[condition] = {
            "dimensions": dimensions,
            "aggregate": round(aggregate, 3),
            "required_issues": issues,
            "material_findings": item["material_findings"],
        }
    return {
        "profiles": profiles,
        "preference": value["preference"]
        if value["preference"] == "tie"
        else reverse[value["preference"]],
        "ranking": [reverse[label] for label in value["ranking"]],
        "comparison": value["comparison"],
    }


def preflight(frozen: Mapping[str, Any], lane: str) -> None:
    for question in QUESTIONS:
        cell = f"{lane}:{question}"
        schedule = frozen["schedule"][cell]
        if set(schedule["condition_order"]) != set(frozen["conditions"]):
            raise RuntimeError(f"condition mismatch: {cell}")
        if set(schedule["label_map"]) != set(LABELS):
            raise RuntimeError(f"label mismatch: {cell}")
        if set(schedule["label_map"].values()) != set(frozen["conditions"]):
            raise RuntimeError(f"condition-label mismatch: {cell}")
    print(
        {
            "status": "PASS",
            "lane": lane,
            "questions": 5,
            "drafts": 5,
            "verifiers": 25,
            "revisions": 25,
            "judges": 5,
        }
    )


base.judge_schema = judge_schema
base.judge_prompt = judge_prompt
base.normalize_judgment = normalize_judgment
base.preflight = preflight


if __name__ == "__main__":
    base.main()
