"""Run one provider lane of the frozen roles-and-permissions transfer test."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
TRANSFER_DIR = ROOT / "experiments" / "joint-credit-transfer-v1"
BASE_RUNNER_PATH = ROOT / "experiments" / "joint-credit-packet" / "run_joint_credit_v1.py"
PREFIX = "joint-credit-transfer-v1"


def load_base() -> Any:
    spec = importlib.util.spec_from_file_location("joint_credit_runner_base", BASE_RUNNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the reviewed joint-credit runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.PACKET_DIR = TRANSFER_DIR
    module.MANIFEST_PATH = TRANSFER_DIR / "freeze-manifest-v1.json"
    module.ARTIFACT_ROOT = TRANSFER_DIR / "transfer-v1"
    module.PREFIX = PREFIX
    module.RULES_PATH = TRANSFER_DIR / "frozen-packet-v1" / "roles-rules-v1.md"
    module.CASEBOOK_PATH = TRANSFER_DIR / "frozen-packet-v1" / "roles-casebook-v1.md"
    module.PLAYBOOK_PATH = TRANSFER_DIR / "frozen-packet-v1" / "roles-playbook-v1.md"
    module.AUDIT_PATH = TRANSFER_DIR / "audit-instructions-v1.md"
    return module


BASE = load_base()


def resolved_judge_prompt(base: str, matter: Mapping[str, Any]) -> str:
    checks = "\n".join(
        f"{index}. {item}"
        for index, item in enumerate(matter["required_issue_checks"], start=1)
    )
    guards = "\n".join(f"- {item}" for item in matter["error_guards"])
    return (
        f"{base.rstrip()}\n\nFrozen issue checklist for this matter:\n{checks}\n\n"
        f"Frozen error guards:\n{guards}\n\n"
        "Evaluate each candidate against every checklist item and error guard. "
        "Treat a missing material item as a coverage loss and an incorrect or "
        "overstated proposition as an accuracy loss. Do not infer content that "
        "the candidate did not state. The checklist is evaluator-only.\n"
    )


BASE.resolved_judge_prompt = resolved_judge_prompt


def candidate_manifest(lane: str) -> Path:
    return TRANSFER_DIR / f"transfer-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return TRANSFER_DIR / f"transfer-judge-manifest-{lane}-v1.jsonl"


def run_candidates(lane: str, frozen: Mapping[str, Any]) -> None:
    path = candidate_manifest(lane)
    state = BASE.manifest_state(path)
    packets = BASE.source_packets(frozen)
    core = BASE.CORE_PATH.read_text(encoding="utf-8")
    audit = BASE.AUDIT_PATH.read_text(encoding="utf-8")
    schema = json.loads(BASE.SCHEMA_PATH.read_text(encoding="utf-8"))
    terminal = {"answered", "no_answer", "provider_error", "no_draft"}
    for block in frozen["schedule"]["candidate_blocks"]:
        matter_id = block["matter_id"]
        repetition = int(block["repetition"])
        question = frozen["matters"][matter_id]["question"]
        for condition in block["direct_order"]:
            key = BASE.candidate_key(lane, matter_id, repetition, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
                continue
            if prior:
                raise RuntimeError(f"Incomplete candidate cannot be retried: {key}")
            state[key] = BASE.run_candidate_call(
                lane=lane,
                matter_id=matter_id,
                repetition=repetition,
                condition=condition,
                question=question,
                core=core,
                audit=audit,
                schema=schema,
                sources=packets[condition],
                manifest_path=path,
            )
        for condition in block["revision_order"]:
            key = BASE.candidate_key(lane, matter_id, repetition, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
                continue
            if prior:
                raise RuntimeError(f"Incomplete revision cannot be retried: {key}")
            draft_condition = "A" if condition == "C" else "B"
            draft_record = state.get(
                BASE.candidate_key(lane, matter_id, repetition, draft_condition)
            )
            if not draft_record or draft_record.get("status") != "answered":
                record = {
                    "cell_key": key,
                    "status": "no_draft",
                    "kind": "candidate",
                    "lane": lane,
                    "matter_id": matter_id,
                    "repetition": repetition,
                    "condition": condition,
                    "draft_condition": draft_condition,
                }
                BASE.append_manifest(path, record)
                state[key] = record
                continue
            state[key] = BASE.run_candidate_call(
                lane=lane,
                matter_id=matter_id,
                repetition=repetition,
                condition=condition,
                question=question,
                core=core,
                audit=audit,
                schema=schema,
                sources=packets[condition],
                manifest_path=path,
                draft_record=draft_record,
            )
    records = [
        record for key, record in state.items()
        if key.startswith(f"{PREFIX}:{lane}:") and record.get("kind") == "candidate"
    ]
    print(f"CANDIDATE_LANE_COMPLETE lane={lane} terminal={len(records)}/32", flush=True)


def run_judges(lane: str, frozen: Mapping[str, Any]) -> None:
    candidates = BASE.manifest_state(candidate_manifest(lane))
    path = judge_manifest(lane)
    state = BASE.manifest_state(path)
    terminal = {"complete", "judge_error", "no_candidates"}
    for block in frozen["schedule"]["candidate_blocks"]:
        matter_id = block["matter_id"]
        repetition = int(block["repetition"])
        for contrast, numerator, denominator in BASE.CONTRASTS:
            key = f"{PREFIX}:{lane}:{matter_id}:r{repetition}:judge:{contrast}"
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
                continue
            if prior:
                raise RuntimeError(f"Incomplete judge cannot be retried: {key}")
            state[key] = BASE.run_judge_call(
                lane=lane,
                matter_id=matter_id,
                repetition=repetition,
                contrast=contrast,
                numerator=numerator,
                denominator=denominator,
                frozen=frozen,
                candidate_state=candidates,
                manifest_path=path,
            )
    records = [
        record for key, record in state.items()
        if key.startswith(f"{PREFIX}:{lane}:") and record.get("kind") == "judge"
    ]
    print(f"JUDGE_LANE_COMPLETE lane={lane} terminal={len(records)}/40", flush=True)


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    packets = BASE.source_packets(frozen)
    core = BASE.CORE_PATH.read_text(encoding="utf-8")
    audit = BASE.AUDIT_PATH.read_text(encoding="utf-8")
    matter = frozen["matters"]["JR-04"]
    direct = BASE.prompt_messages(
        question=matter["question"], core=core, sources=packets["B"], condition="B"
    )
    revision = BASE.prompt_messages(
        question=matter["question"], core=core, sources=packets["D"], condition="D",
        draft="Stored draft placeholder.", audit=audit,
    )
    candidate_blob = json.dumps({"direct": direct, "revision": revision})
    leaks = [item for item in matter["required_issue_checks"] if item in candidate_blob]
    if leaks:
        raise RuntimeError("Evaluator checklist leaked into candidate messages")
    print(json.dumps({
        "status": "PASS",
        "lane": lane,
        "model": frozen["models"][lane],
        "candidate_blocks": len(frozen["schedule"]["candidate_blocks"]),
        "candidate_calls": 32,
        "judge_pairs": 40,
        "rules_sources": len(packets["A"]),
        "full_sources": len(packets["B"]),
        "largest_preflight_message_characters": max(
            sum(len(message["content"]) for message in direct),
            sum(len(message["content"]) for message in revision),
        ),
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=("luna", "gemini", "deepseek"))
    parser.add_argument("--phase", choices=("candidate", "judge"), default="candidate")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = BASE.load_frozen()
    if args.check_only:
        check_only(args.lane, frozen)
    elif args.phase == "candidate":
        run_candidates(args.lane, frozen)
    else:
        run_judges(args.lane, frozen)


if __name__ == "__main__":
    main()
