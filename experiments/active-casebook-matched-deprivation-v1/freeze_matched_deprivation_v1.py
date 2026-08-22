"""Freeze the matched-deprivation extension of active-casebook-v1."""

from __future__ import annotations

import hashlib
import json
import random
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "active-casebook-matched-deprivation-v1"
PARENT_DIR = ROOT / "experiments" / "active-casebook-v1"
PARENT_FREEZE = PARENT_DIR / "freeze-manifest-v1.json"
PARENT_ANALYSIS = PARENT_DIR / "analysis-v1.json"
MANIFEST_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
PREFIX = "active-casebook-matched-deprivation-v1"
LANES = ("luna", "gemini", "deepseek")
MATTERS = ("JR-01", "JR-02", "JR-03", "JR-04")
CONTRASTS = (("S2-S1p", "S2", "S1p"), ("S1p-S0", "S1p", "S0"))


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_path(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def terminal_manifest(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            state[record["cell_key"]] = record
    return state


def build_schedule(parent: dict[str, Any]) -> dict[str, Any]:
    rng = random.Random(PREFIX)
    judge_pairs: dict[str, dict[str, str]] = {}
    blocks = list(parent["schedule"]["blocks"])
    for lane_index, lane in enumerate(LANES):
        for block_index, block in enumerate(blocks):
            matter = block["matter_id"]
            for contrast_index, (contrast, numerator, denominator) in enumerate(CONTRASTS):
                numerator_first = (lane_index + block_index + contrast_index) % 2 == 0
                judge_pairs[f"{lane}:{matter}:r1:{contrast}"] = (
                    {"candidate_a": numerator, "candidate_b": denominator}
                    if numerator_first
                    else {"candidate_a": denominator, "candidate_b": numerator}
                )
    return {"blocks": blocks, "judge_pairs": judge_pairs}


def main() -> None:
    if MANIFEST_PATH.exists():
        raise RuntimeError("Matched-deprivation v1 is already frozen")
    parent = json.loads(PARENT_FREEZE.read_text(encoding="utf-8"))
    if parent.get("version") != "active-casebook-v1":
        raise RuntimeError("Unexpected parent experiment")

    reused_finals: dict[str, dict[str, Any]] = {}
    for lane in LANES:
        state = terminal_manifest(PARENT_DIR / f"candidate-manifest-{lane}-v1.jsonl")
        for matter in MATTERS:
            for condition in ("S0", "S2"):
                cell = f"active-casebook-v1:{lane}:{matter}:r1:{condition}"
                record = state.get(cell)
                if not record or record.get("status") != "answered":
                    raise RuntimeError(f"Reusable final unavailable: {cell}")
                answer_path = ROOT / record["artifact_dir"] / "answer.md"
                digest = sha256_path(answer_path)
                if digest != record.get("answer_sha256"):
                    raise RuntimeError(f"Reusable final changed: {cell}")
                reused_finals[f"{lane}:{matter}:r1:{condition}"] = {
                    "parent_cell_key": cell,
                    "artifact_path": str(answer_path.relative_to(ROOT)),
                    "sha256": digest,
                    "answer_words": len(answer_path.read_text(encoding="utf-8").split()),
                }

    names = (
        "README.md", "test-protocol-v1.md",
        "rules-summary-only-instructions-v1.md",
        "freeze_matched_deprivation_v1.py",
        "run_matched_deprivation_v1.py",
        "analyze_matched_deprivation_v1.py",
    )
    frozen_paths = [EXPERIMENT_DIR / name for name in names] + [
        PARENT_FREEZE,
        PARENT_ANALYSIS,
        PARENT_DIR / "run_active_casebook_v1.py",
        PARENT_DIR / "auditor-instructions-v1.md",
        PARENT_DIR / "evaluator-source-guard-v1.md",
        PARENT_DIR / "memo-only-schema-v1.json",
        ROOT / "prompts" / "core.md",
        ROOT / "prompts" / "judge.md",
        ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json",
    ]
    missing = [str(path) for path in frozen_paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"Freeze artifact is missing: {missing}")

    manifest = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_manifest_sha256": sha256_path(PARENT_FREEZE),
        "parent_analysis_sha256": sha256_path(PARENT_ANALYSIS),
        "models": parent["models"],
        "judge": parent["judge"],
        "sources": parent["sources"],
        "internal_aids": parent["internal_aids"],
        "matters": parent["matters"],
        "drafts": parent["drafts"],
        "reused_finals": reused_finals,
        "conditions": ["S0", "S1p", "S2"],
        "contrasts": [
            {"id": contrast, "numerator": numerator, "denominator": denominator}
            for contrast, numerator, denominator in CONTRASTS
        ],
        "memo_word_limit": parent["memo_word_limit"],
        "final_word_limit": parent["final_word_limit"],
        "degeneration_rule": parent["degeneration_rule"],
        "boundary_sensitivity_exclusions": [
            "gemini:JR-02:r1", "deepseek:JR-02:r1", "deepseek:JR-03:r1"
        ],
        "schedule": build_schedule(parent),
        "expected_specialist_calls": 12,
        "expected_final_calls": 12,
        "expected_judge_calls": 24,
        "artifacts": {
            str(path.relative_to(ROOT)): sha256_path(path) for path in frozen_paths
        },
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest": str(MANIFEST_PATH.relative_to(ROOT)),
        "reused_finals": len(reused_finals),
        "specialists": 12, "finals": 12, "judges": 24,
    }, indent=2))


if __name__ == "__main__":
    main()

