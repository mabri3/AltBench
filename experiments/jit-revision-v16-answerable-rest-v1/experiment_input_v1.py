"""Build exact JIT inputs from the frozen clean Wave 1C packets."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
PRIOR = ROOT / "experiments/fcra-wave-1c-isolated-question-guide-v2"
PRIOR_FREEZE = PRIOR / "freeze-manifest-v1.json"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")


def split_sources(packet_path: Path) -> list[dict[str, str]]:
    lines = packet_path.read_text().splitlines()
    family = ""
    segments: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    regulation_index = 0
    for line_number, line in enumerate(lines, 1):
        if line == "# OFFICIAL AUTHORITY — REGULATION B":
            family = "Regulation B"
            continue
        if line == "# OFFICIAL AUTHORITY — FCRA AND REGULATION V":
            family = "FCRA / Regulation V"
            continue
        marker = line.lstrip("# ")
        if marker.startswith("Source: ") or marker.startswith("Authority unit "):
            if current is not None:
                current["end"] = line_number - 1
                segments.append(current)
            if marker.startswith("Source: "):
                regulation_index += 1
                source_id = f"RB{regulation_index}"
                citation = marker.removeprefix("Source: ")
                authority_type = "regulation_and_official_interpretation"
            else:
                label, citation = marker.removeprefix("Authority unit ").split(": ", 1)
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
    return [
        {
            "id": item["id"],
            "law_family": item["law_family"],
            "authority_type": item["authority_type"],
            "citation": item["citation"],
            "locator": f"{packet_path.relative_to(ROOT)}#L{item['start']}-L{item['end']}",
            "text": "\n".join(item["lines"]).strip(),
        }
        for item in segments
    ]


def resolved_inputs() -> dict[str, dict[str, Any]]:
    prior = json.loads(PRIOR_FREEZE.read_text())
    result: dict[str, dict[str, Any]] = {}
    for qid in QUESTIONS:
        question = prior["questions"][qid]
        packet_path = ROOT / prior["packets"][qid]["path"]
        result[qid] = {
            "question_id": qid,
            "question": question["question"],
            "facts": [
                {"id": f"F{index}", "text": fact}
                for index, fact in enumerate(question["facts"], 1)
            ],
            "sources": split_sources(packet_path),
            "source_boundary": (
                f"Use only the supplied {qid} source records. "
                "Do not research or apply outside law."
            ),
        }
    return result
