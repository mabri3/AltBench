"""Analyze completed Polaris raw answers and absolute judgments."""

from __future__ import annotations

import json
from pathlib import Path
from statistics import mean
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def latest(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                state[item["cell_key"]] = item
    return state


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    candidates = latest(HERE / "candidate-manifest-v1.jsonl")
    judgments = latest(HERE / "judge-manifest-v1.jsonl")
    rows = []
    for matter in frozen["matter_order"]:
        candidate = candidates.get(f"polaris-raw-regb-v1:{matter}:P0", {})
        judgment = judgments.get(f"polaris-raw-regb-v1:{matter}:judge:P0", {})
        if candidate.get("status") == "answered" and judgment.get("status") == "complete":
            rows.append({"matter": matter, "answer_words": candidate["answer_words"], **judgment["profile"]})
    dims = tuple(next(iter(rows))["dimensions"]) if rows else ()
    profile = {name: round(mean(row["dimensions"][name]["score"] for row in rows), 3) for name in dims}
    analysis = {
        "schema_version": 1,
        "experiment_id": "polaris-raw-regb-v1",
        "status": "complete" if len(rows) == 20 else "incomplete",
        "integrity": {"expected": 20, "scored": len(rows), "valid": len(rows) == 20},
        "quality_selection": {
            "target_population": "20 frozen Regulation B matters; Polaris raw, one sample each",
            "absolute_rankings": [{"condition": "P0", "aggregate": round(mean(row["aggregate"] for row in rows), 3)}] if rows else [],
            "dimension_profiles": [{"condition": "P0", **profile}] if rows else [],
            "observed_leader": "P0" if rows else None,
            "consistent_leader": None,
        },
        "by_matter": rows,
        "resource_use": {
            "candidate_calls_completed": sum(1 for x in candidates.values() if x.get("status") == "answered"),
            "judge_calls_completed": sum(1 for x in judgments.values() if x.get("status") == "complete"),
            "mean_answer_words": round(mean(row["answer_words"] for row in rows), 3) if rows else None,
        },
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(analysis, indent=2))


if __name__ == "__main__":
    main()

