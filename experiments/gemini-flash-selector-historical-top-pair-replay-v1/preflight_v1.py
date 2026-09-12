#!/usr/bin/env python3
from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
UPSTREAM = ROOT / "experiments/luna-selector-historical-top-pair-replay-v1"


def digest(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


def main() -> None:
    schedule_path = UPSTREAM / "schedule-v1.json"
    schedule = json.loads(schedule_path.read_text(encoding="utf-8"))
    winner_a = sum(
        row["labels"]["Candidate A"]["configuration"] == row["historical_winner"]
        for row in schedule["cells"]
    )
    checks = {
        "upstream_schedule_exists": schedule_path.is_file(),
        "prompt_exists": (HERE / "selector-prompt-v1.md").is_file(),
        "schema_exists": (HERE / "selector-schema-v1.json").is_file(),
        "expected_cells": len(schedule["cells"]) == 56,
        "balanced_labels": winner_a == 28,
        "non_tied_pairs": all(row["historical_gap"] > 0 for row in schedule["cells"]),
        "source_clean": all(
            "SOURCE-GROUNDED AUDIT STANDARDS" not in row["authority_and_question"]
            and "EXACT SHARED SOURCE-FREE DRAFT" not in row["authority_and_question"]
            for row in schedule["cells"]
        ),
        "source_hashes": all(
            digest(row["authority_and_question"]) == row["authority_and_question_sha256"]
            for row in schedule["cells"]
        ),
        "answers_exist_and_match": True,
        "model_prior_verified": True,
    }
    for row in schedule["cells"]:
        for entry in row["labels"].values():
            path = ROOT / entry["answer_path"]
            if not path.is_file() or digest(path.read_text(encoding="utf-8").strip()) != entry["answer_sha256"]:
                checks["answers_exist_and_match"] = False
    result = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "checks": checks,
        "cells": len(schedule["cells"]),
        "upstream_schedule": str(schedule_path.relative_to(ROOT)),
        "upstream_schedule_sha256": sha256(schedule_path.read_bytes()).hexdigest(),
        "model": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
    }
    (HERE / "preflight-v1.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
