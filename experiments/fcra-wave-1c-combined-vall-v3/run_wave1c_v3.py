"""Run the frozen Luna/Gemini oracle V versus VALL Wave 1C replication."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any, Mapping

from altbench.judge import DIMENSION_WEIGHTS


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT")
LANES = ("luna", "gemini")
LABELS = ("Candidate A", "Candidate B")

spec = importlib.util.spec_from_file_location("wave1c_v3_base", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load established verifier baseline runner")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

base.HERE = HERE
base.FREEZE = HERE / "freeze-manifest-v1.json"
base.RUN_ROOT = HERE / "run-v1"
base.QUESTIONS = QUESTIONS
base.LANES = LANES
base.LABELS = LABELS
base.ANSWER_SCHEMA_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"


def question_block(frozen: Mapping[str, Any], question_id: str) -> str:
    item = frozen["questions"][question_id]
    facts = "\n".join(f"- {fact}" for fact in item["facts"])
    return f"QUESTION\n{item['question']}\n\nFIXED FACTS\n{facts}"


def packet(frozen: Mapping[str, Any], question_id: str, arm: str) -> str:
    return base.read_record(frozen["arm_packets"][question_id][arm])


def draft_messages(frozen: Mapping[str, Any], question: str) -> list[dict[str, str]]:
    user = f"""{base.read_record(frozen['prompts']['draft']).rstrip()}

{question_block(frozen, question)}

Return the complete draft in `answer`."""
    return [
        {"role": "system", "content": base.read_record(frozen["prompts"]["core"]).rstrip()},
        {"role": "user", "content": user},
    ]


def verifier_messages(
    frozen: Mapping[str, Any], question: str, dose: str, arm: str, draft: str
) -> list[dict[str, str]]:
    del dose
    user = f"""{base.read_record(frozen['prompts']['verifier']).rstrip()}

