#!/usr/bin/env python3
"""Prepare complete qrel-blind selection inputs and resolved prompts."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-adaptive-multi-query-v1"
UNITS = HERE / "selectable-units-v1.json"
RAW = PRIOR / "raw-results-v1.json"
PROMPT = HERE / "selection-prompt-v1.md"
CANDIDATE_OUTPUT = HERE / "selection-candidate-inputs-v1.json"
RESOLVED_OUTPUT = HERE / "resolved-prompts-v1.json"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")


def read(path: Path) -> dict:
    return json.loads(path.read_text())


def digest_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def digest_text(value: str) -> str:
    return digest_bytes(value.encode("utf-8"))


def packet_block(label: str, cell: dict) -> str:
    rows = [f"{label} ({cell['packet_characters']} source characters):"]
    for index, span in enumerate(cell["spans"], 1):
        rows.append(
            f"\n[{label}-{index}] source={span['source_id']} start={span['start']} end={span['end']} hash={span['text_sha256']}\n{span['text']}"
        )
    return "\n".join(rows)


def units_block(units: list[dict]) -> str:
    rows = []
    for unit in units:
        rows.append(
            f"[{unit['unit_id']}] source={unit['source_id']} start={unit['start']} end={unit['end']} characters={unit['characters']} hash={unit['text_sha256']}\n{unit['text']}"
        )
    return "\n\n".join(rows)


def main() -> None:
    for path in (CANDIDATE_OUTPUT, RESOLVED_OUTPUT):
        if path.exists():
            raise FileExistsError(f"output already exists: {path.name}")
    unit_data = read(UNITS)
    raw = read(RAW)
    prompt = PROMPT.read_text().strip()
    units_by_qid = {row["question_id"]: row for row in unit_data["questions"]}
    cells = {(cell["question_id"], cell["arm"]): cell for cell in raw["cells"]}
    questions = []
    resolved = []
    for qid in ORDER:
        unit_row = units_by_qid[qid]
        b0 = cells[(qid, "B0")]
        a1 = cells[(qid, "A1")]
        item = {
            "question_id": qid,
            "question": unit_row["question"],
            "baseline_packet": b0,
            "adaptive_packet": a1,
            "selectable_units": unit_row["units"],
        }
        questions.append(item)
        user = (
            f"QUESTION\n{item['question']}\n\n"
            f"{packet_block('BASELINE B0', b0)}\n\n"
            f"{packet_block('ADAPTIVE A1', a1)}\n\n"
            f"SELECTABLE UNITS\n{units_block(item['selectable_units'])}\n\n"
            "Select the packet now. Use only selectable-unit IDs and return only the required JSON object."
        )
        messages = [{"role": "system", "content": prompt}, {"role": "user", "content": user}]
        resolved.append({
            "question_id": qid,
            "messages": messages,
            "resolved_prompt_sha256": digest_text(json.dumps(messages, sort_keys=True, ensure_ascii=False)),
            "resolved_prompt_characters": sum(len(message["content"]) for message in messages),
        })
    CANDIDATE_OUTPUT.write_text(json.dumps({
        "schema_version": 1,
        "status": "frozen qrel-blind candidate inputs",
        "selectable_units_sha256": digest_bytes(UNITS.read_bytes()),
        "stored_raw_results_sha256": digest_bytes(RAW.read_bytes()),
        "questions": questions,
    }, indent=2, ensure_ascii=False) + "\n")
    RESOLVED_OUTPUT.write_text(json.dumps({
        "schema_version": 1,
        "status": "frozen complete resolved prompts",
        "selection_prompt_sha256": digest_bytes(PROMPT.read_bytes()),
        "prompts": resolved,
    }, indent=2, ensure_ascii=False) + "\n")
    print("SELECTION INPUT PREP PASS:", ", ".join(f"{row['question_id']}={row['resolved_prompt_characters']}" for row in resolved))


if __name__ == "__main__":
    main()
