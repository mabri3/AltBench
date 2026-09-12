#!/usr/bin/env python3
"""Preserve the first usable Terra FC18 follow-up after its ID-only mismatch."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from hashlib import sha256
import json

import run_candidates_v1 as runner


def raw(path):
    return json.loads(path.read_text())


def main() -> None:
    runner.prior.prior.load_playmaker_provider_env()
    freeze = runner.load()
    lane_id, qid = "terra_medium", "FC18-N2"
    lane = freeze["lanes"][lane_id]
    question = freeze["questions"][qid]
    current = runner.read(lane["answers"][qid]["shared_start"])
    alternative = runner.read(lane["answers"][qid]["direct_revision"])
    objection = json.loads(runner.read(lane["objections"][qid]))
    base = runner.HERE / "run-v1" / lane_id / qid
    common = runner.base_user(question, objection["objection"], current, alternative)
    initial = raw(base / "01-judge-initial/attempt-1/raw-output.txt")
    current_r1 = raw(base / "02-round1-current/attempt-2/raw-output.txt")
    alternative_r1 = raw(base / "02-round1-alternative/attempt-1/raw-output.txt")
    followup = raw(base / "03-judge-followup/attempt-1/raw-output.txt")
    transcript1 = common + "\n\nINITIAL JUDGE\n" + json.dumps(initial, ensure_ascii=False) + "\n\nCURRENT ROUND ONE\n" + json.dumps(current_r1, ensure_ascii=False) + "\n\nALTERNATIVE ROUND ONE\n" + json.dumps(alternative_r1, ensure_ascii=False)

    def round2(side):
        user = transcript1 + "\n\nJUDGE FOLLOW-UP\n" + json.dumps(followup, ensure_ascii=False) + f"\n\nASSIGNED SIDE\n{side}\n\nYOUR FINAL QUESTION\n{followup[f'{side}_question']}"
        return runner.call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:continued:r2:{side}", runner.read(freeze["prompts"]["advocate_round2"]), user, runner.round2_schema(), base / f"04-round2-{side}", lambda value: (value["side"] == side, "wrong side"))

    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {side: pool.submit(round2, side) for side in ("current", "alternative")}
        r2 = {side: future.result() for side, future in futures.items()}
    current_r2, current_meta = r2["current"]
    alternative_r2, alternative_meta = r2["alternative"]
    full = transcript1 + "\n\nJUDGE FOLLOW-UP\n" + json.dumps(followup, ensure_ascii=False) + "\n\nCURRENT ROUND TWO\n" + json.dumps(current_r2, ensure_ascii=False) + "\n\nALTERNATIVE ROUND TWO\n" + json.dumps(alternative_r2, ensure_ascii=False)
    decision, final_meta = runner.call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:continued:final", runner.read(freeze["prompts"]["judge_final"]), full, runner.final_schema(freeze), base / "05-judge-final")
    (base / "final-decision-raw-locked.json").write_text(json.dumps(decision, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    locked = deepcopy(decision)
    repairs = []
    calls = [
        {"stage": "judge_initial", "attempt": 1, "metrics": {"latency_ms": 0}, "artifact_dir": str((base / "01-judge-initial/attempt-1").relative_to(runner.ROOT)), "preserved_before_continuation": True},
        {"stage": "current_round1", "attempt": 2, "metrics": {"latency_ms": 0}, "artifact_dir": str((base / "02-round1-current/attempt-2").relative_to(runner.ROOT)), "preserved_before_continuation": True},
        {"stage": "alternative_round1", "attempt": 1, "metrics": {"latency_ms": 0}, "artifact_dir": str((base / "02-round1-alternative/attempt-1").relative_to(runner.ROOT)), "preserved_before_continuation": True},
        {"stage": "judge_followup", "attempt": 1, "metrics": {"latency_ms": 0}, "artifact_dir": str((base / "03-judge-followup/attempt-1").relative_to(runner.ROOT)), "preserved_usable_id_mismatch": True},
        {"stage": "current_round2", **current_meta},
        {"stage": "alternative_round2", **alternative_meta},
        {"stage": "judge_final", **final_meta},
    ]
    invalid = [item["issue_id"] for item in decision["issue_ledger"] if not runner.evidence_valid(item, question)]
    for number in range(1, freeze["maximum_field_repairs"] + 1):
        if not invalid:
            break
        user = common + "\n\nLOCKED FINAL DECISION\n" + json.dumps(locked, ensure_ascii=False) + "\n\nINVALID ISSUE IDS\n" + json.dumps(invalid)
        repair, meta = runner.call_stage(freeze, lane["candidate"], f"{lane_id}:{qid}:continued:repair:{number}", runner.read(freeze["prompts"]["evidence_repair"]), user, runner.repair_schema(), base / f"06-evidence-repair-{number}")
        calls.append({"stage": f"evidence_repair_{number}", **meta})
        for item in repair["repairs"]:
            if item["issue_id"] not in invalid or not runner.evidence_valid(item, question):
                continue
            for ledger in decision["issue_ledger"]:
                if ledger["issue_id"] == item["issue_id"]:
                    before = {key: ledger[key] for key in ("source_id", "exact_quote", "fact_ids")}
                    for field in ("source_id", "exact_quote", "fact_ids"):
                        ledger[field] = item[field]
                    repairs.append({"issue_id": item["issue_id"], "before": before, "after": item})
        invalid = [item["issue_id"] for item in decision["issue_ledger"] if not runner.evidence_valid(item, question)]
    if any(decision[key] != locked[key] for key in ("disposition", "consensus_status", "current_whole_answer_material_errors", "alternative_whole_answer_material_errors", "fallback_answer", "reasoning")):
        raise RuntimeError("repair changed locked decision")
    if decision["disposition"] == "current_wins":
        final, selected = current, "shared_start"
    elif decision["disposition"] == "alternative_wins":
        final, selected = alternative, "direct_revision"
    else:
        final, selected = decision["fallback_answer"].strip(), None
    if not final:
        raise RuntimeError("empty final")
    decision["remaining_invalid_evidence_issue_ids"] = invalid
    (base / "final-decision.json").write_text(json.dumps(decision, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    (base / "cross-examination-final.md").write_text(final)
    runner.append({
        "cell_key": f"{lane_id}:{qid}:complete", "status": "complete", "lane": lane_id, "question_id": qid,
        "objection_admitted": True, "classification": decision, "selected_exact_arm": selected,
        "final_sha256": sha256(final.encode()).hexdigest(), "calls": calls, "field_repairs": repairs,
        "artifact_dir": str(base.relative_to(runner.ROOT)),
        "deviation": "preserved first structurally usable follow-up; unresolved_issue_ids contained one nonmatching descriptive ID",
    })
    print(json.dumps({"status": "complete", "disposition": decision["disposition"], "calls": len(calls), "repairs": len(repairs), "remaining_invalid": invalid}))


if __name__ == "__main__":
    main()
