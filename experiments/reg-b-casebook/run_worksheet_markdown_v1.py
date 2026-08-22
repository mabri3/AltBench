"""Run one provider lane of the frozen Markdown worksheet experiment."""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
from typing import Any

from run_playbook_full_v1 import (
    EXPECTED_PROMPT_HASHES,
    MODELS,
    OUT_DIR,
    QUESTIONS,
    TEMP_HARNESS,
    append_manifest,
    manifest_state,
    request,
    sha256_text,
    wait_for_run,
)
from run_playbook_repair_v2 import (
    load_local_sources,
    resolved_judge_prompt,
    sources_for,
)


WORKSHEET_PATH = OUT_DIR / "analysis-worksheet-markdown-v1.md"
EXPECTED_WORKSHEET_HASH = (
    "2bdd4eb15360e8d495f24ae6d0dfe9ec42b21fe9c204c1f36ba209b1fe130090"
)
EXPECTED_WORKSHEET_CORE_HASH = (
    "1caa2497e9628e1a55ca1e78c19cd5d57c1f5f1f70154b06f233ed91292318a3"
)

BLOCK_ORDER = [
    ("H2", 1, ["control", "worksheet"]),
    ("H5", 1, ["worksheet", "control"]),
    ("H6", 1, ["control", "worksheet"]),
    ("H2", 2, ["worksheet", "control"]),
    ("H5", 2, ["control", "worksheet"]),
    ("H6", 2, ["worksheet", "control"]),
]


def load_worksheet() -> str:
    worksheet = WORKSHEET_PATH.read_text()
    actual = sha256_text(worksheet)
    if actual != EXPECTED_WORKSHEET_HASH:
        raise RuntimeError(f"Worksheet hash mismatch: {actual}")
    forbidden = ["H2", "H5", "H6", "1002.", "$12", "$17", "$23", "$28", "$36"]
    found = [item for item in forbidden if item in worksheet]
    if found:
        raise RuntimeError(f"Worksheet contains held-out content: {found}")
    required = [
        "## Required analysis worksheet",
        "### Matter classification",
        "### Boundary check",
        "### Timing table",
        "### Source-status table",
        "### Independent duties and branches",
        "### Consistency check",
        "## Answer to counsel",
    ]
    missing = [item for item in required if item not in worksheet]
    if missing:
        raise RuntimeError(f"Worksheet headings missing: {missing}")
    return worksheet


def worksheet_core(base: str, worksheet: str) -> str:
    resolved = f"{base.rstrip()}\n\n---\n\n{worksheet}"
    actual = sha256_text(resolved)
    if actual != EXPECTED_WORKSHEET_CORE_HASH:
        raise RuntimeError(f"Resolved worksheet core hash mismatch: {actual}")
    return resolved


def cells() -> list[tuple[str, int, str]]:
    return [
        (question_id, repetition, treatment)
        for question_id, repetition, treatments in BLOCK_ORDER
        for treatment in treatments
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=sorted(MODELS))
    args = parser.parse_args()
    lane = args.lane
    model = MODELS[lane]
    lane_cells = cells()
    manifest = OUT_DIR / f"worksheet-markdown-manifest-{lane}-v1.jsonl"

    bootstrap = request("GET", "/bootstrap")
    prompt_baseline = copy.deepcopy(bootstrap["prompts"])
    actual_prompt_hashes = {
        name: sha256_text(prompt_baseline[name]) for name in EXPECTED_PROMPT_HASHES
    }
    if actual_prompt_hashes != EXPECTED_PROMPT_HASHES:
        raise RuntimeError(f"Prompt baseline hash mismatch: {actual_prompt_hashes}")
    local_sources = load_local_sources()
    worksheet = load_worksheet()
    resolved_core = worksheet_core(prompt_baseline["core"], worksheet)
    prior = manifest_state(manifest)

    for index, (question_id, repetition, treatment) in enumerate(lane_cells, start=1):
        cell_key = f"{lane}:{question_id}:r{repetition}:{treatment}"
        old = prior.get(cell_key)
        if old and old["status"] in {"complete", "no_answer", "evaluation_error"}:
            print(
                f"SKIP {index:02d}/{len(lane_cells)} {cell_key} {old.get('run_id')}",
                flush=True,
            )
            continue

        if old and old["status"] == "started":
            run_id = old["run_id"]
            print(f"RESUME {index:02d}/{len(lane_cells)} {cell_key} {run_id}", flush=True)
        else:
            prompts = copy.deepcopy(prompt_baseline)
            prompts["harness"] = TEMP_HARNESS
            prompts["judge"] = resolved_judge_prompt(prompt_baseline["judge"], question_id)
            if treatment == "worksheet":
                prompts["core"] = resolved_core
            payload = {
                "question": QUESTIONS[question_id],
                "sources": sources_for("C_repaired", local_sources),
                "model": model,
                "prompts": prompts,
                "prompt_baseline": prompt_baseline,
            }
            started = request("POST", "/runs", payload)
            run_id = started["run_id"]
            append_manifest(manifest, {
                "cell_key": cell_key,
                "status": "started",
                "lane": lane,
                "question": question_id,
                "repetition": repetition,
                "treatment": treatment,
                "run_id": run_id,
            })
            print(f"START {index:02d}/{len(lane_cells)} {cell_key} {run_id}", flush=True)

        answered = wait_for_run(run_id, evaluated=False)
        raw_status = (answered.get("raw") or {}).get("status")
        staged_status = (answered.get("staged") or {}).get("status")
        evaluation_status = (answered.get("evaluation") or {}).get("status")
        if evaluation_status not in {"complete", "error"} and (
            raw_status == "answered" or staged_status == "answered"
        ):
            request("POST", f"/runs/{run_id}/evaluate", {})
            answered = wait_for_run(run_id, evaluated=True)
            evaluation_status = (answered.get("evaluation") or {}).get("status")

        if raw_status != "answered":
            status = "no_answer"
        elif evaluation_status != "complete":
            status = "evaluation_error"
        else:
            status = "complete"
        raw_result = ((answered.get("evaluation") or {}).get("raw") or {})
        record: dict[str, Any] = {
            "cell_key": cell_key,
            "status": status,
            "lane": lane,
            "question": question_id,
            "repetition": repetition,
            "treatment": treatment,
            "run_id": run_id,
            "raw_status": raw_status,
            "staged_status": staged_status,
            "evaluation_status": evaluation_status,
            "aggregate": raw_result.get("aggregate"),
            "dimensions": raw_result.get("dimensions"),
        }
        append_manifest(manifest, record)
        prior[cell_key] = record
        print("DONE " + json.dumps(record, sort_keys=True), flush=True)

    final = manifest_state(manifest)
    complete = sum(record["status"] == "complete" for record in final.values())
    print(
        f"LANE_COMPLETE lane={lane} complete={complete}/{len(lane_cells)} "
        f"manifest={manifest}",
        flush=True,
    )


if __name__ == "__main__":
    main()
