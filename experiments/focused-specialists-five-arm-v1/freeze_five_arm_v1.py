"""Freeze the focused-specialists five-arm experiment."""

from __future__ import annotations

import hashlib
import json
import random
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ACTIVE_DIR = ROOT / "experiments" / "active-casebook-v1"
ACTIVE_FREEZE = ACTIVE_DIR / "freeze-manifest-v1.json"
TRANSFER_DIR = ROOT / "experiments" / "joint-credit-transfer-v1"
TRANSFER_FREEZE = TRANSFER_DIR / "freeze-manifest-v1.json"
MANIFEST_PATH = HERE / "freeze-manifest-v1.json"
PREFIX = "focused-specialists-five-arm-v1"
LANES = ("luna", "gemini", "deepseek")
MATTERS = ("JR-01", "JR-02", "JR-03", "JR-04")
CONDITIONS = ("S0", "S1", "S2", "P", "C")
SPECIALISTS = ("decision", "challenge", "playbook", "casebook")
CONTRASTS = (
    ("S1-S0", "S1", "S0"),
    ("S2-S1", "S2", "S1"),
    ("P-S1", "P", "S1"),
    ("C-S1", "C", "S1"),
    ("S2-S0", "S2", "S0"),
    ("P-C", "P", "C"),
)


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_path(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def manifest_state(path: Path) -> dict[str, dict[str, Any]]:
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
    specialist_orders: dict[str, list[str]] = {}
    final_orders: dict[str, list[str]] = {}
    judge_pairs: dict[str, dict[str, str]] = {}
    condition_tuple = tuple(CONDITIONS)
    specialist_tuple = tuple(SPECIALISTS)
    for lane_index, lane in enumerate(LANES):
        for block_index, matter in enumerate(matters):
            cell = f"{lane}:{matter}:r2"
            specialist_shift = (lane_index + block_index) % len(SPECIALISTS)
            condition_shift = (lane_index + block_index) % len(CONDITIONS)
            specialist_orders[cell] = list(
                specialist_tuple[specialist_shift:] + specialist_tuple[:specialist_shift]
            )
            final_orders[cell] = list(
                condition_tuple[condition_shift:] + condition_tuple[:condition_shift]
            )
            for contrast_index, (contrast, numerator, denominator) in enumerate(CONTRASTS):
                numerator_first = (lane_index + block_index + contrast_index) % 2 == 0
                judge_pairs[f"{cell}:{contrast}"] = (
                    {"candidate_a": numerator, "candidate_b": denominator}
                    if numerator_first
                    else {"candidate_a": denominator, "candidate_b": numerator}
                )
    return {
        "blocks": [{"matter_id": matter, "repetition": 2} for matter in matters],
        "specialist_orders": specialist_orders,
        "final_orders": final_orders,
        "judge_pairs": judge_pairs,
    }


def main() -> None:
    if MANIFEST_PATH.exists():
        raise RuntimeError("Five-arm experiment is already frozen")
    active = json.loads(ACTIVE_FREEZE.read_text(encoding="utf-8"))
    transfer = json.loads(TRANSFER_FREEZE.read_text(encoding="utf-8"))
    if active.get("version") != "active-casebook-v1":
        raise RuntimeError("Unexpected active-casebook parent")
    if transfer.get("version") != "joint-credit-transfer-v1":
        raise RuntimeError("Unexpected transfer parent")

    drafts: dict[str, dict[str, Any]] = {}
    for lane in LANES:
        state = manifest_state(TRANSFER_DIR / f"transfer-manifest-{lane}-v1.jsonl")
        for matter in MATTERS:
            parent_key = f"joint-credit-transfer-v1:{lane}:{matter}:r2:A"
            record = state.get(parent_key)
            if not record or record.get("status") != "answered":
                raise RuntimeError(f"Stored repetition-two draft unavailable: {parent_key}")
            path = ROOT / record["artifact_dir"] / "answer.md"
            digest = sha256_path(path)
            if digest != record.get("answer_sha256"):
                raise RuntimeError(f"Stored draft hash mismatch: {parent_key}")
            drafts[f"{lane}:{matter}:r2"] = {
                "parent_cell_key": parent_key,
                "artifact_path": str(path.relative_to(ROOT)),
                "sha256": digest,
                "answer_words": len(path.read_text(encoding="utf-8").split()),
            }

    aids = dict(active["internal_aids"])
    playbook_path = TRANSFER_DIR / "frozen-packet-v1" / "roles-playbook-v1.md"
    playbook_text = playbook_path.read_text(encoding="utf-8")
    aids["playbook"] = {
        "id": "T3-playbook",
        "name": "Selected Roles-and-Permissions Playbook",
        "path": str(playbook_path.relative_to(ROOT)),
        "sha256": sha256_bytes(playbook_text.encode("utf-8")),
    }

    names = (
        "README.md",
        "test-protocol-v1.md",
        "associate-instructions-v1.md",
        "challenge-instructions-v1.md",
        "freeze_five_arm_v1.py",
        "run_five_arm_v1.py",
        "analyze_five_arm_v1.py",
    )
    frozen_paths = [HERE / name for name in names] + [
        ACTIVE_FREEZE,
        TRANSFER_FREEZE,
        ACTIVE_DIR / "run_active_casebook_v1.py",
        ACTIVE_DIR / "auditor-instructions-v1.md",
        ACTIVE_DIR / "evaluator-source-guard-v1.md",
        ACTIVE_DIR / "memo-only-schema-v1.json",
        ROOT / aids["rules"]["path"],
        ROOT / aids["casebook"]["path"],
        playbook_path,
        ROOT / "prompts" / "core.md",
        ROOT / "prompts" / "judge.md",
        ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json",
    ]
    missing = [str(path) for path in frozen_paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"Freeze artifact missing: {missing}")

    for source in active["sources"]:
        if sha256_path(ROOT / source["raw_path"]) != source["raw_sha256"]:
            raise RuntimeError(f"Frozen raw source changed: {source['id']}")
        if sha256_path(ROOT / source["text_path"]) != source["sha256"]:
            raise RuntimeError(f"Frozen source changed: {source['id']}")
    for aid in aids.values():
        if sha256_path(ROOT / aid["path"]) != aid["sha256"]:
            raise RuntimeError(f"Frozen internal aid changed: {aid['id']}")

    manifest = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_versions": [active["version"], transfer["version"]],
        "parent_hashes": {
            str(ACTIVE_FREEZE.relative_to(ROOT)): sha256_path(ACTIVE_FREEZE),
            str(TRANSFER_FREEZE.relative_to(ROOT)): sha256_path(TRANSFER_FREEZE),
        },
        "models": active["models"],
        "judge": active["judge"],
        "sources": active["sources"],
        "internal_aids": aids,
        "matters": active["matters"],
        "drafts": drafts,
        "conditions": list(CONDITIONS),
        "condition_aliases": {"R": "S1"},
        "specialists": list(SPECIALISTS),
        "contrasts": [
            {"id": contrast, "numerator": numerator, "denominator": denominator}
            for contrast, numerator, denominator in CONTRASTS
        ],
        "memo_word_limit": 250,
        "final_word_limit": 500,
        "degeneration_rule": active["degeneration_rule"],
        "schedule": build_schedule(),
        "expected_specialist_calls": 48,
        "expected_final_calls": 60,
        "expected_judge_calls": 72,
        "artifacts": {
            str(path.relative_to(ROOT)): sha256_path(path) for path in frozen_paths
        },
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest": str(MANIFEST_PATH.relative_to(ROOT)),
        "drafts": len(drafts),
        "specialists": manifest["expected_specialist_calls"],
        "finals": manifest["expected_final_calls"],
        "judges": manifest["expected_judge_calls"],
    }, indent=2))


if __name__ == "__main__":
    main()
