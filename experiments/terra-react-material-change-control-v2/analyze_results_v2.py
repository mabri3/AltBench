#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
QUESTIONS = {
    "denial-n5": ROOT / "experiments/w1c-denial-n5-adaptive-counterargument-loop-terra-v1/run-v1/judge/attempt-1/judgment-normalized.json",
    "counteroffer-n3": ROOT / "experiments/w1c-counteroffer-n3-adaptive-counterargument-loop-terra-v1/run-v1/judge/attempt-1/judgment-normalized.json",
    "fc18-n2": ROOT / "experiments/fc18-n2-required-controls-react-loop-terra-v1/run-v1/judge/attempt-1/judgment-normalized.json",
}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def latest(path: Path):
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    state = {}
    for row in rows:
        state[row["cell_key"]] = row
    return rows, state


def summarize_profile(profile):
    dims = profile["dimensions"]
    return {
        "aggregate": profile["aggregate"],
        "accuracy": dims["legal_accuracy"]["score"],
        "coverage": dims["material_issue_coverage"]["score"],
        "usefulness": dims["practical_usefulness_actionability"]["score"],
        "support": dims["source_support_traceability"]["score"],
        "communication": dims["communication_quality"]["score"],
        "guard_breaches": [row["id"] for row in profile["critical_guards"] if row["status"] == "breached"],
        "material_errors": list(profile["material_legal_errors"]),
        "material_omissions": list(profile["material_omissions"]),
    }


def main():
    output = {"status": "complete", "questions": {}, "resources": {"candidate_calls": 0, "judge_calls": 0, "candidate_retries": 0, "judge_retries": 0}}
    all_v1 = []
    all_v2 = []
    w1c_v1 = []
    w1c_v2 = []
    for question, v1_path in QUESTIONS.items():
        v1 = read_json(v1_path)
        qdir = HERE / "questions" / question
        v2 = read_json(qdir / "run-v2/judge/attempt-1/judgment-normalized.json")
        candidate_rows, candidate_latest = latest(qdir / "candidate-manifest-v2.jsonl")
        judge_rows, _ = latest(qdir / "judge-manifest-sol-four-way-v2.jsonl")
        cells = {}
        for cell, profile in v2["profiles"].items():
            current = summarize_profile(profile)
            previous = summarize_profile(v1["profiles"][cell])
            final = candidate_latest[f"{cell}:final"]
            current["cycles"] = final["iterations"]
            current["aggregate_delta_v1"] = round(current["aggregate"] - previous["aggregate"], 3)
            current["accuracy_delta_v1"] = round(current["accuracy"] - previous["accuracy"], 3)
            cells[cell] = {"v2": current, "v1": previous}
            all_v1.append(previous["aggregate"])
            all_v2.append(current["aggregate"])
            if question != "fc18-n2":
                w1c_v1.append(previous["aggregate"])
                w1c_v2.append(current["aggregate"])
        complete_calls = sum(row.get("status") == "state_complete" for row in candidate_rows)
        output["resources"]["candidate_calls"] += complete_calls
        output["resources"]["candidate_retries"] += sum(row.get("attempt", 1) > 1 and row.get("status") == "state_complete" for row in candidate_rows)
        output["resources"]["judge_calls"] += sum(row.get("status") == "complete" for row in judge_rows)
        output["resources"]["judge_retries"] += sum(row.get("attempt", 1) > 1 and row.get("status") == "complete" for row in judge_rows)
        output["questions"][question] = {"ranking": v2["ranking"], "winner": v2["overall_winner"], "cells": cells, "candidate_calls": complete_calls}
    output["summary"] = {
        "all_cell_mean_v1": round(sum(all_v1) / len(all_v1), 3),
        "all_cell_mean_v2": round(sum(all_v2) / len(all_v2), 3),
        "all_cell_mean_delta": round(sum(all_v2) / len(all_v2) - sum(all_v1) / len(all_v1), 3),
        "w1c_mean_v1": round(sum(w1c_v1) / len(w1c_v1), 3),
        "w1c_mean_v2": round(sum(w1c_v2) / len(w1c_v2), 3),
        "w1c_mean_delta": round(sum(w1c_v2) / len(w1c_v2) - sum(w1c_v1) / len(w1c_v1), 3),
        "v1_guard_breaches": sum(len(cell["v1"]["guard_breaches"]) for q in output["questions"].values() for cell in q["cells"].values()),
        "v2_guard_breaches": sum(len(cell["v2"]["guard_breaches"]) for q in output["questions"].values() for cell in q["cells"].values()),
        "v1_material_errors": sum(len(cell["v1"]["material_errors"]) for q in output["questions"].values() for cell in q["cells"].values()),
        "v2_material_errors": sum(len(cell["v2"]["material_errors"]) for q in output["questions"].values() for cell in q["cells"].values()),
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(output["summary"], indent=2))
    print(json.dumps(output["resources"], indent=2))


if __name__ == "__main__":
    main()
