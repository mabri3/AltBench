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
PRIOR = ROOT / "experiments/cross-model-claim-adjudication-v1"

spec = importlib.util.spec_from_file_location("prior_v2", PRIOR / "run_adjudicators_v2.py")
prior_v2 = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(prior_v2)
base = prior_v2.v1.prior.old.prior.prior

MANIFEST = HERE / "candidate-manifest-v1.jsonl"
LOCK = threading.Lock()


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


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


def load() -> dict[str, Any]:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for path, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"frozen artifact changed: {path}")
    frozen["questions"] = json.loads((ROOT / frozen["questions_file"]["path"]).read_text())
    return frozen


def schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "transfer_or_return": {
                "type": "string",
                "enum": ["permitted", "prohibited", "not_asked", "unresolved"],
            },
            "later_activity": {
                "type": "string",
                "enum": ["permitted", "prohibited", "unresolved"],
            },
            "later_activity_name": {"type": "string"},
            "source_id": {"type": "string"},
            "exact_quote": {"type": "string"},
            "rationale": {"type": "string"},
            "controls": {"type": "array", "items": {"type": "string"}},
        },
        "required": [
            "transfer_or_return",
            "later_activity",
            "later_activity_name",
            "source_id",
            "exact_quote",
            "rationale",
            "controls",
        ],
        "additionalProperties": False,
    }


def question_message(question: Mapping[str, Any], authority: str) -> str:
    facts = "\n".join(f"F{index}: {fact}" for index, fact in enumerate(question["facts"], 1))
    return (
        f"QUESTION\n{question['question']}\n\n"
        f"FIXED FACTS\n{facts}\n\n"
        f"AUTHORITY\nSource ID: {question['source_id']}\n{authority}"
    )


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
    prior_v2.v1.append = append
    return prior_v2.custom_call(frozen, model, messages, out, schema(), key)


def run_cell(frozen: Mapping[str, Any], model_id: str, question_id: str) -> None:
    key = f"{model_id}:{question_id}"
    if key in completed():
        return
    question = frozen["questions"][question_id]
    authority_path = ROOT / question["authority"]
    authority = authority_path.read_text()
    prompt = (ROOT / frozen["prompt"]["path"]).read_text()
    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": question_message(question, authority)},
    ]
    model = frozen["models"][model_id]
    out = HERE / "run-v1" / model_id / question_id
    if model["provider"] in {"deepseek", "neuralwatt"}:
        value, meta = call_external(frozen, model, messages, out, key)
    else:
        value, meta = call_chatgpt(frozen, model, messages, out, key)
    raw_source = " ".join(authority.split())
    evidence_valid = (
        value["source_id"] == question["source_id"]
        and bool(value["exact_quote"].strip())
        and " ".join(value["exact_quote"].split()) in raw_source
    )
    append(
        {
            "call_key": key,
            "status": "complete",
            "model_id": model_id,
            "question_id": question_id,
            "family": question["family"],
            "context": question["context"],
            "result": value,
            "evidence_valid": evidence_valid,
            **meta,
        }
    )
    print(
        "CANDIDATE_DONE "
        + json.dumps(
            {
                "model": model_id,
                "question": question_id,
                "transfer": value["transfer_or_return"],
                "later": value["later_activity"],
                "evidence_valid": evidence_valid,
            }
        ),
        flush=True,
    )


def preflight(frozen: Mapping[str, Any]) -> None:
    questions = frozen["questions"]
    assert set(questions) == {
        "legal_full_history",
        "legal_fresh_state",
        "logic_full_history",
        "logic_fresh_state",
    }
    assert len(frozen["models"]) == 4
    assert frozen["expected_calls"] == 16
    private_text = (HERE / "private-oracles-v1.json").read_text()
    prompt_text = (ROOT / frozen["prompt"]["path"]).read_text()
    assert "FC18-N2-04" not in prompt_text
    assert "direct collection is prohibited" not in prompt_text.lower()
    assert private_text not in prompt_text
    for question in questions.values():
        assert (ROOT / question["authority"]).exists()
        assert question["source_id"] in {"fc18-official-authority", "logic-control-policy"}
    print("PREFLIGHT_OK 4 questions x 4 models = 16 calls; 2x2 context/control factorial; no judge calls")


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
            pool.submit(run_cell, frozen, model_id, question_id)
            for model_id in frozen["models"]
            for question_id in frozen["questions"]
        ]
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
