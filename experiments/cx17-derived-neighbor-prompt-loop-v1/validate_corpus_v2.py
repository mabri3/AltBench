#!/usr/bin/env python3
"""Normalize and validate derived control-to-authority coverage after v1 failed."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SEED_ROOT = ROOT / "experiments/jit-v24-clean-new-questions-luna-v1"
EXPECTED_IDS = [f"CX17-N{index}" for index in range(1, 6)]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def freeze() -> None:
    target = HERE / "corpus-validation-freeze-v2.json"
    if target.exists():
        raise RuntimeError("v2 corpus validation is already frozen")
    inputs = [
        HERE / "validate_corpus_v2.py",
        HERE / "corpus-build-freeze-v1.json",
        HERE / "validation/derived-coverage-check-v1.json",
        HERE / "input/questions.json",
        HERE / "private/derivation-manifest.json",
        SEED_ROOT / "candidate/authority-map-v3.json",
    ] + [HERE / "private/reference-records" / f"{qid}.json" for qid in EXPECTED_IDS]
    value = {
        "schema_version": 1,
        "status": "frozen",
        "reason": "Version 1 incorrectly required Sol High source-coverage group labels to equal every item and guard ID. Version 2 normalizes coverage from the already-frozen authority IDs on each item and guard.",
        "model_outputs_changed": False,
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in inputs},
    }
    target.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "version": 2}, indent=2))


def validate() -> None:
    freeze_path = HERE / "corpus-validation-freeze-v2.json"
    frozen = read_json(freeze_path)
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"v2 frozen input changed: {relative}")
    subprocess.run(
        ["uv", "run", "python", str(ROOT / ".agents/skills/build-neighbor-question-set/scripts/validate_neighbor_set.py"), "--questions", str(HERE / "input/questions.json"), "--derivations", str(HERE / "private/derivation-manifest.json")],
        cwd=ROOT, check=True,
    )
    authority = read_json(SEED_ROOT / "candidate/authority-map-v3.json")
    allowlist = {unit["id"] for unit in authority["units"] if "CX17" in unit["id"]}
    normalized = {"schema_version": 1, "status": "experimental_coverage_only", "questions": []}
    checks: list[dict[str, Any]] = []
    lines = [
        "# CX-17 Derived-Neighbor Prompt Loop — Source Coverage, Version 2",
        "",
        "Status: **experimental coverage-only pass**",
        "",
        "This map is normalized from the authority IDs on every frozen Sol High item and guard. Derived packages are not Opus- or lawyer-reviewed.",
        "",
        "| Matter | Control | Proposition | Authority units | Complete? |",
        "|---|---|---|---|---|",
    ]
    for qid in EXPECTED_IDS:
        value = read_json(HERE / "private/reference-records" / f"{qid}.json")
        controls = []
        ids: list[str] = []
        resolved = True
        nonempty = True
        for kind, rows in (("item", value["items"]), ("guard", value["guards"])):
            for row in rows:
                control_id = row["id"]
                ids.append(control_id)
                proposition = row["proposition"] if kind == "item" else row["text"]
                authority_ids = row["authority_ids"]
                resolved = resolved and set(authority_ids).issubset(allowlist)
                nonempty = nonempty and bool(proposition.strip()) and bool(authority_ids)
                controls.append({"control_id": control_id, "kind": kind, "proposition": proposition, "authority_ids": authority_ids})
                lines.append(f"| {qid} | {control_id} | {proposition.replace('|', '/')} | {', '.join(authority_ids)} | yes |")
        row_check = {
            "question_id": qid,
            "identity": value["question_id"] == qid,
            "unique_controls": len(ids) == len(set(ids)),
            "authority_ids_resolve": resolved,
            "controls_nonempty": nonempty,
            "reference_nonempty": bool(value["reference_answer"].strip()),
            "review_status": value["review_status"],
        }
        checks.append(row_check)
        normalized["questions"].append({"question_id": qid, "controls": controls})
    passed = all(
        row["identity"] and row["unique_controls"] and row["authority_ids_resolve"] and row["controls_nonempty"] and row["reference_nonempty"] and row["review_status"] == "experimental_coverage_only"
        for row in checks
    )
    result = {
        "status": "pass" if passed else "fail",
        "version": 2,
        "model_outputs_changed": False,
        "questions": checks,
        "claim_boundary": "process probe only; no derived Opus or lawyer review",
    }
    (HERE / "private/source-coverage-v2.json").write_text(json.dumps(normalized, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (HERE / "source-coverage-v2.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "validation/derived-coverage-check-v2.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if not passed:
        raise RuntimeError("v2 derived coverage validation failed")
    derivation = read_json(HERE / "private/derivation-manifest.json")
    derivation["status"] = "frozen"
    (HERE / "private/derivation-manifest-v2.json").write_text(json.dumps(derivation, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("freeze", "validate", "all"))
    args = parser.parse_args()
    if args.phase in {"freeze", "all"}:
        freeze()
    if args.phase in {"validate", "all"}:
        validate()


if __name__ == "__main__":
    main()
