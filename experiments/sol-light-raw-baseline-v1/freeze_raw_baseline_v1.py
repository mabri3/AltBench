"""Freeze the Sol Light raw-baseline ladder before any model call."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT = ROOT / "experiments" / "focused-specialists-five-arm-sol-light-v1"
PARENT_FREEZE = PARENT / "combined-freeze-v1.json"
OUT = HERE / "freeze-manifest-v1.json"
VERSION = "sol-light-raw-baseline-v1"
MATTERS = ("JR-01", "JR-02", "JR-03", "JR-04")
CONTRASTS = (
    {"id": "A-B0", "numerator": "A", "denominator": "B0"},
    {"id": "S0-B0", "numerator": "S0", "denominator": "B0"},
    {"id": "P-B0", "numerator": "P", "denominator": "B0"},
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Raw-baseline experiment is already frozen")
    parent = json.loads(PARENT_FREEZE.read_text(encoding="utf-8"))
    if parent.get("version") != "focused-specialists-five-arm-sol-light-v1":
        raise RuntimeError("Unexpected parent experiment")

    references: dict[str, dict[str, str]] = {}
    for matter in MATTERS:
        paths = {
            "A": PARENT / "baseline-v1" / "sol_light" / matter / "r2" / "A" / "answer.md",
            "S0": PARENT / "run-v1" / "sol_light" / matter / "r2" / "S0" / "answer.md",
            "P": PARENT / "run-v1" / "sol_light" / matter / "r2" / "P" / "answer.md",
        }
        for condition, path in paths.items():
            if not path.is_file() or not path.read_text(encoding="utf-8").strip():
                raise RuntimeError(f"Missing reference answer: {matter}:{condition}")
            references[f"{matter}:{condition}"] = {
                "artifact_path": str(path.relative_to(ROOT)),
                "sha256": digest(path),
            }

    artifact_paths = [
        HERE / "README.md",
        HERE / "test-protocol-v1.md",
        HERE / "freeze_raw_baseline_v1.py",
        HERE / "run_raw_baseline_v1.py",
        HERE / "analyze_raw_baseline_v1.py",
        ROOT / "prompts" / "core.md",
        ROOT / "prompts" / "judge.md",
        ROOT / "experiments" / "active-casebook-v1" / "evaluator-source-guard-v1.md",
        ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json",
        PARENT_FREEZE,
    ]
    missing = [str(path) for path in artifact_paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"Missing freeze artifact: {missing}")

    judge_pairs: dict[str, dict[str, str]] = {}
    for contrast_index, contrast in enumerate(CONTRASTS):
        for matter_index, matter in enumerate(MATTERS):
            if (matter_index + contrast_index) % 2 == 0:
                mapping = {"candidate_a": contrast["numerator"], "candidate_b": "B0"}
            else:
                mapping = {"candidate_a": "B0", "candidate_b": contrast["numerator"]}
            judge_pairs[f"{matter}:{contrast['id']}"] = mapping

    manifest = {
        "version": VERSION,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_freeze": str(PARENT_FREEZE.relative_to(ROOT)),
        "parent_freeze_sha256": digest(PARENT_FREEZE),
        "models": {
            "sol_light": {
                "provider": "chatgpt",
                "model": "gpt-5.6-sol",
                "effort": "low",
            }
        },
        "judge": {
            "provider": "chatgpt",
            "model": "gpt-5.6-sol",
            "effort": "medium",
        },
        "matters": {matter: parent["matters"][matter] for matter in MATTERS},
        "sources": parent["sources"],
        "internal_aids": {"rules": parent["internal_aids"]["rules"]},
        "references": references,
        "contrasts": list(CONTRASTS),
        "judge_pairs": judge_pairs,
        "expected_raw_calls": 4,
        "expected_judge_calls": 12,
        "artifacts": {
            str(path.relative_to(ROOT)): digest(path) for path in artifact_paths
        },
    }
    OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": str(OUT.relative_to(ROOT)), "calls": 16}, indent=2))


if __name__ == "__main__":
    main()

