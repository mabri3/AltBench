#!/usr/bin/env python3
from __future__ import annotations

import json
from collections import defaultdict
from math import sqrt
from statistics import mean
from pathlib import Path

HERE = Path(__file__).resolve().parent


def wilson(successes: int, total: int) -> list[float]:
    if not total:
        return [0.0, 0.0]
    z = 1.96
    p = successes / total
    den = 1 + z * z / total
    ctr = (p + z * z / (2 * total)) / den
    rad = z * sqrt((p * (1 - p) + z * z / (4 * total)) / total) / den
    return [round(ctr - rad, 4), round(ctr + rad, 4)]


def summarize(rows: list[dict]) -> dict:
    correct = sum(row["correct"] for row in rows)
    return {
        "n": len(rows),
        "correct": correct,
        "incorrect": len(rows) - correct,
        "accuracy": round(correct / len(rows), 4),
        "wilson_95": wilson(correct, len(rows)),
        "historical_best_mean": round(mean(row["historical_winner_aggregate"] for row in rows), 3),
        "selected_mean": round(mean(row["selected_aggregate"] for row in rows), 3),
        "mean_regret": round(mean(row["regret"] for row in rows), 3),
        "total_regret": round(sum(row["regret"] for row in rows), 3),
    }


def main() -> None:
    schedule = json.loads((HERE / "schedule-v1.json").read_text(encoding="utf-8"))["cells"]
    selections = {row["cell_id"]: row for row in json.loads((HERE / "selector-results-v1.json").read_text(encoding="utf-8"))}
    rows = []
    for cell in schedule:
        result = selections[cell["cell_id"]]
        selected = cell["historical_winner_aggregate"] if result["correct"] else cell["historical_challenger_aggregate"]
        rows.append({
            "cell_id": cell["cell_id"], "experiment": cell["experiment"], "lane": cell["lane"], "repeat": cell["repeat"],
            "winner_label": next(label for label, entry in cell["labels"].items() if entry["configuration"] == cell["historical_winner"]),
            "historical_winner": cell["historical_winner"], "historical_challenger": cell["historical_challenger"],
            "historical_winner_aggregate": cell["historical_winner_aggregate"], "historical_challenger_aggregate": cell["historical_challenger_aggregate"],
            "gap": cell["historical_gap"], "selected": result["selected_configuration"], "selected_label": result["selected_label"],
            "correct": result["correct"], "selected_aggregate": selected, "regret": round(cell["historical_winner_aggregate"] - selected, 3),
            "reasoning": result["reasoning"], "latency_ms": result["latency_ms"],
        })
    if len(rows) != 56 or len(selections) != len(rows):
        raise RuntimeError("missing or unexpected selector result")
    by_experiment, by_lane, by_position, by_gap = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    for row in rows:
        by_experiment[row["experiment"]].append(row)
        by_lane[row["lane"]].append(row)
        by_position[row["winner_label"]].append(row)
        band = "≤0.25" if row["gap"] <= .25 else "0.25–0.5" if row["gap"] <= .5 else "0.5–1.0" if row["gap"] <= 1 else ">1.0"
        by_gap[band].append(row)
    output = {
        "schema_version": 1,
        "integrity": {"expected_calls": 56, "completed_calls": len(rows), "failures": 0, "retries": 0, "winner_label_balance": {"Candidate A": len(by_position["Candidate A"]), "Candidate B": len(by_position["Candidate B"])}},
        "overall": summarize(rows),
        "by_experiment": {key: summarize(value) for key, value in sorted(by_experiment.items())},
        "by_lane": {key: summarize(value) for key, value in sorted(by_lane.items())},
        "by_winner_label": {key: summarize(value) for key, value in sorted(by_position.items())},
        "by_historical_gap": {key: summarize(value) for key, value in by_gap.items()},
        "largest_selection_losses": sorted((row for row in rows if not row["correct"]), key=lambda row: -row["regret"])[:10],
        "rows": rows,
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output["overall"], indent=2))


if __name__ == "__main__":
    main()
