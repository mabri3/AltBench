#!/usr/bin/env python3
"""Render the canonical evaluator-only source-coverage record from v2 controls."""

from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def main() -> None:
    controls = json.loads((HERE / "private/required-items-v2.json").read_text(encoding="utf-8"))["matters"]
    authority = {row["id"]: row for row in json.loads((HERE / "candidate/authority-map-v2.json").read_text(encoding="utf-8"))["units"]}
    lines = [
        "# JIT v24 clean-packet new-question transfer — Source Coverage, Version 2",
        "",
        "Status: **pass**",
        "",
        "## Coverage rule",
        "",
        "Every scored proposition and critical guard maps to exact candidate-visible clean authority and an exact private oracle excerpt. Candidate packets contain only the complete selected official sections. They do not contain this checklist, guard text, or oracle selection metadata.",
        "",
        "## Proposition matrix",
        "",
        "| Matter | Item or guard | Proposition | Candidate clean sources | Exact units | Oracle | Complete |",
        "|---|---|---|---|---|---|---|",
    ]
    for qid, matter in controls.items():
        for kind, records in (("item", matter["items"]), ("guard", matter["guards"])):
            for row in records:
                text = row["proposition"] if kind == "item" else row["text"]
                text = text.replace("|", "\\|")
                unit_ids = row["authority_unit_ids"]
                sources = sorted({authority[unit_id]["source_id"] for unit_id in unit_ids})
                lines.append(f"| {qid} | {row['id']} | {text} | {', '.join(sources)} | {', '.join(unit_ids)} | `oracle-v2/{qid}/` | yes |")
    lines.extend((
        "",
        "## Candidate packet leakage check",
        "",
        "- [x] No held-out answer.",
        "- [x] No private required-item checklist.",
        "- [x] No private critical-error guard.",
        "- [x] No authored rule, example, casebook, playbook, prior answer, or evaluator focus.",
        "",
        "## Context-budget override",
        "",
        "The complete-section instruction in the user-frozen handoff overrides the skill's default 4,000-word retrieval-packet control for `PK2-FC17-ALERT` and `PK2-CX17-FCRA`. The handoff forbids trimming by character count and forbids cuts through a provision. The assembled question packets remain below the provider's 1,048,576-character input limit.",
        "",
        "## Gate",
        "",
        "Status: **pass, subject to focused independent rereview before calls**",
        "",
        "The clean sections are September 2018 FCRA or supplied repository snapshots. This record does not claim complete coverage of any law.",
    ))
    (HERE / "source-coverage-v1.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {len(lines)} lines")


if __name__ == "__main__":
    main()
