"""Prepare and freeze the Polaris raw Regulation B baseline."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
PROBE = HERE / "preflight" / "probe-v1.json"
PARENTS = (
    "answerable-now-verifier-aids-transfer-v1",
    "oracle-five-arm-consistency-v1",
    "oracle-vrp-replication-v1",
    "oracle-vrp-stability-replication-v1",
)
LOCAL_ARTIFACTS = (
    "origin-v1.md",
    "test-protocol-v1.md",
    "source-coverage-v1.md",
    "freeze_polaris_raw_v1.py",
    "run_polaris_raw_v1.py",
    "analyze_polaris_raw_v1.py",
)


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


def guard_from_markdown(path: Path, matter: str) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.search(rf"^## {re.escape(matter)}\s*$([\s\S]*?)(?=^## |\Z)", text, re.MULTILINE)
    if not match:
        raise RuntimeError(f"Evaluator section missing: {matter}")
    guard = re.search(r"^Critical guard:\s*(.*?)(?=\n\n|\Z)", match.group(1), re.MULTILINE | re.DOTALL)
    return " ".join(guard.group(1).split()) if guard else "No separate critical guard; apply all material checklist items."


def raw_question(value: str) -> str:
    parts = value.strip().split("\n\n", 1)
    body = parts[1] if parts and parts[0].startswith("Scope:") and len(parts) == 2 else value.strip()
    return (
        "Scope: Apply Regulation B only. Distinguish legal requirements from "
        "prudent recommendations.\n\n" + body.strip()
    )


def build_manifest(*, frozen: bool) -> dict[str, Any]:
    matters: dict[str, Any] = {}
    parent_artifacts: dict[str, str] = {}
    for name in PARENTS:
        parent_dir = ROOT / "experiments" / name
        parent_freeze_path = parent_dir / "freeze-manifest-v1.json"
        evaluator_path = parent_dir / "evaluator-controls-v1.md"
        parent = json.loads(parent_freeze_path.read_text(encoding="utf-8"))
        for path in (parent_freeze_path, evaluator_path, parent_dir / "questions-v1.md"):
            relative = str(path.relative_to(ROOT))
            parent_artifacts[relative] = sha256_bytes(path.read_bytes())
        for matter, question in parent["questions"].items():
            authority = parent["doses"]["oracle"][matter]
            authority_path = ROOT / authority["path"]
            if sha256_bytes(authority_path.read_bytes()) != authority["sha256"]:
                raise RuntimeError(f"Parent authority hash mismatch: {matter}")
            parent_artifacts[authority["path"]] = authority["sha256"]
            raw = raw_question(question)
            matters[matter] = {
                "question": raw,
                "question_sha256": sha256_text(raw),
                "checklist": list(parent["checklists"][matter]),
                "critical_guard": parent.get("critical_guards", {}).get(matter) or guard_from_markdown(evaluator_path, matter),
                "authority_path": authority["path"],
                "authority_sha256": authority["sha256"],
                "parent_experiment": name,
            }
    if len(matters) != 20 or any(len(item["checklist"]) != 8 for item in matters.values()):
        raise RuntimeError("Expected 20 matters with eight checklist items each")

    core = ROOT / "prompts" / "core.md"
    schema = ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json"
    artifacts = dict(parent_artifacts)
    for path in (core, schema, *(HERE / name for name in LOCAL_ARTIFACTS)):
        relative = str(path.relative_to(ROOT))
        artifacts[relative] = sha256_bytes(path.read_bytes())

    probe_ok = False
    if PROBE.exists():
        value = json.loads(PROBE.read_text(encoding="utf-8"))
        probe_ok = value.get("polaris") == "pass" and value.get("judge") == "pass"
    if frozen and not probe_ok:
        raise RuntimeError("Successful Polaris and judge probes are required before freeze")

    return {
        "schema_version": 1,
        "experiment_id": "polaris-raw-regb-v1",
        "title": "Polaris Raw Regulation B Baseline",
        "status": "frozen" if frozen else "prepared_waiting_for_probe",
        "frozen_at": datetime.now(timezone.utc).isoformat() if frozen else None,
        "authorization": "User directed sequential no-packet Polaris answers followed by scoring.",
        "candidate": {"provider": "polaris", "model": "polaris-advisor", "effort": "default"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium", "blind": True},
        "condition": "P0",
        "matter_order": list(matters),
        "matters": matters,
        "artifacts": artifacts,
        "core_prompt_path": "prompts/core.md",
        "answer_schema_path": "experiments/reg-b-casebook/answer-only-schema-v1.json",
        "expected_calls": {"polaris_candidates": 20, "sol_medium_judgments": 20, "total": 40},
        "execution": "strictly sequential: candidate then judge for each matter",
        "retry": {"transient_provider_attempts": 2, "weak_usable_replacement": False, "no_answer_score": None},
        "preflight": {
            "question_count": 20,
            "checklist_count": 160,
            "candidate_has_authority": False,
            "candidate_evaluator_separation_passed": True,
            "paths_verified": True,
            "counts_verified": True,
            "polaris_and_judge_probe_passed": probe_ok,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze", action="store_true")
    args = parser.parse_args()
    value = build_manifest(frozen=args.freeze)
    FREEZE.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": value["status"], "matters": len(value["matters"]), "expected_calls": value["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()

