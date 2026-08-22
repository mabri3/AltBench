"""Freeze the active-casebook S0/S1/S2 mechanism probe."""

from __future__ import annotations

import hashlib
import json
import random
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "active-casebook-v1"
PARENT_DIR = ROOT / "experiments" / "joint-credit-transfer-v1"
PARENT_FREEZE = PARENT_DIR / "freeze-manifest-v1.json"
MANIFEST_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
PREFIX = "active-casebook-v1"
LANES = ("luna", "gemini", "deepseek")
MATTERS = ("JR-01", "JR-02", "JR-03", "JR-04")
CONDITIONS = ("S0", "S1", "S2")
CONTRASTS = (("S1-S0", "S1", "S0"), ("S2-S0", "S2", "S0"), ("S2-S1", "S2", "S1"))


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


def build_schedule() -> dict[str, Any]:
    rng = random.Random(PREFIX)
    matters = list(MATTERS)
    rng.shuffle(matters)
    rotations = [list(CONDITIONS[index:] + CONDITIONS[:index]) for index in range(3)]
    specialist_orders: dict[str, list[str]] = {}
    final_orders: dict[str, list[str]] = {}
    judge_pairs: dict[str, dict[str, str]] = {}
    for lane_index, lane in enumerate(LANES):
        for block_index, matter in enumerate(matters):
            cell = f"{lane}:{matter}:r1"
            specialist_orders[cell] = (
                ["rules", "casebook"]
                if (lane_index + block_index) % 2 == 0
                else ["casebook", "rules"]
            )
            final_orders[cell] = rotations[(lane_index + block_index) % 3]
            for contrast_index, (contrast, numerator, denominator) in enumerate(CONTRASTS):
                numerator_first = (lane_index + block_index + contrast_index) % 2 == 0
                judge_pairs[f"{cell}:{contrast}"] = (
                    {"candidate_a": numerator, "candidate_b": denominator}
                    if numerator_first
                    else {"candidate_a": denominator, "candidate_b": numerator}
                )
    return {
        "blocks": [{"matter_id": matter, "repetition": 1} for matter in matters],
        "specialist_orders": specialist_orders,
        "final_orders": final_orders,
        "judge_pairs": judge_pairs,
    }


def main() -> None:
    if MANIFEST_PATH.exists():
        raise RuntimeError("Active-casebook v1 is already frozen")
    parent = json.loads(PARENT_FREEZE.read_text(encoding="utf-8"))
    if parent.get("version") != "joint-credit-transfer-v1":
        raise RuntimeError("Unexpected parent experiment")

    drafts: dict[str, dict[str, Any]] = {}
    for lane in LANES:
        state = terminal_manifest(PARENT_DIR / f"transfer-manifest-{lane}-v1.jsonl")
        for matter in MATTERS:
            parent_key = f"joint-credit-transfer-v1:{lane}:{matter}:r1:A"
            record = state.get(parent_key)
            if not record or record.get("status") != "answered":
                raise RuntimeError(f"Stored A draft is unavailable: {parent_key}")
            path = ROOT / record["artifact_dir"] / "answer.md"
            digest = sha256_path(path)
            if digest != record.get("answer_sha256"):
                raise RuntimeError(f"Stored A draft hash mismatch: {parent_key}")
            drafts[f"{lane}:{matter}:r1"] = {
                "parent_cell_key": parent_key,
                "artifact_path": str(path.relative_to(ROOT)),
                "sha256": digest,
                "answer_words": len(path.read_text(encoding="utf-8").split()),
                "parent_metrics": record.get("metrics", {}),
            }

    names = (
        "README.md", "test-protocol-v1.md", "rules-view-instructions-v1.md",
        "casebook-view-instructions-v1.md", "auditor-instructions-v1.md",
        "evaluator-source-guard-v1.md", "memo-only-schema-v1.json",
        "freeze_active_casebook_v1.py", "run_active_casebook_v1.py",
        "analyze_active_casebook_v1.py",
    )
    frozen_paths = [EXPERIMENT_DIR / name for name in names] + [
        PARENT_FREEZE,
        PARENT_DIR / "frozen-packet-v1" / "roles-rules-v1.md",
        PARENT_DIR / "frozen-packet-v1" / "roles-casebook-v1.md",
        ROOT / "prompts" / "core.md",
        ROOT / "prompts" / "judge.md",
        ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json",
    ]
    missing = [str(path) for path in frozen_paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"Freeze artifact is missing: {missing}")

    for source in parent["sources"]:
        if sha256_path(ROOT / source["raw_path"]) != source["raw_sha256"]:
            raise RuntimeError(f"Parent raw source changed: {source['id']}")
        if sha256_path(ROOT / source["text_path"]) != source["sha256"]:
            raise RuntimeError(f"Parent source changed: {source['id']}")

    rule_path = PARENT_DIR / "frozen-packet-v1" / "roles-rules-v1.md"
    casebook_path = PARENT_DIR / "frozen-packet-v1" / "roles-casebook-v1.md"
    manifest = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_manifest_sha256": sha256_path(PARENT_FREEZE),
        "models": parent["models"],
        "judge": parent["judge"],
        "sources": parent["sources"],
        "internal_aids": {
            "rules": {
                "id": "T1-rules", "name": "Selected Roles-and-Permissions Rule Summary",
                "path": str(rule_path.relative_to(ROOT)), "sha256": sha256_path(rule_path),
            },
            "casebook": {
                "id": "T2-casebook", "name": "Selected Roles-and-Permissions Casebook",
                "path": str(casebook_path.relative_to(ROOT)), "sha256": sha256_path(casebook_path),
            },
        },
        "matters": parent["matters"],
        "drafts": drafts,
        "conditions": list(CONDITIONS),
        "contrasts": [
            {"id": contrast, "numerator": numerator, "denominator": denominator}
            for contrast, numerator, denominator in CONTRASTS
        ],
        "memo_word_limit": 250,
        "final_word_limit": 500,
        "degeneration_rule": {
            "minimum_normalized_tokens": 200,
            "single_token_fraction": 0.15,
            "consecutive_identical_token_run": 20,
            "five_token_sequence_occurrences": 8,
            "five_token_sequence_token_coverage": 0.15,
        },
        "directional_rule": {
            "main_contrast": "S2-S1",
            "aggregate_strictly_positive": True,
            "accuracy_nonnegative": True,
            "repeated_unique_material_error_blocks_replication": True,
        },
        "schedule": build_schedule(),
        "expected_specialist_calls": 24,
        "expected_final_calls": 36,
        "expected_judge_calls": 36,
        "artifacts": {str(path.relative_to(ROOT)): sha256_path(path) for path in frozen_paths},
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest": str(MANIFEST_PATH.relative_to(ROOT)),
        "drafts": len(drafts), "specialists": 24, "finals": 36, "judges": 36,
    }, indent=2))


if __name__ == "__main__":
    main()
