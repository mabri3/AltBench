"""Freeze the C2-versus-E audit mechanism experiment."""

from __future__ import annotations

import hashlib
import json
import random
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "audit-vs-revision-v1"
PARENT_DIR = ROOT / "experiments" / "joint-credit-transfer-v1"
PARENT_FREEZE = PARENT_DIR / "freeze-manifest-v1.json"
MANIFEST_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
PREFIX = "audit-vs-revision-v1"
LANES = ("luna", "gemini", "deepseek")
MATTERS = ("JR-01", "JR-02", "JR-03", "JR-04")
CONDITIONS = ("C2", "E")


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
    blocks = [(matter, repetition) for matter in MATTERS for repetition in (1, 2)]
    rng.shuffle(blocks)
    candidate_orders: dict[str, list[str]] = {}
    judge_pairs: dict[str, dict[str, str]] = {}
    for lane_index, lane in enumerate(LANES):
        for block_index, (matter, repetition) in enumerate(blocks):
            key = f"{lane}:{matter}:r{repetition}"
            c2_first = (block_index + lane_index) % 2 == 0
            candidate_orders[key] = ["C2", "E"] if c2_first else ["E", "C2"]
            judge_pairs[key] = (
                {"candidate_a": "C2", "candidate_b": "E"}
                if c2_first
                else {"candidate_a": "E", "candidate_b": "C2"}
            )
    return {
        "blocks": [
            {"matter_id": matter, "repetition": repetition}
            for matter, repetition in blocks
        ],
        "candidate_orders": candidate_orders,
        "judge_pairs": judge_pairs,
    }


def main() -> None:
    if MANIFEST_PATH.exists():
        raise RuntimeError("Audit-versus-revision v1 is already frozen")
    parent = json.loads(PARENT_FREEZE.read_text(encoding="utf-8"))
    if parent.get("version") != "joint-credit-transfer-v1":
        raise RuntimeError("Unexpected parent experiment")

    drafts: dict[str, dict[str, Any]] = {}
    for lane in LANES:
        state = terminal_manifest(PARENT_DIR / f"transfer-manifest-{lane}-v1.jsonl")
        for matter in MATTERS:
            for repetition in (1, 2):
                parent_key = f"joint-credit-transfer-v1:{lane}:{matter}:r{repetition}:A"
                record = state.get(parent_key)
                if not record or record.get("status") != "answered":
                    raise RuntimeError(f"Stored A draft is unavailable: {parent_key}")
                path = ROOT / record["artifact_dir"] / "answer.md"
                digest = sha256_path(path)
                if digest != record.get("answer_sha256"):
                    raise RuntimeError(f"Stored A draft hash mismatch: {parent_key}")
                drafts[f"{lane}:{matter}:r{repetition}"] = {
                    "parent_cell_key": parent_key,
                    "artifact_path": str(path.relative_to(ROOT)),
                    "sha256": digest,
                    "answer_words": len(path.read_text(encoding="utf-8").split()),
                    "parent_metrics": record.get("metrics", {}),
                }

    frozen_paths = [
        EXPERIMENT_DIR / name
        for name in (
            "README.md",
            "test-protocol-v1.md",
            "neutral-revision-instructions-v1.md",
            "freeze_audit_vs_revision_v1.py",
            "run_audit_vs_revision_v1.py",
            "analyze_audit_vs_revision_v1.py",
        )
    ] + [
        PARENT_FREEZE,
        PARENT_DIR / "audit-instructions-v1.md",
        PARENT_DIR / "evaluator-controls-v1.md",
        PARENT_DIR / "frozen-packet-v1" / "roles-rules-v1.md",
        ROOT / "prompts" / "core.md",
        ROOT / "prompts" / "judge.md",
        ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json",
    ]
    missing = [str(path) for path in frozen_paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"Freeze artifact is missing: {missing}")

    for source in parent["sources"]:
        raw_path = ROOT / source["raw_path"]
        text_path = ROOT / source["text_path"]
        if sha256_path(raw_path) != source["raw_sha256"]:
            raise RuntimeError(f"Parent raw source changed: {source['id']}")
        if sha256_path(text_path) != source["sha256"]:
            raise RuntimeError(f"Parent text source changed: {source['id']}")

    manifest = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_manifest_sha256": sha256_path(PARENT_FREEZE),
        "models": parent["models"],
        "judge": parent["judge"],
        "sources": parent["sources"],
        "internal_aid": {
            "id": "T1-rules",
            "name": "Selected Roles-and-Permissions Rule Summary",
            "path": "experiments/joint-credit-transfer-v1/frozen-packet-v1/roles-rules-v1.md",
            "sha256": sha256_path(PARENT_DIR / "frozen-packet-v1" / "roles-rules-v1.md"),
            "authority_class": "internal_reasoning_aid",
        },
        "matters": parent["matters"],
        "drafts": drafts,
        "conditions": list(CONDITIONS),
        "word_limit": 500,
        "degeneration_rule": {
            "minimum_normalized_tokens": 200,
            "single_token_fraction": 0.15,
            "consecutive_identical_token_run": 20,
            "five_token_sequence_occurrences": 8,
            "five_token_sequence_token_coverage": 0.15,
        },
        "practical_effect_thresholds": {
            "superiority_aggregate": 1.5,
            "superiority_coverage": 2.0,
            "similar_aggregate": 1.5,
            "similar_dimension": 2.0,
            "similar_matter": 2.0,
        },
        "schedule": build_schedule(),
        "expected_candidate_calls": 48,
        "expected_judge_calls": 24,
        "artifacts": {
            str(path.relative_to(ROOT)): sha256_path(path) for path in frozen_paths
        },
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest": str(MANIFEST_PATH.relative_to(ROOT)),
        "drafts": len(drafts),
        "candidate_calls": 48,
        "judge_calls": 24,
        "word_limit": 500,
    }, indent=2))


if __name__ == "__main__":
    main()
