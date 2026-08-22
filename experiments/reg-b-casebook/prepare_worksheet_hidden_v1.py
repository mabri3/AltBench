"""Prepare immutable inputs for the worksheet-hidden judge-only replay."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
RUNS_DIR = ROOT / ".altbench" / "runs"
ANALYSIS_PATH = OUT_DIR / "worksheet-markdown-analysis-v1.json"
OUTPUT_PATH = OUT_DIR / "worksheet-hidden-inputs-v1.json"
EXPECTED_ANALYSIS_HASH = (
    "171e9cb0abc23010ed82f8d2621c9022653efce91f9e354a6a0906d540cb02d3"
)
EXPECTED_JUDGE_HASHES = {
    "H2": "8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c",
    "H5": "9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839",
    "H6": "d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb",
}
HEADING = re.compile(r"(?im)^#{0,4}[ \t]*answer to counsel[ \t]*$")


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def unwrap_answer(value: str) -> tuple[str, bool]:
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError:
        return value, False
    if isinstance(parsed, dict) and isinstance(parsed.get("answer"), str):
        return parsed["answer"], True
    return value, False


def hidden_answer(lane: str, value: str) -> tuple[str, str, bool]:
    unwrapped, was_json = unwrap_answer(value)
    if lane == "deepseek":
        if HEADING.search(unwrapped):
            raise RuntimeError("DeepSeek unexpectedly contains an Answer to counsel heading")
        return unwrapped.strip(), "full_answer_no_worksheet", was_json
    matches = list(HEADING.finditer(unwrapped))
    if len(matches) != 1:
        raise RuntimeError(f"{lane} requires one Answer to counsel heading; found {len(matches)}")
    return unwrapped[matches[0].start():].strip(), "answer_to_counsel_and_after", was_json


def source_provenance(snapshot: dict[str, Any]) -> list[dict[str, str]]:
    result = []
    for source in snapshot.get("sources", []):
        result.append({
            "name": str(source["name"]),
            "location": str(source.get("final_url") or source["origin"]),
        })
    return result


def main() -> None:
    actual_analysis_hash = hashlib.sha256(ANALYSIS_PATH.read_bytes()).hexdigest()
    if actual_analysis_hash != EXPECTED_ANALYSIS_HASH:
        raise RuntimeError(f"Analysis hash mismatch: {actual_analysis_hash}")
    analysis = json.loads(ANALYSIS_PATH.read_text(encoding="utf-8"))
    records = analysis["records"]
    index = {
        (row["lane"], row["question"], row["repetition"], row["treatment"]): row
        for row in records
    }
    cells: list[dict[str, Any]] = []
    missing: list[str] = []
    for lane in ("luna", "gemini", "deepseek"):
        for question in ("H2", "H5", "H6"):
            for repetition in (1, 2):
                cell_key = f"{lane}:{question}:r{repetition}"
                control = index.get((lane, question, repetition, "control"))
                worksheet = index.get((lane, question, repetition, "worksheet"))
                if control is None or worksheet is None:
                    missing.append(cell_key)
                    continue
                control_text = Path(control["answer_path"]).read_text(encoding="utf-8").strip()
                worksheet_text = Path(worksheet["answer_path"]).read_text(encoding="utf-8").strip()
                hidden_text, extraction, was_json = hidden_answer(lane, worksheet_text)
                control_dir = RUNS_DIR / control["run_id"]
                snapshot = json.loads((control_dir / "starting-snapshot.json").read_text(encoding="utf-8"))
                worksheet_dir = RUNS_DIR / worksheet["run_id"]
                worksheet_snapshot = json.loads(
                    (worksheet_dir / "starting-snapshot.json").read_text(encoding="utf-8")
                )
                judge_prompt = (control_dir / "prompt-judge.md").read_text(encoding="utf-8")
                worksheet_judge_prompt = (
                    worksheet_dir / "prompt-judge.md"
                ).read_text(encoding="utf-8")
                actual_judge_hash = sha256_text(judge_prompt)
                if actual_judge_hash != EXPECTED_JUDGE_HASHES[question]:
                    raise RuntimeError(f"{cell_key} judge hash mismatch: {actual_judge_hash}")
                if worksheet_snapshot["question"] != snapshot["question"]:
                    raise RuntimeError(f"{cell_key} question mismatch between original arms")
                if source_provenance(worksheet_snapshot) != source_provenance(snapshot):
                    raise RuntimeError(f"{cell_key} source provenance mismatch")
                if worksheet_judge_prompt != judge_prompt:
                    raise RuntimeError(f"{cell_key} judge prompt mismatch")
                cells.append({
                    "cell_key": cell_key,
                    "lane": lane,
                    "question_id": question,
                    "repetition": repetition,
                    "control_run_id": control["run_id"],
                    "worksheet_run_id": worksheet["run_id"],
                    "question": snapshot["question"],
                    "source_provenance": source_provenance(snapshot),
                    "judge_prompt": judge_prompt,
                    "judge_prompt_sha256": actual_judge_hash,
                    "control_answer": control_text,
                    "control_answer_sha256": sha256_text(control_text),
                    "worksheet_full_answer": worksheet_text,
                    "worksheet_full_answer_sha256": sha256_text(worksheet_text),
                    "hidden_answer": hidden_text,
                    "hidden_answer_sha256": sha256_text(hidden_text),
                    "extraction": extraction,
                    "unwrapped_top_level_json": was_json,
                    "worksheet_full_chars": len(worksheet_text),
                    "hidden_chars": len(hidden_text),
                    "worksheet_full_words": len(worksheet_text.split()),
                    "hidden_words": len(hidden_text.split()),
                })
    if len(cells) != 17:
        raise RuntimeError(f"Expected 17 complete pairs; found {len(cells)}")
    if missing != ["deepseek:H6:r2"]:
        raise RuntimeError(f"Unexpected missing cells: {missing}")
    payload = {
        "version": "worksheet-hidden-inputs-v1",
        "source_analysis_sha256": actual_analysis_hash,
        "cell_count": len(cells),
        "missing_pairs": missing,
        "cells": cells,
    }
    OUTPUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(OUTPUT_PATH)
    print(hashlib.sha256(OUTPUT_PATH.read_bytes()).hexdigest())
    for cell in cells:
        print(
            cell["cell_key"], cell["extraction"],
            f"{cell['worksheet_full_words']}->{cell['hidden_words']} words",
            cell["hidden_answer_sha256"],
        )


if __name__ == "__main__":
    main()
