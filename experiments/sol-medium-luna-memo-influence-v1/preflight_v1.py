#!/usr/bin/env python3
from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent


def digest(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


def main() -> None:
    data = json.loads((HERE / "schedule-v1.json").read_text(encoding="utf-8"))["cells"]
    checks = {
        "cell_count": len(data) == 40,
        "group_counts": sum(row["group"] == "disagreement" for row in data) == 20 and sum(row["group"] == "agreement_control" for row in data) == 20,
        "luna_label_balance": sum(row["luna_selected_label"] == "Candidate A" for row in data) == 20 and sum(row["luna_selected_label"] == "Candidate B" for row in data) == 20,
        "condition_order_balance": sum(row["condition_order"][0] == "baseline" for row in data) == 20 and sum(row["condition_order"][0] == "luna_memo" for row in data) == 20,
        "private_items_present": all("PRIVATE REQUIRED ITEMS" in row["judge_prefix"] for row in data),
        "historical_guard_status_recorded": all(isinstance("CRITICAL GUARD" in row["judge_prefix"], bool) for row in data),
        "no_prior_score_leak": all("historical_winner" not in row["judge_prefix"] and "LUNA SELECTOR MEMO" not in row["judge_prefix"] for row in data),
        "source_hashes": all(digest(row["judge_prefix"]) == row["judge_prefix_sha256"] for row in data),
        "answer_hashes": all(digest(entry["answer"]) == entry["answer_sha256"] for row in data for entry in row["labels"].values()),
        "schema_exists": (HERE / "judge-schema-v1.json").is_file(),
    }
    result = {"status": "PASS" if all(checks.values()) else "FAIL", "checks": checks, "cells": len(data), "expected_calls": 80, "schedule_sha256": sha256((HERE / "schedule-v1.json").read_bytes()).hexdigest()}
    (HERE / "preflight-v1.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS": raise SystemExit(1)


if __name__ == "__main__": main()
