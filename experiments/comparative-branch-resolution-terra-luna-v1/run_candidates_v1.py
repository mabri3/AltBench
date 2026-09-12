#!/usr/bin/env python3
from __future__ import annotations

import argparse
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor, as_completed
import importlib.util
import json
from hashlib import sha256
from pathlib import Path
import threading
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/iterative-jit-full-loop-model-effort-v1"
spec = importlib.util.spec_from_file_location("prior_runner", PRIOR / "run_candidates_v1.py")
prior = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(prior)

FREEZE = HERE / "freeze-manifest-v1.json"
MANIFEST = HERE / "candidate-manifest-v1.jsonl"
LOCK = threading.Lock()


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def read(record: Mapping[str, str]) -> str:
    path = ROOT / record["path"]
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"frozen artifact changed: {path}")
    return path.read_text()


def load() -> dict[str, Any]:
    freeze = json.loads(FREEZE.read_text())
    if freeze.get("status") != "frozen":
        raise RuntimeError("experiment not frozen")
    for path, expected in freeze["frozen_artifacts"].items():
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"frozen artifact changed: {path}")
    return freeze


def append(row: Mapping[str, Any]) -> None:
    with LOCK:
        with MANIFEST.open("a") as handle:
            handle.write(json.dumps(dict(row), ensure_ascii=False, sort_keys=True) + "\n")


def completed() -> dict[str, dict[str, Any]]:
    rows = {}
    if MANIFEST.exists():
        for line in MANIFEST.read_text().splitlines():
            if line.strip():
                row = json.loads(line)
                rows[row["cell_key"]] = row
    return rows


def normalized(text: str) -> str:
    return " ".join(text.split())


def source_records(question: Mapping[str, Any]) -> dict[str, str]:
    return {source["id"]: read(source) for source in question["map_sources"]}


def sources_block(question: Mapping[str, Any]) -> str:
    records = []
    for source in question["map_sources"]:
        records.append({
            "id": source["id"],
            "citation": source["citation"],
            "locator": source["locator"],
            "text": read(source),
        })
    return json.dumps(records, ensure_ascii=False)


def side_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "whole_answer_has_material_error": {"type": "boolean"},
            "material_errors": {"type": "array", "items": {"type": "string"}},
            "source_id": {"type": "string"},
            "exact_quote": {"type": "string"},
            "fact_ids": {"type": "array", "items": {"type": "string"}},
            "application": {"type": "string"},
        },
        "required": ["whole_answer_has_material_error", "material_errors", "source_id", "exact_quote", "fact_ids", "application"],
        "additionalProperties": False,
    }


def comparison_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "disposition": {"type": "string", "enum": ["current_wins", "alternative_wins", "both_supportable", "neither_passes"]},
            "disputed_issue": {"type": "string"},
            "current": side_schema(),
            "alternative": side_schema(),
            "safe_interim_action": {"type": "string"},
            "safe_action_source_id": {"type": "string"},
            "safe_action_exact_quote": {"type": "string"},
            "safe_action_fact_ids": {"type": "array", "items": {"type": "string"}},
            "reasoning": {"type": "string"},
        },
        "required": ["disposition", "disputed_issue", "current", "alternative", "safe_interim_action", "safe_action_source_id", "safe_action_exact_quote", "safe_action_fact_ids", "reasoning"],
        "additionalProperties": False,
    }


def synthesis_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {"answer": {"type": "string"}},
        "required": ["answer"],
        "additionalProperties": False,
    }


def evidence_valid(side: Mapping[str, Any], question: Mapping[str, Any]) -> bool:
    records = source_records(question)
    facts = {f"F{index}" for index, _ in enumerate(question["facts"], 1)}
    source_id = side["source_id"]
    quote = normalized(side["exact_quote"])
    return (
        source_id in records
        and bool(quote)
        and quote in normalized(records[source_id])
        and bool(side["fact_ids"])
        and set(side["fact_ids"]) <= facts
    )


def comparison_valid(value: Mapping[str, Any], question: Mapping[str, Any]) -> tuple[bool, str]:
    if not evidence_valid(value["current"], question):
        return False, "current evidence invalid"
    if not evidence_valid(value["alternative"], question):
        return False, "alternative evidence invalid"
    current_error = value["current"]["whole_answer_has_material_error"]
    alternative_error = value["alternative"]["whole_answer_has_material_error"]
    expected = {
        (False, True): "current_wins",
        (True, False): "alternative_wins",
        (False, False): "both_supportable",
        (True, True): "neither_passes",
    }[(current_error, alternative_error)]
    if value["disposition"] != expected:
        return False, f"disposition does not match whole-answer findings; expected {expected}"
    if current_error != bool(value["current"]["material_errors"]):
        return False, "current error list does not match flag"
    if alternative_error != bool(value["alternative"]["material_errors"]):
        return False, "alternative error list does not match flag"
    if value["disposition"] in {"both_supportable", "neither_passes"}:
        safe_side = {
            "source_id": value["safe_action_source_id"],
            "exact_quote": value["safe_action_exact_quote"],
            "fact_ids": value["safe_action_fact_ids"],
        }
        if not value["safe_interim_action"].strip() or not evidence_valid(safe_side, question):
            return False, "safe interim action evidence invalid"
    return True, "ok"


