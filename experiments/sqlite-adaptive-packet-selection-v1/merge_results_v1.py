#!/usr/bin/env python3
"""Freeze stored B0/A1 and new S1 packets before private evaluation."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR_RAW = ROOT / "experiments/sqlite-adaptive-multi-query-v1/raw-results-v1.json"
SELECTED = HERE / "selected-packets-v1.json"
OUTPUT = HERE / "raw-results-v1.json"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")


def read(path: Path) -> dict:
    return json.loads(path.read_text())


def main() -> None:
    if OUTPUT.exists():
        raise FileExistsError(f"output already exists: {OUTPUT.name}")
    prior = read(PRIOR_RAW)
    selected = read(SELECTED)
    prior_cells = {(cell["question_id"], cell["arm"]): cell for cell in prior["cells"]}
    sessions = {session["question_id"]: session for session in selected["sessions"]}
    cells = []
    for qid in ORDER:
        for arm in ("B0", "A1"):
            cells.append(prior_cells[(qid, arm)])
        session = sessions[qid]
        packet = session.get("packet") or {}
        cells.append({
            "question_id": qid,
            "arm": "S1",
            "status": session["status"],
            "packet_characters": packet.get("packet_characters", 0),
            "spans": packet.get("spans", []),
            "ordered_unit_ids": packet.get("ordered_unit_ids", []),
        })
    OUTPUT.write_text(json.dumps({
        "schema_version": 1,
        "status": "B0 A1 S1 packets frozen before private evaluation",
        "cell_count": len(cells),
        "cells": cells,
    }, indent=2, ensure_ascii=False) + "\n")
    print("MERGE PASS: froze 12 B0/A1/S1 cells")


if __name__ == "__main__":
    main()
