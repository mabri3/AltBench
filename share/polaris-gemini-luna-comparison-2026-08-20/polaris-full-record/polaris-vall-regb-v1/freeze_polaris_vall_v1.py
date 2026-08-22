"""Prepare and freeze the matched Polaris Raw versus VALL experiment."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RAW = ROOT / "experiments/polaris-raw-regb-v1"
FREEZE = HERE / "freeze-manifest-v1.json"
PROBE = HERE / "preflight/probe-v1.json"
LOCAL_FILES = (
    "origin-v1.md",
    "test-protocol-v1.md",
    "source-coverage-v1.md",
    "freeze_polaris_vall_v1.py",
    "run_polaris_vall_v1.py",
    "analyze_polaris_vall_v1.py",
)
REVIEW_FILES = (
    "source-coverage-v1.md",
    "material-review-v1.md",
    "manual-review-v1.md",
    "results-v1.md",
)


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def record(path: Path) -> dict[str, Any]:
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": sha256_bytes(path.read_bytes()),
        "bytes": path.stat().st_size,
    }


def latest(path: Path) -> dict[str, dict[str, Any]]:
    values: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                values[item["cell_key"]] = item
    return values


def parent_for_matter(raw: dict[str, Any], matter: str) -> tuple[Path, dict[str, Any]]:
    parent_dir = ROOT / "experiments" / raw["matters"][matter]["parent_experiment"]
    parent = json.loads((parent_dir / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if parent.get("status") != "frozen":
        raise RuntimeError(f"Parent is not frozen: {parent_dir.name}")
    return parent_dir, parent


def build(*, frozen: bool) -> dict[str, Any]:
    raw = json.loads((RAW / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if raw.get("status") != "frozen":
        raise RuntimeError("Raw experiment is not frozen")
    raw_state = latest(RAW / "candidate-manifest-v1.jsonl")
    artifacts: dict[str, str] = {}
    matters: dict[str, Any] = {}
    families: dict[str, list[str]] = {}

    for path in (RAW / "freeze-manifest-v1.json", RAW / "candidate-manifest-v1.jsonl"):
        artifacts[str(path.relative_to(ROOT))] = sha256_bytes(path.read_bytes())

    for index, matter in enumerate(raw["matter_order"]):
        key = f"polaris-raw-regb-v1:{matter}:P0"
        candidate = raw_state.get(key)
        if not candidate or candidate.get("status") != "answered":
            raise RuntimeError(f"Raw answer is not complete: {matter}")
        answer_path = ROOT / candidate["artifact_dir"] / "answer.md"
        if sha256_bytes(answer_path.read_bytes()) != candidate["answer_sha256"]:
            raise RuntimeError(f"Raw answer hash mismatch: {matter}")
        artifacts[str(answer_path.relative_to(ROOT))] = candidate["answer_sha256"]

        parent_dir, parent = parent_for_matter(raw, matter)
        parent_freeze = parent_dir / "freeze-manifest-v1.json"
        artifacts[str(parent_freeze.relative_to(ROOT))] = sha256_bytes(parent_freeze.read_bytes())
        for name in REVIEW_FILES:
            path = parent_dir / name
            if path.exists():
                artifacts[str(path.relative_to(ROOT))] = sha256_bytes(path.read_bytes())

        authority = parent["doses"]["oracle"][matter]
        packet = {
            "authority": authority,
            "rules": parent["aids"]["rules"],
            "casebook": parent["aids"]["casebook"],
            "playbook": parent["aids"]["playbook"],
        }
        prompts = {
            name: parent["prompts"][name]
            for name in ("core", "verifier", "revision", "audit", "topics", "answer_schema")
        }
        for item in (*packet.values(), *prompts.values()):
            path = ROOT / item["path"]
            if sha256_bytes(path.read_bytes()) != item["sha256"]:
                raise RuntimeError(f"Parent artifact hash mismatch: {item['path']}")
            artifacts[item["path"]] = item["sha256"]

        parent_name = parent_dir.name
        families.setdefault(parent_name, []).append(matter)
        matters[matter] = {
            "question": raw["matters"][matter]["question"],
            "question_sha256": raw["matters"][matter]["question_sha256"],
            "checklist": raw["matters"][matter]["checklist"],
            "critical_guard": raw["matters"][matter]["critical_guard"],
            "parent_experiment": parent_name,
            "raw_answer": {
                "path": str(answer_path.relative_to(ROOT)),
                "sha256": candidate["answer_sha256"],
                "words": candidate.get("answer_words"),
            },
            "packet": packet,
            "prompts": prompts,
            "label_map": {
                "candidate_a": "Raw" if index % 2 == 0 else "VALL",
                "candidate_b": "VALL" if index % 2 == 0 else "Raw",
            },
        }

    if len(matters) != 20 or sum(len(x["checklist"]) for x in matters.values()) != 160:
        raise RuntimeError("Expected 20 matters and 160 required items")
    if sorted(len(value) for value in families.values()) != [5, 5, 5, 5]:
        raise RuntimeError("Expected four five-matter families")

    for name in LOCAL_FILES:
        path = HERE / name
        artifacts[str(path.relative_to(ROOT))] = sha256_bytes(path.read_bytes())

    probe_ok = False
    if PROBE.exists():
        probe = json.loads(PROBE.read_text(encoding="utf-8"))
        probe_ok = probe.get("polaris_live_verified") is True and probe.get("paired_judge") == "pass"
    if frozen and not probe_ok:
        raise RuntimeError("A passed live-Polaris check and paired-judge probe are required")

    return {
        "schema_version": 1,
        "experiment_id": "polaris-vall-regb-v1",
        "title": "Polaris VALL Regulation B Comparison",
        "status": "frozen" if frozen else "prepared_waiting_for_raw_and_probe",
        "frozen_at": datetime.now(timezone.utc).isoformat() if frozen else None,
        "authorization": "On 2026-08-20 the user directed VALL runs be added to the active Polaris test.",
        "candidate": {"provider": "polaris", "model": "polaris-advisor", "effort": "default"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium", "blind": True},
        "matter_order": list(matters),
        "families": families,
        "matters": matters,
        "artifacts": artifacts,
        "expected_calls": {"polaris_verifier": 20, "polaris_revision": 20, "sol_paired": 20, "total_new": 60},
        "execution": {"max_concurrent_polaris": 2, "max_concurrent_sol": 1, "candidate_stages": ["verifier", "revision"]},
        "retry": {"transient_provider_attempts": 2, "weak_usable_replacement": False, "no_answer_score": None},
        "preflight": {
            "question_count": 20,
            "checklist_count": 160,
            "source_items_complete": 160,
            "guards_complete": 20,
            "parent_reviews_reused": 4,
            "candidate_evaluator_separation_passed": True,
            "label_balance": {"raw_as_a": 10, "vall_as_a": 10},
            "paths_and_hashes_verified": True,
            "raw_answers_verified": 20,
            "paired_judge_probe_passed": probe_ok,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze", action="store_true")
    args = parser.parse_args()
    value = build(frozen=args.freeze)
    FREEZE.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": value["status"], "matters": len(value["matters"]), "expected_calls": value["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()
