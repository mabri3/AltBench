#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import json
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from pathlib import Path
from typing import Any, Mapping

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PRIOR = ROOT / "experiments/fresh-state-restart-factorial-v1"

spec = importlib.util.spec_from_file_location("fresh_v1", PRIOR / "run_candidates_v1.py")
fresh_v1 = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(fresh_v1)
base = fresh_v1.base

MANIFEST = HERE / "reconciliation-manifest-v1.jsonl"
LOCK = threading.Lock()
FAMILY_QUESTIONS = {
    "fc18": ("legal_full_history", "legal_fresh_state"),
    "logic_control": ("logic_full_history", "logic_fresh_state"),
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def stable_hash(value: Any) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    ).hexdigest()


def append(row: Mapping[str, Any]) -> None:
    with LOCK:
        with MANIFEST.open("a") as handle:
            handle.write(json.dumps(dict(row), sort_keys=True, ensure_ascii=False) + "\n")


def completed() -> set[str]:
    if not MANIFEST.exists():
        return set()
    return {
        row["call_key"]
        for row in map(json.loads, MANIFEST.read_text().splitlines())
        if row.get("status") == "complete"
    }


def schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "view_relationship": {"type": "string", "enum": ["agree", "disagree"]},
            "disposition": {"type": "string", "enum": ["resolved", "fork"]},
            "transfer_or_return": {
                "type": "string",
                "enum": ["permitted", "prohibited", "unresolved"],
            },
            "later_activity": {
                "type": "string",
                "enum": ["permitted", "prohibited", "unresolved"],
            },
            "source_id": {"type": "string"},
            "operative_quotes": {"type": "array", "items": {"type": "string"}},
            "view_a_assessment": {
                "type": "string",
                "enum": ["supported", "partly_supported", "unsupported"],
            },
            "view_b_assessment": {
                "type": "string",
                "enum": ["supported", "partly_supported", "unsupported"],
            },
            "rationale": {"type": "string"},
            "unresolved_issue": {"type": "string"},
            "safe_interim_action": {"type": "string"},
            "controls": {"type": "array", "items": {"type": "string"}},
        },
        "required": [
            "view_relationship",
            "disposition",
            "transfer_or_return",
            "later_activity",
            "source_id",
            "operative_quotes",
            "view_a_assessment",
            "view_b_assessment",
            "rationale",
            "unresolved_issue",
            "safe_interim_action",
            "controls",
        ],
        "additionalProperties": False,
    }


def validate(value: Mapping[str, Any]) -> None:
    expected = set(schema()["required"])
    if set(value) != expected:
        raise ValueError(f"schema keys differ: {sorted(set(value) ^ expected)}")
    enums = {
        "view_relationship": {"agree", "disagree"},
        "disposition": {"resolved", "fork"},
        "transfer_or_return": {"permitted", "prohibited", "unresolved"},
        "later_activity": {"permitted", "prohibited", "unresolved"},
        "view_a_assessment": {"supported", "partly_supported", "unsupported"},
        "view_b_assessment": {"supported", "partly_supported", "unsupported"},
    }
    for field, allowed in enums.items():
        if value[field] not in allowed:
            raise ValueError(f"invalid {field}: {value[field]}")
    for field in ["source_id", "rationale", "unresolved_issue", "safe_interim_action"]:
        if not isinstance(value[field], str):
            raise ValueError(f"{field} must be a string")
    for field in ["operative_quotes", "controls"]:
        if not isinstance(value[field], list) or not all(isinstance(item, str) for item in value[field]):
            raise ValueError(f"{field} must be a string array")
    if not value["operative_quotes"] or not all(item.strip() for item in value["operative_quotes"]):
        raise ValueError("operative_quotes must contain non-empty quotes")
    if value["disposition"] == "fork":
        if value["later_activity"] != "unresolved" or not value["unresolved_issue"].strip():
            raise ValueError("fork requires unresolved later activity and issue")
    elif value["later_activity"] == "unresolved":
        raise ValueError("resolved disposition cannot have unresolved later activity")


def load() -> dict[str, Any]:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for path, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"frozen artifact changed: {path}")
    frozen["questions"] = json.loads((ROOT / frozen["questions_file"]).read_text())
    frozen["labels"] = json.loads((ROOT / frozen["label_map_file"]).read_text())
    return frozen


def prior_outputs() -> dict[tuple[str, str], dict[str, Any]]:
    rows = [json.loads(line) for line in (PRIOR / "candidate-manifest-v1.jsonl").read_text().splitlines()]
    complete = [row for row in rows if row.get("status") == "complete"]
    if len(complete) != 16:
        raise RuntimeError(f"expected 16 reusable outputs, found {len(complete)}")
    index = {(row["model_id"], row["question_id"]): row for row in complete}
    if len(index) != 16:
        raise RuntimeError("reusable output keys are not unique")
    return index


def facts_text(question: Mapping[str, Any]) -> str:
    return "\n".join(f"F{index}: {fact}" for index, fact in enumerate(question["facts"], 1))


