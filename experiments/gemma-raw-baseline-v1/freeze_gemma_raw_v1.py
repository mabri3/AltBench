"""Freeze the Gemma 4 31B raw-baseline extension."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOL_DIR = ROOT / "experiments" / "sol-light-raw-baseline-v1"
SOL_FREEZE = SOL_DIR / "freeze-manifest-v1.json"
OUT = HERE / "freeze-manifest-v1.json"
VERSION = "gemma-raw-baseline-v1"
MATTERS = ("JR-01", "JR-02", "JR-03", "JR-04")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Gemma raw-baseline extension is already frozen")
    parent = json.loads(SOL_FREEZE.read_text(encoding="utf-8"))
    if parent.get("version") != "sol-light-raw-baseline-v1":
        raise RuntimeError("Unexpected Sol raw-baseline parent")

    references = {}
    for matter in MATTERS:
        path = SOL_DIR / "run-v1" / "sol_light" / matter / "B0" / "answer.md"
        if not path.is_file() or not path.read_text(encoding="utf-8").strip():
            raise RuntimeError(f"Missing Sol raw answer: {matter}")
        references[matter] = {
            "artifact_path": str(path.relative_to(ROOT)),
            "sha256": digest(path),
        }

    artifacts = [
        HERE / "README.md",
        HERE / "test-protocol-v1.md",
        HERE / "freeze_gemma_raw_v1.py",
        HERE / "run_gemma_raw_v1.py",
        HERE / "analyze_gemma_raw_v1.py",
        ROOT / "prompts" / "core.md",
        ROOT / "prompts" / "judge.md",
        ROOT / "experiments" / "active-casebook-v1" / "evaluator-source-guard-v1.md",
        ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json",
        SOL_FREEZE,
    ]
    missing = [str(path) for path in artifacts if not path.is_file()]
    if missing:
        raise RuntimeError(f"Missing freeze artifact: {missing}")

    pairs = {}
    for index, matter in enumerate(MATTERS):
        pairs[matter] = (
            {"candidate_a": "G0", "candidate_b": "SOL-B0"}
            if index % 2 == 0
            else {"candidate_a": "SOL-B0", "candidate_b": "G0"}
        )

    manifest = {
        "version": VERSION,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_freeze": str(SOL_FREEZE.relative_to(ROOT)),
        "parent_freeze_sha256": digest(SOL_FREEZE),
        "models": {
            "gemma": {
                "provider": "neuralwatt",
                "model": "gemma-4-31b",
                "effort": "default",
            }
        },
        "judge": {
            "provider": "chatgpt",
            "model": "gpt-5.6-sol",
            "effort": "medium",
        },
        "matters": {matter: parent["matters"][matter] for matter in MATTERS},
        "sources": parent["sources"],
        "internal_aids": parent["internal_aids"],
        "sol_references": references,
        "judge_pairs": pairs,
        "expected_candidate_calls": 4,
        "expected_judge_calls": 4,
        "artifacts": {str(path.relative_to(ROOT)): digest(path) for path in artifacts},
    }
    OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": str(OUT.relative_to(ROOT)), "calls": 8}, indent=2))


if __name__ == "__main__":
    main()

