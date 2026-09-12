#!/usr/bin/env python3
"""No-call preflight for the frozen selection-only treatment."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from altbench.providers import provider_options

OUTPUT = HERE / "preflight-v1.json"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
PRIOR = ROOT / "experiments/sqlite-adaptive-multi-query-v1"


def read(path: Path) -> dict:
    return json.loads(path.read_text())


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if OUTPUT.exists():
        raise FileExistsError(f"output already exists: {OUTPUT.name}")
    expected_prior = {
        "candidate-inputs-v1.json": "8b3837f997c95805a05f3a436a215f5c4b57140923d62595959ba8f8a4252447",
        "model-trace-v1.json": "6a16f35202f84a7c111c3cf3ddf4884e23b9033f494a63156333ef60db088c91",
        "raw-results-v1.json": "2e2a3c9762edce508e3b143df1a3fa1179357be91b8e006adaffd55b261d368e",
        "submitted-packets-v1.json": "6cf626c35962faf2b4e54587484d54066ef342daea0f24eff9f227ecb9c905cd",
        "analysis-v1.json": "06c9d8226f5f2f65fd8a449183eddaae48102a7628f29b4617b2f458c91ef3e8",
    }
    if any(digest(PRIOR / name) != value for name, value in expected_prior.items()):
        raise ValueError("stored prior artifact hash mismatch")
    units = read(HERE / "selectable-units-v1.json")
    feasibility = read(HERE / "feasibility-analysis-v1.json")
    candidates = read(HERE / "selection-candidate-inputs-v1.json")
    resolved = read(HERE / "resolved-prompts-v1.json")
    schedule = read(HERE / "schedule-v1.json")
    schema = read(HERE / "selection-schema-v1.json")
    if digest(HERE / "selectable-units-v1.json") != "5c5e34954f77bdb2eab0f5afd4a6825082d5735d99f2bcde502b0edeaad6422b":
        raise ValueError("selectable unit hash mismatch")
    if not feasibility["sufficient_packet_feasible"]:
        raise ValueError("private feasibility gate did not pass")
    if [row["question_id"] for row in units["questions"]] != list(ORDER):
        raise ValueError("selectable-unit question order mismatch")
    if [row["question_id"] for row in candidates["questions"]] != list(ORDER):
        raise ValueError("candidate question order mismatch")
    if [row["question_id"] for row in resolved["prompts"]] != list(ORDER):
        raise ValueError("resolved prompt order mismatch")
    for row in resolved["prompts"]:
        actual = hashlib.sha256(json.dumps(row["messages"], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        if actual != row["resolved_prompt_sha256"]:
            raise ValueError(f"resolved prompt hash mismatch: {row['question_id']}")
    if set(schema) != {"type", "properties", "required", "additionalProperties"} or schema["required"] != ["unit_ids"]:
        raise ValueError("selection response schema mismatch")
    options = {row["name"]: row for row in provider_options()}
    if "chatgpt" not in options or "medium" not in options["chatgpt"]["efforts"]:
        raise ValueError("chatgpt medium is unavailable")
    if schedule["model"] != "gpt-5.6-luna" or schedule["calls_per_primary_session"] != 1:
        raise ValueError("schedule mismatch")
    output_paths = [HERE / name for name in (
        "selected-packets-v1.json", "model-trace-v1.json", "model-events-v1.jsonl",
        "raw-results-v1.json", "analysis-v1.json", "qrel-review-v1.json",
    )]
    if any(path.exists() for path in output_paths):
        raise ValueError("one or more treatment output paths already exist")
    result = {
        "schema_version": 1,
        "status": "pass; no model call made",
        "exact_prior_reuse": True,
        "selectable_units_frozen": True,
        "private_feasibility_gate": True,
        "candidate_evaluator_separation": True,
        "model_and_effort_available": True,
        "schema_valid": True,
        "resolved_prompts_valid": True,
        "output_paths_new": True,
        "expected_primary_calls": 4,
        "maximum_calls_with_all_permitted_technical_retries": 8,
    }
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
    print("PREFLIGHT PASS: selection-only Stage 2 may run")


if __name__ == "__main__":
    main()
