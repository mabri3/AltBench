#!/usr/bin/env python3
from __future__ import annotations

import argparse
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import threading
import time
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/comparative-branch-resolution-terra-luna-v1"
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


def completed() -> set[str]:
    if not MANIFEST.exists():
        return set()
    return {
        row["cell_key"]
        for row in map(json.loads, MANIFEST.read_text().splitlines())
        if row.get("status") == "complete"
    }


def object_schema(properties: dict[str, Any], required: list[str]) -> dict[str, Any]:
    return {"type": "object", "properties": properties, "required": required, "additionalProperties": False}


def initial_schema() -> dict[str, Any]:
    issue = object_schema({
        "issue_id": {"type": "string"},
        "dispute": {"type": "string"},
        "current_question": {"type": "string"},
        "alternative_question": {"type": "string"},
    }, ["issue_id", "dispute", "current_question", "alternative_question"])
    return object_schema({
        "shared_error_hypotheses": {"type": "array", "items": {"type": "string"}, "maxItems": 3},
        "dispositive_issues": {"type": "array", "items": issue, "minItems": 1, "maxItems": 3},
    }, ["shared_error_hypotheses", "dispositive_issues"])


def round1_schema() -> dict[str, Any]:
    response = object_schema({
        "issue_id": {"type": "string"},
        "conclusion": {"type": "string"},
        "source_id": {"type": "string"},
        "exact_quote": {"type": "string"},
        "fact_ids": {"type": "array", "items": {"type": "string"}},
        "application": {"type": "string"},
        "strongest_own_defect": {"type": "string"},
        "concession": {"type": "string"},
    }, ["issue_id", "conclusion", "source_id", "exact_quote", "fact_ids", "application", "strongest_own_defect", "concession"])
    return object_schema({
        "side": {"type": "string", "enum": ["current", "alternative"]},
        "responses": {"type": "array", "items": response, "minItems": 1, "maxItems": 3},
    }, ["side", "responses"])


def followup_schema() -> dict[str, Any]:
    return object_schema({
        "unresolved_issue_ids": {"type": "array", "items": {"type": "string"}},
        "current_question": {"type": "string"},
        "alternative_question": {"type": "string"},
        "reasoning": {"type": "string"},
    }, ["unresolved_issue_ids", "current_question", "alternative_question", "reasoning"])


def round2_schema() -> dict[str, Any]:
    return object_schema({
        "side": {"type": "string", "enum": ["current", "alternative"]},
        "answer": {"type": "string"},
        "source_id": {"type": "string"},
        "exact_quote": {"type": "string"},
        "fact_ids": {"type": "array", "items": {"type": "string"}},
        "response_to_opponent": {"type": "string"},
        "final_concession": {"type": "string"},
    }, ["side", "answer", "source_id", "exact_quote", "fact_ids", "response_to_opponent", "final_concession"])


def final_schema(freeze: Mapping[str, Any]) -> dict[str, Any]:
    ledger = object_schema({
        "issue_id": {"type": "string"},
        "status": {"type": "string", "enum": ["current_supported", "alternative_supported", "both_supportable", "neither_supported"]},
        "source_id": {"type": "string"},
        "exact_quote": {"type": "string"},
        "fact_ids": {"type": "array", "items": {"type": "string"}},
        "reasoning": {"type": "string"},
    }, ["issue_id", "status", "source_id", "exact_quote", "fact_ids", "reasoning"])
    return object_schema({
        "disposition": {"type": "string", "enum": freeze["dispositions"]},
        "consensus_status": {"type": "string", "enum": freeze["consensus_states"]},
        "issue_ledger": {"type": "array", "items": ledger, "minItems": 1, "maxItems": 3},
        "current_whole_answer_material_errors": {"type": "array", "items": {"type": "string"}},
        "alternative_whole_answer_material_errors": {"type": "array", "items": {"type": "string"}},
        "fallback_answer": {"type": "string"},
        "reasoning": {"type": "string"},
    }, ["disposition", "consensus_status", "issue_ledger", "current_whole_answer_material_errors", "alternative_whole_answer_material_errors", "fallback_answer", "reasoning"])