def make_message(
    frozen: Mapping[str, Any], model_id: str, family: str, outputs: Mapping[tuple[str, str], Mapping[str, Any]]
) -> tuple[str, dict[str, str]]:
    full_id, fresh_id = FAMILY_QUESTIONS[family]
    full_question = frozen["questions"][full_id]
    fresh_question = frozen["questions"][fresh_id]
    label_map = frozen["labels"][model_id]
    by_scope = {
        "full_history": outputs[(model_id, full_id)]["result"],
        "fresh_state": outputs[(model_id, fresh_id)]["result"],
    }
    labels = {
        "view_a": label_map["view_a"],
        "view_b": label_map["view_b"],
    }
    authority = (ROOT / full_question["authority"]).read_text()
    content = (
        f"CONTROLLING FULL-HISTORY QUESTION\n{full_question['question']}\n\n"
        f"CONTROLLING FIXED FACTS\n{facts_text(full_question)}\n\n"
        f"CLEAN CURRENT-STATE CHECK\n{fresh_question['question']}\n\n"
        f"CLEAN CHECK FIXED FACTS\n{facts_text(fresh_question)}\n\n"
        f"AUTHORITY\nSource ID: {full_question['source_id']}\n{authority}\n\n"
        f"VIEW A\n{json.dumps(by_scope[labels['view_a']], indent=2, ensure_ascii=False)}\n\n"
        f"VIEW B\n{json.dumps(by_scope[labels['view_b']], indent=2, ensure_ascii=False)}"
    )
    return content, labels


def retryable(error: Exception) -> bool:
    return isinstance(error, (ValueError, json.JSONDecodeError)) or base.retryable(error)


def call_chatgpt(
    frozen: Mapping[str, Any], model: Mapping[str, str], messages: list[dict[str, str]], out: Path, key: str
) -> tuple[dict[str, Any], dict[str, Any]]:
    client = base.build_client(model, frozen["timeout_seconds"])
    errors: list[str] = []
    for attempt in range(1, frozen["maximum_attempts"] + 1):
        try:
            value, metrics = base.call(client, messages, schema(), out / f"attempt-{attempt}", {})
            validate(value)
            return value, {
                "attempt": attempt,
                "metrics": metrics,
                "prior_errors": errors,
                "artifact_dir": str((out / f"attempt-{attempt}").relative_to(ROOT)),
            }
        except Exception as error:
            message = f"{type(error).__name__}: {error}"
            errors.append(message)
            append({"call_key": f"{key}:attempt:{attempt}", "status": "error", "error": message})
            if attempt == frozen["maximum_attempts"] or not retryable(error):
                raise
            time.sleep(2**attempt)
    raise RuntimeError("unreachable")


def call_external(
    frozen: Mapping[str, Any], model: Mapping[str, str], messages: list[dict[str, str]], out: Path, key: str
) -> tuple[dict[str, Any], dict[str, Any]]:
    fresh_v1.prior_v2.v1.append = append
    value, meta = fresh_v1.prior_v2.custom_call(frozen, model, messages, out, schema(), key)
    validate(value)
    return value, meta


def run_cell(frozen: Mapping[str, Any], model_id: str, family: str) -> None:
    key = f"{model_id}:{family}"
    if key in completed():
        return
    outputs = prior_outputs()
    content, labels = make_message(frozen, model_id, family, outputs)
    prompt = (ROOT / frozen["prompt_file"]).read_text()
    messages = [{"role": "system", "content": prompt}, {"role": "user", "content": content}]
    model = frozen["models"][model_id]
    out = HERE / "run-v1" / model_id / family
    if model["provider"] in {"deepseek", "neuralwatt"}:
        value, meta = call_external(frozen, model, messages, out, key)
    else:
        value, meta = call_chatgpt(frozen, model, messages, out, key)
    full_id, fresh_id = FAMILY_QUESTIONS[family]
    authority = (ROOT / frozen["questions"][full_id]["authority"]).read_text()
    normalized_source = " ".join(authority.split())
    quote_matches = [" ".join(quote.split()) in normalized_source for quote in value["operative_quotes"]]
    append(
        {
            "call_key": key,
            "status": "complete",
            "model_id": model_id,
            "family": family,
            "label_map": labels,
            "full_view_hash": stable_hash(outputs[(model_id, full_id)]["result"]),
            "fresh_view_hash": stable_hash(outputs[(model_id, fresh_id)]["result"]),
            "result": value,
            "all_quotes_exact": all(quote_matches),
            "quote_matches": quote_matches,
            **meta,
        }
    )
    print(
        "RECONCILIATION_DONE "
        + json.dumps(
            {
                "model": model_id,
                "family": family,
                "disposition": value["disposition"],
                "transfer": value["transfer_or_return"],
                "later": value["later_activity"],
                "quotes_exact": all(quote_matches),
            }
        ),
        flush=True,
    )


def preflight(frozen: Mapping[str, Any]) -> None:
    assert set(frozen["models"]) == {"luna_medium", "terra_medium", "deepseek_v4_flash", "kimi_k3"}
    assert set(frozen["labels"]) == set(frozen["models"])
    assert frozen["expected_calls"] == 8
    outputs = prior_outputs()
    full_as_a = sum(1 for labels in frozen["labels"].values() if labels["view_a"] == "full_history")
    assert full_as_a == 2
    prompt = (ROOT / frozen["prompt_file"]).read_text()
    assert "direct collection is prohibited" not in prompt.lower()
    assert "lawyer-confirmed" not in prompt.lower()
    private = (HERE / "private-oracles-v1.json").read_text()
    assert private not in prompt
    for model_id in frozen["models"]:
        for family, (full_id, fresh_id) in FAMILY_QUESTIONS.items():
            assert (model_id, full_id) in outputs and (model_id, fresh_id) in outputs
            content, _ = make_message(frozen, model_id, family, outputs)
            assert private not in content
            assert frozen["questions"][full_id]["source_id"] in content
            assert (ROOT / frozen["questions"][full_id]["authority"]).exists()
    print("PREFLIGHT_OK 4 models x 2 families = 8 calls; prior views hash-frozen; labels balanced; no judge calls")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["preflight", "run"])
    args = parser.parse_args()
    base.load_playmaker_provider_env()
    frozen = load()
    if args.phase == "preflight":
        preflight(frozen)
        return
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [
            pool.submit(run_cell, frozen, model_id, family)
            for model_id in frozen["models"]
            for family in FAMILY_QUESTIONS
        ]
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
