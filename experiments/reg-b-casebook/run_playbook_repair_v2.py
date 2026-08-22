"""Run one provider lane of the frozen Reg B playbook repair replay."""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
from typing import Any

from run_playbook_full_v1 import (
    AUTHORITY_SOURCES,
    CHECKLISTS,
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


LOCAL_FILES = {
    "matched-rule-summary-v2.md": OUT_DIR / "matched-rule-summary-v2.md",
    "casebook-v2.md": OUT_DIR / "casebook-v2.md",
    "adverse-action-playbook-v1.md": OUT_DIR / "adverse-action-playbook-v1.md",
    "adverse-action-playbook-v2.md": OUT_DIR / "adverse-action-playbook-v2.md",
}

EXPECTED_LOCAL_HASHES = {
    "matched-rule-summary-v2.md":
        "865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e",
    "casebook-v2.md":
        "4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f",
    "adverse-action-playbook-v1.md":
        "4c30defbc68835b7ef9de70f15b35b408f4d3a767f2fd752f93ada79c9a219b2",
    "adverse-action-playbook-v2.md":
        "074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a",
}

TREATMENT_FILES = {
    "R_old": ["matched-rule-summary-v2.md", "adverse-action-playbook-v1.md"],
    "R_repaired": ["matched-rule-summary-v2.md", "adverse-action-playbook-v2.md"],
    "C_old": [
        "matched-rule-summary-v2.md", "casebook-v2.md",
        "adverse-action-playbook-v1.md",
    ],
    "C_repaired": [
        "matched-rule-summary-v2.md", "casebook-v2.md",
        "adverse-action-playbook-v2.md",
    ],
}

# The six main blocks use a fixed Latin-style order. The two H4 blocks reverse
# old and repaired order. This order was frozen before candidate calls.
BLOCK_ORDER = [
    ("H2", 1, ["R_old", "R_repaired", "C_old", "C_repaired"]),
    ("H5", 1, ["R_repaired", "C_old", "C_repaired", "R_old"]),
    ("H6", 1, ["C_old", "C_repaired", "R_old", "R_repaired"]),
    ("H2", 2, ["C_repaired", "R_old", "R_repaired", "C_old"]),
    ("H5", 2, ["R_old", "C_old", "R_repaired", "C_repaired"]),
    ("H6", 2, ["C_repaired", "R_repaired", "C_old", "R_old"]),
]

H4_BLOCK_ORDER = [
    ("H4", 1, ["C_old", "C_repaired"]),
    ("H4", 2, ["C_repaired", "C_old"]),
]


def resolved_judge_prompt(base: str, question_id: str) -> str:
    items = "\n".join(
        f"{number}. {item}"
        for number, item in enumerate(CHECKLISTS[question_id], start=1)
    )
    return (
        f"{base.rstrip()}\n\nFrozen issue checklist for Playbook Repair v2, "
        f"question {question_id}:\n{items}\n\nEvaluate each candidate against "
        "every checklist item. Treat a missing material item as a coverage loss "
        "and any incorrect statement as an accuracy loss. Do not infer content "
        "that the candidate did not state. The checklist is evaluator-only.\n"
    )


def load_local_sources() -> dict[str, str]:
    sources = {name: path.read_text() for name, path in LOCAL_FILES.items()}
    actual = {name: sha256_text(value) for name, value in sources.items()}
    if actual != EXPECTED_LOCAL_HASHES:
        raise RuntimeError(f"Local source hash mismatch: {actual}")
    old_size = len(sources["adverse-action-playbook-v1.md"].encode())
    new_size = len(sources["adverse-action-playbook-v2.md"].encode())
    if new_size > old_size * 0.75:
        raise RuntimeError(f"Repaired playbook is not at least 25% shorter: {new_size}/{old_size}")
    required = [
        "A positive prequalification response can also remain an inquiry",
        "Within 30 days after receiving an incomplete application",
        "actual specific principal\nreason",
        "Do not use the 30-day-after-adverse-action rule",
        "section 1002.7(d)",
        "section 1002.14",
        "do not state or paraphrase",
    ]
    missing = [item for item in required if item not in sources["adverse-action-playbook-v2.md"]]
    if missing:
        raise RuntimeError(f"Repaired playbook anchors missing: {missing}")
    return sources


def sources_for(treatment: str, local_sources: dict[str, str]) -> list[dict[str, str]]:
    sources = copy.deepcopy(AUTHORITY_SOURCES)
    sources.extend(
        {"kind": "local_text", "name": name, "value": local_sources[name]}
        for name in TREATMENT_FILES[treatment]
    )
    return sources


def cells(lane: str) -> list[tuple[str, int, str]]:
    blocks = list(BLOCK_ORDER)
    if lane == "deepseek":
        blocks.extend(H4_BLOCK_ORDER)
    return [
        (question_id, repetition, treatment)
        for question_id, repetition, treatments in blocks
        for treatment in treatments
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=sorted(MODELS))
    args = parser.parse_args()
    lane = args.lane
    model = MODELS[lane]
    lane_cells = cells(lane)
    manifest = OUT_DIR / f"playbook-repair-manifest-{lane}-v2.jsonl"

    bootstrap = request("GET", "/bootstrap")
    prompt_baseline = copy.deepcopy(bootstrap["prompts"])
    actual_prompt_hashes = {
        name: sha256_text(prompt_baseline[name]) for name in EXPECTED_PROMPT_HASHES
    }
    if actual_prompt_hashes != EXPECTED_PROMPT_HASHES:
        raise RuntimeError(f"Prompt baseline hash mismatch: {actual_prompt_hashes}")
    local_sources = load_local_sources()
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
            payload = {
                "question": QUESTIONS[question_id],
                "sources": sources_for(treatment, local_sources),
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
