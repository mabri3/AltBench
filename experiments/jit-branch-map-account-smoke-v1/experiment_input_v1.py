"""Build the exact account branch-map input from the frozen clean packet."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
PRIOR = ROOT / "experiments/fcra-wave-1c-isolated-question-guide-v2"
PACKET = PRIOR / "packets/W1C-ACCOUNT.md"
PRIOR_FREEZE = PRIOR / "freeze-manifest-v1.json"


def split_sources(text: str) -> list[dict[str, str]]:
    lines = text.splitlines()
    family = ""
    segments: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    reg_index = 0
    for line_number, line in enumerate(lines, 1):
        if line == "# OFFICIAL AUTHORITY — REGULATION B":
            family = "Regulation B"
            continue
        if line == "# OFFICIAL AUTHORITY — FCRA AND REGULATION V":
            family = "FCRA / Regulation V"
            continue
        if line.startswith("Source: ") or line.startswith("Authority unit "):
            if current is not None:
                current["end"] = line_number - 1
                segments.append(current)
            if line.startswith("Source: "):
                reg_index += 1
                source_id = f"RB{reg_index}"
                citation = line.removeprefix("Source: ")
                authority_type = "regulation_and_official_interpretation"
            else:
                label, citation = line.removeprefix("Authority unit ").split(": ", 1)
                source_id = label
                authority_type = "regulation" if citation.startswith("12 C.F.R.") else "statute"
            current = {
                "id": source_id,
                "law_family": family,
                "authority_type": authority_type,
                "citation": citation,
                "start": line_number,
                "lines": [line],
            }
        elif current is not None:
            current["lines"].append(line)
    if current is not None:
        current["end"] = len(lines)
        segments.append(current)
    result: list[dict[str, str]] = []
    for item in segments:
        result.append({
            "id": item["id"],
            "law_family": item["law_family"],
            "authority_type": item["authority_type"],
            "citation": item["citation"],
            "locator": f"{PACKET.relative_to(ROOT)}#L{item['start']}-L{item['end']}",
            "text": "\n".join(item["lines"]).strip(),
        })
    return result


def resolved_input() -> dict[str, Any]:
    prior = json.loads(PRIOR_FREEZE.read_text())
    question = prior["questions"]["W1C-ACCOUNT"]
    return {
        "question_id": "W1C-ACCOUNT",
        "question": question["question"],
        "facts": [
            {"id": f"F{index}", "text": fact}
            for index, fact in enumerate(question["facts"], 1)
        ],
        "sources": split_sources(PACKET.read_text()),
        "source_boundary": "Use only the supplied W1C-ACCOUNT source records. Do not research or apply outside law.",
    }