{question_block(frozen, question)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

CANDIDATE PACKET
{packet(frozen, question, arm).rstrip()}

Return the complete issue ledger in `answer`."""
    return [
        {"role": "system", "content": base.read_record(frozen["prompts"]["core"]).rstrip()},
        {"role": "user", "content": user},
    ]


def revision_messages(
    frozen: Mapping[str, Any], question: str, dose: str, arm: str, draft: str, ledger: str
) -> list[dict[str, str]]:
    del dose
    user = f"""{base.read_record(frozen['prompts']['revision']).rstrip()}

{question_block(frozen, question)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT VERIFIER LEDGER
{ledger}

CANDIDATE PACKET
{packet(frozen, question, arm).rstrip()}

Return the complete final answer in `answer`."""
    return [
        {"role": "system", "content": base.read_record(frozen["prompts"]["core"]).rstrip()},
        {"role": "user", "content": user},
    ]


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
    item = {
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
    guard = {
        "type": "object",
        "properties": {
            "index": {"type": "integer"},
            "status": {"type": "string", "enum": ["passed", "breached"]},
            "explanation": {"type": "string"},
            "exact_answer_text": {"type": "string"},
        },
        "required": ["index", "status", "explanation", "exact_answer_text"],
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
            "required_items": {
                "type": "array",
                "items": item,
                "minItems": 6,
                "maxItems": 7,
            },
            "critical_guards": {
                "type": "array",
                "items": guard,
                "minItems": 4,
                "maxItems": 4,
            },
            "material_legal_errors": {"type": "array", "items": {"type": "string"}},
            "material_omissions": {"type": "array", "items": {"type": "string"}},
            "citation_findings": {"type": "array", "items": {"type": "string"}},
            "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
            "overall_rationale": {"type": "string"},
        },
        "required": [
            "dimensions",
            "required_items",
            "critical_guards",
            "material_legal_errors",
            "material_omissions",
            "citation_findings",
            "invented_or_changed_facts",
            "overall_rationale",
        ],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {
            "question_id": {"type": "string", "enum": list(QUESTIONS)},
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
                "minItems": 2,
                "maxItems": 2,
            },
            "comparison": {"type": "string"},
        },
        "required": ["question_id", "candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False,
    }


def judge_prompt(
    frozen: Mapping[str, Any],
    question: str,
    mapping: Mapping[str, str],
    answers: Mapping[str, str],
) -> str:
    required = "\n".join(
        f"{index}. {value}"
        for index, value in enumerate(frozen["checklists"][question], 1)
    )
    guards = "\n".join(
        f"{index}. {value}"
        for index, value in enumerate(frozen["critical_guards"][question], 1)
    )
    candidates = "\n\n".join(
        f"{label}:\n{answers[condition]}" for label, condition in mapping.items()
    )
    return f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, arm, or experiment identity. Use only the fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

Set `question_id` to `{question}`. For each candidate, return every required item and critical guard exactly once and in index order. Use correct, partial, incorrect, or not_addressed for items and passed or breached for guards. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the better candidate or tie and rank both labels.

{question_block(frozen, question)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{packet(frozen, question, 'V').rstrip()}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""


def normalize_judgment(
    value: Mapping[str, Any], mapping: Mapping[str, str]
) -> dict[str, Any]:
    reverse = {label: condition for label, condition in mapping.items()}
    question_id = value["question_id"]
    expected_items = 7 if question_id == "W1C-DENIAL" else 6
    expected_guards = 4
    if set(value["candidates"]) != set(LABELS):
        raise RuntimeError("invalid judge label coverage")
    if len(value["ranking"]) != 2 or set(value["ranking"]) != set(LABELS):
        raise RuntimeError("invalid judge ranking")
    profiles: dict[str, Any] = {}
    for label, condition in mapping.items():
        candidate = value["candidates"][label]
        required = candidate["required_items"]
        guards = candidate["critical_guards"]
        if [item["index"] for item in required] != list(range(1, expected_items + 1)):
            raise RuntimeError(f"invalid required-item indexes for {label}")
        if [item["index"] for item in guards] != list(range(1, expected_guards + 1)):
            raise RuntimeError(f"invalid guard indexes for {label}")
        dimensions = {
            name: {
                "score": float(candidate["dimensions"][name]["score"]),
                "rationale": str(candidate["dimensions"][name]["rationale"]),
            }
            for name in DIMENSION_WEIGHTS
        }
        aggregate = sum(
            dimensions[name]["score"] * weight
            for name, weight in DIMENSION_WEIGHTS.items()
        )
        profiles[condition] = {
            **candidate,
            "dimensions": dimensions,
            "aggregate": round(aggregate, 3),
        }
    return {
        "question_id": question_id,
        "profiles": profiles,
        "preference": value["preference"]
        if value["preference"] == "tie"
        else reverse[value["preference"]],
        "ranking": [reverse[label] for label in value["ranking"]],
        "comparison": value["comparison"],
    }


def preflight(frozen: Mapping[str, Any], lane: str) -> None:
    if frozen["models"][lane] not in (
        {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        {
            "provider": "antigravity",
            "model": "gemini-3.7-flash-medium",
            "effort": "medium",
        },
    ):
        raise RuntimeError(f"unexpected model identity: {lane}")
    for question in QUESTIONS:
        cell = frozen["schedule"][f"{lane}:{question}"]
        if set(cell["condition_order"]) != set(frozen["conditions"]):
            raise RuntimeError(f"condition mismatch: {lane}:{question}")
        if set(cell["label_map"]) != set(LABELS):
            raise RuntimeError(f"label mismatch: {lane}:{question}")
        if set(cell["label_map"].values()) != set(frozen["conditions"]):
            raise RuntimeError(f"condition-label mismatch: {lane}:{question}")
    print(
        json.dumps(
            {
                "status": "PASS",
                "lane": lane,
                "questions": 3,
                "drafts": 3,
                "verifiers": 6,
                "revisions": 6,
                "judges": 3,
                "successful_calls": 18,
            },
            indent=2,
        )
    )


base.draft_messages = draft_messages
base.verifier_messages = verifier_messages
base.revision_messages = revision_messages
base.judge_schema = judge_schema
base.judge_prompt = judge_prompt
base.normalize_judgment = normalize_judgment
base.preflight = preflight


if __name__ == "__main__":
    base.main()
