"""Retry Gemma provider timeouts and their dependent revisions as authorized."""

from __future__ import annotations

import json

import run_joint_credit_gemma_qwen_v1 as extension


base = extension.base
LANE = "gemma"


def main() -> None:
    base.PREFIX = extension.EXTENSION_PREFIX
    base.ARTIFACT_ROOT = extension.EXTENSION_ARTIFACT_ROOT
    base.load_frozen = extension.load_extension
    frozen = extension.load_extension()
    manifest_path = base.PACKET_DIR / "joint-credit-full-manifest-gemma-v1.jsonl"
    state = base.manifest_state(manifest_path)
    packets = base.source_packets(frozen)
    core = base.CORE_PATH.read_text(encoding="utf-8")
    audit = base.AUDIT_PATH.read_text(encoding="utf-8")
    schema = json.loads(base.SCHEMA_PATH.read_text(encoding="utf-8"))

    failed = [
        record for record in state.values()
        if record.get("kind") == "candidate"
        and record.get("lane") == LANE
        and record.get("status") == "provider_error"
    ]
    base.append_manifest(manifest_path, {
        "cell_key": f"{base.PREFIX}:{LANE}:retry-authorization",
        "kind": "retry_authorization",
        "status": "authorized",
        "reason": "user explicitly requested retry of Gemma timeout",
        "target_count": len(failed),
        "targets": [record["cell_key"] for record in failed],
    })
    for old in failed:
        condition = str(old["condition"])
        draft_record = None
        if condition in {"C", "D"}:
            draft_condition = "A" if condition == "C" else "B"
            draft_record = state.get(base.candidate_key(
                LANE, str(old["matter_id"]), int(old["repetition"]), draft_condition
            ))
        record = base.run_candidate_call(
            lane=LANE,
            matter_id=str(old["matter_id"]),
            repetition=int(old["repetition"]),
            condition=condition,
            question=frozen["matters"][str(old["matter_id"])]["question"],
            core=core,
            audit=audit,
            schema=schema,
            sources=packets[condition],
            manifest_path=manifest_path,
            draft_record=draft_record,
        )
        state[record["cell_key"]] = record

    for block in frozen["schedule"]["candidate_blocks"]:
        matter_id = str(block["matter_id"])
        repetition = int(block["repetition"])
        for condition, draft_condition in (("C", "A"), ("D", "B")):
            key = base.candidate_key(LANE, matter_id, repetition, condition)
            old = state.get(key)
            if not old or old.get("status") != "no_draft":
                continue
            draft = state.get(base.candidate_key(
                LANE, matter_id, repetition, draft_condition
            ))
            if not draft or draft.get("status") != "answered":
                continue
            record = base.run_candidate_call(
                lane=LANE,
                matter_id=matter_id,
                repetition=repetition,
                condition=condition,
                question=frozen["matters"][matter_id]["question"],
                core=core,
                audit=audit,
                schema=schema,
                sources=packets[condition],
                manifest_path=manifest_path,
                draft_record=draft,
            )
            state[key] = record


if __name__ == "__main__":
    main()
