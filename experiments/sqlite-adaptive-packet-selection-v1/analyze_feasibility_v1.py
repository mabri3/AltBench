#!/usr/bin/env python3
"""Privately test exact packet feasibility after selectable units are frozen."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
UNITS = HERE / "selectable-units-v1.json"
QRELS = ROOT / "experiments/sqlite-law-level-retrieval-v1/private/qrels-v1.json"
PRIOR_ANALYSIS = ROOT / "experiments/sqlite-adaptive-multi-query-v1/analysis-v1.json"
OUTPUT = HERE / "feasibility-analysis-v1.json"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
STAGED = "RB-02:RB-STAGED-SYSTEM"
BUDGET = 8000
THRESHOLD = 0.8


def read(path: Path) -> dict:
    return json.loads(path.read_text())


def overlap(unit: dict, qrel: dict) -> int:
    if unit["source_id"] != qrel["source_id"]:
        return 0
    return max(0, min(unit["end"], qrel["end"]) - max(unit["start"], qrel["start"]))


def coverage(units: list[dict], qrel: dict) -> float:
    return sum(overlap(unit, qrel) for unit in units) / (qrel["end"] - qrel["start"])


def recovered_ids(units: list[dict], qrels: list[dict]) -> list[str]:
    return [qrel["id"] for qrel in qrels if coverage(units, qrel) >= THRESHOLD]


def better(candidate: dict, current: dict | None) -> bool:
    if current is None:
        return True
    left = (candidate["recovered_count"], -candidate["packet_characters"])
    right = (current["recovered_count"], -current["packet_characters"])
    if left != right:
        return left > right
    return tuple(candidate["unit_ids"]) < tuple(current["unit_ids"])


def exact_search(all_units: list[dict], qrels: list[dict], required: set[str] | None = None) -> dict | None:
    relevant = [unit for unit in all_units if any(overlap(unit, qrel) for qrel in qrels)]
    if len(relevant) > 24:
        raise ValueError("exact subset enumeration bound exceeded")
    best = None
    for mask in range(1 << len(relevant)):
        chosen = [relevant[index] for index in range(len(relevant)) if mask & (1 << index)]
        characters = sum(unit["characters"] for unit in chosen)
        if characters > BUDGET:
            continue
        recovered = recovered_ids(chosen, qrels)
        if required is not None and not required.issubset(recovered):
            continue
        candidate = {
            "unit_ids": [unit["unit_id"] for unit in chosen],
            "packet_characters": characters,
            "recovered_qrel_ids": recovered,
            "recovered_count": len(recovered),
            "recall": round(len(recovered) / len(qrels), 6),
        }
        if better(candidate, best):
            best = candidate
    return best


def main() -> None:
    if OUTPUT.exists():
        raise FileExistsError(f"output already exists: {OUTPUT.name}")
    units_data = read(UNITS)
    qrels = read(QRELS)["questions"]
    prior = read(PRIOR_ANALYSIS)
    prior_cells = {(cell["question_id"], cell["arm"]): cell for cell in prior["cells"]}
    units_by_question = {row["question_id"]: row for row in units_data["questions"]}
    rows = []
    for qid in ORDER:
        all_units = units_by_question[qid]["units"]
        qs = qrels[qid]
        required = set()
        for arm in ("B0", "A1"):
            required.update(row["qrel_id"] for row in prior_cells[(qid, arm)]["qrels"] if row["recovered"])
        if qid == "RB-02":
            required.add(STAGED)
        best = exact_search(all_units, qs)
        adequate = exact_search(all_units, qs, required)
        a1_recall = prior_cells[(qid, "A1")]["recall"]
        question_feasible = bool(
            adequate
            and adequate["recall"] >= a1_recall
            and required.issubset(adequate["recovered_qrel_ids"])
            and (qid != "RB-02" or STAGED in adequate["recovered_qrel_ids"])
        )
        rows.append({
            "question_id": qid,
            "selectable_unit_count": len(all_units),
            "qrel_relevant_unit_count": sum(any(overlap(unit, qrel) for qrel in qs) for unit in all_units),
            "required_qrel_ids": sorted(required),
            "stored_a1_recall": a1_recall,
            "best_possible_packet": best,
            "adequate_packet": adequate,
            "adequate_packet_feasible": question_feasible,
        })
    feasible = all(row["adequate_packet_feasible"] for row in rows)
    output = {
        "schema_version": 1,
        "status": "complete private feasibility analysis",
        "private_evaluator_artifact": True,
        "budget_characters": BUDGET,
        "coverage_threshold": THRESHOLD,
        "adequacy_rule": "conservatively preserve every exact qrel recovered by stored B0 or A1, explicitly preserve RB-02:RB-STAGED-SYSTEM, and equal or exceed stored A1 recall",
        "exact_method": "enumerate every subset of qrel-overlapping frozen units; maximize recovered qrel count, then minimize packet characters",
        "sufficient_packet_feasible": feasible,
        "questions": rows,
    }
    OUTPUT.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print("FEASIBILITY", "PASS" if feasible else "STOP", ", ".join(
        f"{row['question_id']}={row['adequate_packet']['recall'] if row['adequate_packet'] else 'none'}"
        for row in rows
    ))


if __name__ == "__main__":
    main()
