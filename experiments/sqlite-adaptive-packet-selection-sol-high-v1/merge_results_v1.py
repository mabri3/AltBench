#!/usr/bin/env python3
"""Freeze stored B0/A1/L1 and fresh H1 packets before private evaluation."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-adaptive-packet-selection-v1"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")


def main() -> None:
    output = HERE / "raw-results-v1.json"
    if output.exists():
        raise FileExistsError(output)
    old = json.loads((PRIOR / "raw-results-v1.json").read_text())
    h1 = json.loads((HERE / "selected-packets-v1.json").read_text())
    old_cells = {(row["question_id"], row["arm"]): row for row in old["cells"]}
    h1_sessions = {row["question_id"]: row for row in h1["sessions"]}
    cells = []
    for qid in ORDER:
        for arm in ("B0", "A1", "S1"):
            row = dict(old_cells[(qid, arm)])
            row["arm"] = "L1" if arm == "S1" else arm
            cells.append(row)
        session = h1_sessions[qid]
        packet = session.get("packet") or {}
        cells.append({"question_id": qid, "arm": "H1", "status": session["status"], "packet_characters": packet.get("packet_characters", 0), "spans": packet.get("spans", []), "ordered_unit_ids": packet.get("ordered_unit_ids", [])})
    output.write_text(json.dumps({"schema_version": 1, "status": "B0 A1 L1 H1 packets frozen before private evaluation", "cell_count": len(cells), "cells": cells}, indent=2, ensure_ascii=False) + "\n")
    print("MERGE PASS: froze 16 B0/A1/L1/H1 cells")


if __name__ == "__main__":
    main()