def repair_schema() -> dict[str, Any]:
    repair = object_schema({
        "issue_id": {"type": "string"},
        "source_id": {"type": "string"},
        "exact_quote": {"type": "string"},
        "fact_ids": {"type": "array", "items": {"type": "string"}},
    }, ["issue_id", "source_id", "exact_quote", "fact_ids"])
    return object_schema({"repairs": {"type": "array", "items": repair, "minItems": 1, "maxItems": 3}}, ["repairs"])


def source_records(question: Mapping[str, Any]) -> list[dict[str, str]]:
    return [{"id": item["id"], "citation": item["citation"], "locator": item["locator"], "text": read(item)} for item in question["map_sources"]]


def normalized(text: str) -> str:
    return " ".join(text.split())


def evidence_valid(item: Mapping[str, Any], question: Mapping[str, Any]) -> bool:
    sources = {record["id"]: record["text"] for record in source_records(question)}
    facts = {f"F{i}" for i in range(1, len(question["facts"]) + 1)}
    source_id = item.get("source_id", "")
    quote = normalized(item.get("exact_quote", ""))
    fact_ids = item.get("fact_ids", [])
    return source_id in sources and bool(quote) and quote in normalized(sources[source_id]) and bool(fact_ids) and set(fact_ids) <= facts


def call_stage(freeze: Mapping[str, Any], model: Mapping[str, str], key: str, prompt: str, user: str,
               schema: dict[str, Any], path: Path, validator: Callable[[dict[str, Any]], tuple[bool, str]] | None = None) -> tuple[dict[str, Any], dict[str, Any]]:
    client = prior.prior.build_client(model, freeze["timeout_seconds"])
    errors = []
    for attempt in range(1, freeze["maximum_attempts"] + 1):
        try:
            value, metrics = prior.prior.call(client, [{"role": "system", "content": prompt}, {"role": "user", "content": user}], schema, path / f"attempt-{attempt}", {})
            if validator:
                valid, reason = validator(value)
                if not valid:
                    raise ValueError(reason)
            return value, {"attempt": attempt, "metrics": metrics, "artifact_dir": str((path / f"attempt-{attempt}").relative_to(ROOT)), "prior_errors": errors}
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            errors.append(error)
            append({"cell_key": f"{key}:attempt:{attempt}", "status": "error", "error": error})
            if attempt == freeze["maximum_attempts"] or not (isinstance(exc, ValueError) or prior.prior.retryable(exc)):
                raise
            time.sleep(2 ** attempt)
    raise RuntimeError("unreachable")


def ids_validator(initial: Mapping[str, Any]) -> Callable[[dict[str, Any]], tuple[bool, str]]:
    expected = [item["issue_id"] for item in initial["dispositive_issues"]]
    def validate(value: dict[str, Any]) -> tuple[bool, str]:
        actual = [item["issue_id"] for item in value["responses"]]
        return (actual == expected, "ok" if actual == expected else f"issue IDs {actual} do not match {expected}")
    return validate


def base_user(question: Mapping[str, Any], objection: Mapping[str, Any], current: str, alternative: str) -> str:
    return (prior.prior.question_block(question) + "\n\nSOURCE RECORDS\n" + json.dumps(source_records(question), ensure_ascii=False)
            + "\n\nADMITTED OBJECTION\n" + json.dumps(objection, ensure_ascii=False)
            + "\n\nCURRENT COMPLETE ANSWER\n" + current
            + "\n\nALTERNATIVE COMPLETE ANSWER\n" + alternative)