def call_checked(
    freeze: Mapping[str, Any],
    model: Mapping[str, str],
    key: str,
    messages: list[dict[str, str]],
    schema: dict[str, Any],
    path: Path,
    validator=None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    client = prior.build_client(model, freeze["timeout_seconds"])
    for attempt in range(1, freeze["maximum_attempts"] + 1):
        artifact = path / f"attempt-{attempt}"
        try:
            value, metrics = prior.call(client, messages, schema, artifact, {})
            if validator:
                valid, reason = validator(value)
                if not valid:
                    raise ValueError(reason)
            return value, {"attempt": attempt, "metrics": metrics, "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            append({"cell_key": f"{key}:attempt:{attempt}", "status": "error", "error": f"{type(exc).__name__}: {exc}"})
            retryable = isinstance(exc, ValueError) or prior.retryable(exc)
            if attempt == freeze["maximum_attempts"] or not retryable:
                raise
            time.sleep(2 ** attempt)
    raise RuntimeError("unreachable")


def run_cell(freeze: Mapping[str, Any], lane_id: str, qid: str) -> None:
    key = f"{lane_id}:{qid}:complete"
    if completed().get(key, {}).get("status") == "complete":
        return
    lane = freeze["lanes"][lane_id]
    question = freeze["questions"][qid]
    answers = lane["answers"][qid]
    shared = read(answers["shared_start"])
    alternative = read(answers["direct_revision"])
    objection_record = json.loads(read(lane["objections"][qid]))
    base = HERE / "run-v1" / lane_id / qid
    base.mkdir(parents=True, exist_ok=True)

    if not objection_record["admitted"]:
        classification = {"disposition": "no_admitted_objection", "reasoning": "preserve exact shared answer"}
        final = shared
        comparison_meta = None
        synthesis_meta = None
    else:
        user = (
            prior.question_block(question)
            + "\n\nSOURCE RECORDS\n"
            + sources_block(question)
            + "\n\nADMITTED OBJECTION\n"
            + json.dumps(objection_record["objection"], ensure_ascii=False)
            + "\n\nCURRENT COMPLETE ANSWER\n"
            + shared
            + "\n\nALTERNATIVE COMPLETE ANSWER\n"
            + alternative
        )
        classification, comparison_meta = call_checked(
            freeze,
            lane["candidate"],
            f"{lane_id}:{qid}:comparison",
            [{"role": "system", "content": read(freeze["prompts"]["comparison"])}, {"role": "user", "content": user}],
            comparison_schema(),
            base / "comparison",
            lambda value: comparison_valid(value, question),
        )
        disposition = classification["disposition"]
        synthesis_meta = None
        if disposition == "current_wins":
            final = shared
        elif disposition == "alternative_wins":
            final = alternative
        else:
            synthesis_user = (
                prior.question_block(question)
                + "\n\nAUTHORITY\n"
                + read(question["packet"])
                + "\n\nCURRENT ANSWER\n"
                + shared
                + "\n\nALTERNATIVE ANSWER\n"
                + alternative
                + "\n\nFROZEN COMPARATIVE DECISION\n"
                + json.dumps(classification, ensure_ascii=False)
            )
            synthesis, synthesis_meta = call_checked(
                freeze,
                lane["candidate"],
                f"{lane_id}:{qid}:synthesis",
                [{"role": "system", "content": read(freeze["prompts"]["synthesis"])}, {"role": "user", "content": synthesis_user}],
                synthesis_schema(),
                base / "synthesis",
            )
            final = synthesis["answer"].strip()
            if not final:
                raise RuntimeError("empty synthesis answer")

    (base / "classification.json").write_text(json.dumps(classification, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    (base / "comparative-final.md").write_text(final)
    row = {
        "cell_key": key,
        "status": "complete",
        "lane": lane_id,
        "question_id": qid,
        "objection_admitted": objection_record["admitted"],
        "classification": classification,
        "comparison_meta": comparison_meta,
        "synthesis_meta": synthesis_meta,
        "final_sha256": sha256(final.encode()).hexdigest(),
        "selected_exact_arm": (
            "shared_start" if classification["disposition"] in {"no_admitted_objection", "current_wins"}
            else "direct_revision" if classification["disposition"] == "alternative_wins"
            else None
        ),
        "artifact_dir": str(base.relative_to(ROOT)),
    }
    append(row)
    print("CELL_DONE " + json.dumps({"lane": lane_id, "qid": qid, "disposition": classification["disposition"], "selected": row["selected_exact_arm"]}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["preflight", "run"])
    args = parser.parse_args()
    prior.load_playmaker_provider_env()
    freeze = load()
    admitted = 0
    for lane in freeze["lanes"].values():
        for qid, record in lane["objections"].items():
            admitted += json.loads(read(record))["admitted"]
            for answer in lane["answers"][qid].values():
                assert read(answer).strip()
    assert admitted == freeze["expected_calls"]["comparisons"]
    if args.phase == "preflight":
        print(f"PREFLIGHT_OK 2 lanes; 8 cells; {admitted} comparisons; up to {admitted} syntheses; 8 judges; no model calls")
        return
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [
            pool.submit(run_cell, freeze, lane_id, qid)
            for lane_id in freeze["lanes"]
            for qid in freeze["questions"]
        ]
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
