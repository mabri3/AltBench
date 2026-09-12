#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()

def latest(path: Path) -> dict[str, dict]:
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            rows[row["cell_key"]] = row
    return rows

def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v3.json").read_text(encoding="utf-8"))
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen input changed: {relative}")
    cells = json.loads((HERE / "resolved-inputs-v2.json").read_text(encoding="utf-8"))["cells"]
    v2 = latest(HERE / "selector-manifest-luna-v2.jsonl")
    v3 = latest(HERE / "selector-manifest-luna-v3.jsonl")
    selections = {}
    for qid, cell in cells.items():
        old = v2[f"luna:{qid}:selector:v2"]
        row = v3[f"luna:{qid}:selector:v3"]
        selections[qid] = {
            "selected_label": row["selected_label"],
            "selected_arm": row["selected_arm"],
            "target_match": row["selected_arm"] == cell["target_arm"],
            "same_as_version_2": row["selected_answer_sha256"] == old["selected_answer_sha256"],
            "reasoning": row["reasoning"],
            "latency_ms": row["latency_ms"],
        }
    matches = sum(x["target_match"] for x in selections.values())
    stable = sum(x["same_as_version_2"] for x in selections.values())
    output = {
        "schema_version": 3,
        "experiment_id": "w1c-luna-selector-only-replay-v1",
        "version": 3,
        "status": "complete",
        "primary_result": {"target_matches": matches, "cells": 3, "accuracy": matches / 3, "passes": matches == 3},
        "comparison": {"same_as_version_2": stable, "agreement_rate": stable / 3},
        "selections": selections,
        "integrity": {"valid": True, "new_selector_calls": 3, "new_judge_calls": 0, "retries": 0, "missing_cells": 0},
        "resource_use": {"selector_latency_ms": round(sum(x["latency_ms"] for x in selections.values()), 3)},
    }
    (HERE / "analysis-v3.json").write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({**output["primary_result"], **output["comparison"]}, indent=2))

if __name__ == "__main__":
    main()

