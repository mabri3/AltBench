"""Analyze paired combined-VALL and isolated-path judgments."""

from __future__ import annotations

from collections import defaultdict
import json
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
LANES = ("luna", "gemini")
CONDITIONS = ("combined_vall", "isolated_paths")


def latest(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        item = json.loads(line)
        result[item["cell_key"]] = item
    return result


def main() -> None:
    cells = []
    aggregates: dict[str, list[float]] = defaultdict(list)
    dimensions: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    item_counts: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    guard_counts: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    preferences: dict[str, int] = defaultdict(int)
    for lane in LANES:
        for record in latest(HERE / f"judge-manifest-{lane}-v1.jsonl").values():
            if record.get("status") != "complete":
                continue
            preference = record["preference"]
            preferences[f"{lane}:{preference}"] += 1
            for condition in CONDITIONS:
                profile = record["profiles"][condition]
                key = f"{lane}:{condition}"
                aggregates[key].append(profile["aggregate"])
                for name, value in profile["dimensions"].items():
                    dimensions[key][name].append(value["score"])
                for item in profile["required_items"]:
                    item_counts[key][item["status"]] += 1
                for guard in profile["critical_guards"]:
                    guard_counts[key][guard["status"]] += 1
            cells.append({"lane": lane, "question": record["question_id"], "preference": preference, "combined_vall": record["profiles"]["combined_vall"]["aggregate"], "isolated_paths": record["profiles"]["isolated_paths"]["aggregate"], "delta": round(record["profiles"]["isolated_paths"]["aggregate"] - record["profiles"]["combined_vall"]["aggregate"], 3)})
    summary = {}
    for key, values in aggregates.items():
        summary[key] = {
            "mean_aggregate": round(sum(values) / len(values), 3),
            "dimensions": {name: round(sum(scores) / len(scores), 3) for name, scores in dimensions[key].items()},
            "required_items": dict(item_counts[key]),
            "guards": dict(guard_counts[key]),
        }
    result = {"schema_version": 1, "cells": cells, "summary": summary, "preferences": dict(preferences)}
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