def run_cell(freeze: Mapping[str, Any], lane_id: str, qid: str) -> None:
    key = f"{lane_id}:{qid}:complete"
    if key in completed():
        return
    lane = freeze["lanes"][lane_id]
    question = freeze["questions"][qid]
    current = read(lane["answers"][qid]["shared_start"])
    alternative = read(lane["answers"][qid]["direct_revision"])
    objection_record = json.loads(read(lane["objections"][qid]))
    base = HERE / "run-v1" / lane_id / qid
    base.mkdir(parents=True, exist_ok=True)
    calls: list[dict[str, Any]] = []
    repairs: list[dict[str, Any]] = []

    if not objection_record["admitted"]:
        final_decision = {"disposition": "no_admitted_objection", "consensus_status": "not_applicable", "reasoning": "preserve exact shared answer"}
        final = current
        selected = "shared_start"
    else:
        common = base_user(question, objection_record["objection"], current, alternative)
        initial, meta = call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:initial", read(freeze["prompts"]["judge_initial"]), common, initial_schema(), base / "01-judge-initial",
            lambda value: (len({i["issue_id"] for i in value["dispositive_issues"]}) == len(value["dispositive_issues"]), "duplicate issue IDs"))
        calls.append({"stage": "judge_initial", **meta})
        issue_ids = [item["issue_id"] for item in initial["dispositive_issues"]]

        def round1(side: str) -> tuple[dict[str, Any], dict[str, Any]]:
            assigned = current if side == "current" else alternative
            user = common + "\n\nJUDGE ISSUES\n" + json.dumps(initial, ensure_ascii=False) + f"\n\nASSIGNED SIDE\n{side}\n\nASSIGNED ANSWER\n{assigned}"
            return call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:r1:{side}", read(freeze["prompts"]["advocate_round1"]), user, round1_schema(), base / f"02-round1-{side}",
                lambda value: (value["side"] == side and ids_validator(initial)(value)[0], "side or issue IDs do not match"))

        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = {side: pool.submit(round1, side) for side in ("current", "alternative")}
            r1 = {side: future.result() for side, future in futures.items()}
        current_r1, current_meta = r1["current"]
        alternative_r1, alternative_meta = r1["alternative"]
        calls.extend([{"stage": "current_round1", **current_meta}, {"stage": "alternative_round1", **alternative_meta}])

        transcript1 = common + "\n\nINITIAL JUDGE\n" + json.dumps(initial, ensure_ascii=False) + "\n\nCURRENT ROUND ONE\n" + json.dumps(current_r1, ensure_ascii=False) + "\n\nALTERNATIVE ROUND ONE\n" + json.dumps(alternative_r1, ensure_ascii=False)
        followup, meta = call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:followup", read(freeze["prompts"]["judge_followup"]), transcript1, followup_schema(), base / "03-judge-followup",
            lambda value: (set(value["unresolved_issue_ids"]) <= set(issue_ids), "unknown unresolved issue ID"))
        calls.append({"stage": "judge_followup", **meta})

        def round2(side: str) -> tuple[dict[str, Any], dict[str, Any]]:
            question_text = followup[f"{side}_question"]
            user = transcript1 + "\n\nJUDGE FOLLOW-UP\n" + json.dumps(followup, ensure_ascii=False) + f"\n\nASSIGNED SIDE\n{side}\n\nYOUR FINAL QUESTION\n{question_text}"
            return call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:r2:{side}", read(freeze["prompts"]["advocate_round2"]), user, round2_schema(), base / f"04-round2-{side}",
                lambda value: (value["side"] == side, "wrong side"))

        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = {side: pool.submit(round2, side) for side in ("current", "alternative")}
            r2 = {side: future.result() for side, future in futures.items()}
        current_r2, current_meta = r2["current"]
        alternative_r2, alternative_meta = r2["alternative"]
        calls.extend([{"stage": "current_round2", **current_meta}, {"stage": "alternative_round2", **alternative_meta}])

        full = transcript1 + "\n\nJUDGE FOLLOW-UP\n" + json.dumps(followup, ensure_ascii=False) + "\n\nCURRENT ROUND TWO\n" + json.dumps(current_r2, ensure_ascii=False) + "\n\nALTERNATIVE ROUND TWO\n" + json.dumps(alternative_r2, ensure_ascii=False)
        final_decision, meta = call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:final", read(freeze["prompts"]["judge_final"]), full, final_schema(freeze), base / "05-judge-final")
        calls.append({"stage": "judge_final", **meta})
        (base / "final-decision-raw-locked.json").write_text(json.dumps(final_decision, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
        locked = deepcopy(final_decision)

        invalid = [item["issue_id"] for item in final_decision["issue_ledger"] if not evidence_valid(item, question)]
        for repair_number in range(1, freeze["maximum_field_repairs"] + 1):
            if not invalid:
                break
            repair_user = common + "\n\nLOCKED FINAL DECISION\n" + json.dumps(locked, ensure_ascii=False) + "\n\nINVALID ISSUE IDS\n" + json.dumps(invalid) + "\n\nOnly repair evidence fields."
            repair, meta = call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:repair:{repair_number}", read(freeze["prompts"]["evidence_repair"]), repair_user, repair_schema(), base / f"06-evidence-repair-{repair_number}")
            calls.append({"stage": f"evidence_repair_{repair_number}", **meta})
            allowed = set(invalid)
            for item in repair["repairs"]:
                if item["issue_id"] not in allowed or not evidence_valid(item, question):
                    continue
                for ledger in final_decision["issue_ledger"]:
                    if ledger["issue_id"] == item["issue_id"]:
                        before = {key: ledger[key] for key in ("source_id", "exact_quote", "fact_ids")}
                        for field in ("source_id", "exact_quote", "fact_ids"):
                            ledger[field] = item[field]
                        repairs.append({"issue_id": item["issue_id"], "before": before, "after": item})
            invalid = [item["issue_id"] for item in final_decision["issue_ledger"] if not evidence_valid(item, question)]

        if any(final_decision[key] != locked[key] for key in ("disposition", "consensus_status", "current_whole_answer_material_errors", "alternative_whole_answer_material_errors", "fallback_answer", "reasoning")):
            raise RuntimeError("field repair changed locked legal decision")
        disposition = final_decision["disposition"]
        if disposition == "current_wins":
            final, selected = current, "shared_start"
        elif disposition == "alternative_wins":
            final, selected = alternative, "direct_revision"
        else:
            final, selected = final_decision["fallback_answer"].strip(), None
            if not final:
                raise RuntimeError("empty fallback answer")
        final_decision["remaining_invalid_evidence_issue_ids"] = invalid

    (base / "final-decision.json").write_text(json.dumps(final_decision, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    (base / "cross-examination-final.md").write_text(final)
    row = {
        "cell_key": key, "status": "complete", "lane": lane_id, "question_id": qid,
        "objection_admitted": objection_record["admitted"], "classification": final_decision,
        "selected_exact_arm": selected, "final_sha256": sha256(final.encode()).hexdigest(),
        "calls": calls, "field_repairs": repairs, "artifact_dir": str(base.relative_to(ROOT)),
    }
    append(row)
    print("CELL_DONE " + json.dumps({"lane": lane_id, "qid": qid, "disposition": final_decision["disposition"], "selected": selected, "calls": len(calls), "repairs": len(repairs)}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["preflight", "run"])
    args = parser.parse_args()
    prior.prior.load_playmaker_provider_env()
    freeze = load()
    admitted = 0
    for lane in freeze["lanes"].values():
        for qid, objection in lane["objections"].items():
            admitted += json.loads(read(objection))["admitted"]
            for answer in lane["answers"][qid].values():
                assert read(answer).strip()
    assert admitted == freeze["expected_calls"]["admitted_cells"] == 4
    if args.phase == "preflight":
        print("PREFLIGHT_OK 2 lanes; 8 cells; 4 disputes; 28 base candidate calls; up to 8 field repairs; 8 later judges; no model calls")
        return
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(run_cell, freeze, lane_id, qid) for lane_id in freeze["lanes"] for qid in freeze["questions"]]
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
