"""Freeze the shared-control output-time check-card probe."""

from __future__ import annotations

import hashlib
import json
import urllib.request
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/oracle-direct-audit-aids-v1"
OUT = HERE / "freeze-manifest-v1.json"
LANES = ("luna", "gemini", "deepseek")
QUESTIONS = ("H1", "H2", "H3", "H4", "H5")
LABELS = ("Candidate A", "Candidate B")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def latest(path: Path) -> dict[str, dict]:
    result: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            result[row["cell_key"]] = row
    return result


def live_model_check(models: dict, judge: dict) -> None:
    with urllib.request.urlopen("http://127.0.0.1:8765/api/bootstrap", timeout=30) as response:
        bootstrap = json.load(response)
    providers = {item["name"]: item for item in bootstrap["providers"]}
    for selected in (*models.values(), judge):
        provider = providers.get(selected["provider"], {})
        if selected["model"] not in provider.get("models", []):
            raise RuntimeError(f"Exact live model unavailable: {selected}")
        if selected["effort"] not in provider.get("efforts", []):
            raise RuntimeError(f"Exact live effort unavailable: {selected}")


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Experiment is already frozen")
    old = json.loads((PRIOR / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    live_model_check(old["models"], old["judge"])

    controls: dict[str, dict] = {}
    for lane in LANES:
        rows = latest(PRIOR / f"candidate-manifest-{lane}-v1.jsonl")
        for question in QUESTIONS:
            cell: dict[str, dict] = {}
            for condition in ("D0", "S0"):
                key = f"oracle-direct-audit-aids-v1:{lane}:{question}:{condition}"
                row = rows[key]
                if row.get("status") != "answered":
                    raise RuntimeError(f"Control unavailable: {key}")
                path = ROOT / row["artifact_dir"] / "answer.md"
                if digest(path) != row["answer_sha256"]:
                    raise RuntimeError(f"Control hash mismatch: {key}")
                cell[condition] = {
                    "path": str(path.relative_to(ROOT)),
                    "sha256": row["answer_sha256"],
                    "words": row["answer_words"],
                }
            controls[f"{lane}:{question}"] = cell

    schedule = {}
    for index, (lane, question) in enumerate((lane, question) for lane in LANES for question in QUESTIONS):
        mapping = {"Candidate A": "S0", "Candidate B": "K"} if index % 2 == 0 else {"Candidate A": "K", "Candidate B": "S0"}
        schedule[f"{lane}:{question}"] = {"label_map": mapping}

    artifacts = [
        HERE / "test-protocol-v1.md",
        HERE / "check-card-v1.md",
        HERE / "run_output_time_check_card_v1.py",
        HERE / "analyze_output_time_check_card_v1.py",
        Path(__file__),
        PRIOR / "freeze-manifest-v1.json",
        PRIOR / "audit-instructions-v1.md",
        PRIOR / "run_oracle_direct_audit_aids_v1.py",
        ROOT / "prompts/core.md",
        ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json",
    ]
    artifacts.extend(ROOT / item["path"] for item in old["oracle"])
    artifacts.extend(ROOT / item[condition]["path"] for item in controls.values() for condition in ("D0", "S0"))

    frozen = {
        "version": "output-time-check-card-v1",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "On 2026-08-19 the user said 'try it' after reviewing the proposed four-item output-time check.",
        "shared_control_experiment": "oracle-direct-audit-aids-v1",
        "models": old["models"],
        "judge": old["judge"],
        "questions": old["questions"],
        "checklists": old["checklists"],
        "oracle": old["oracle"],
        "controls": controls,
        "labels": list(LABELS),
        "schedule": schedule,
        "connection_retry_limit": 1,
        "expected_calls": {"check_card_candidates": 15, "sol_judgments": 15, "total": 30, "opus": 0},
        "targeted_h4_repairs": [
            {"lane": "luna", "issue": 1},
            {"lane": "gemini", "issue": 1},
            {"lane": "gemini", "issue": 8},
            {"lane": "gemini", "issue": 10},
            {"lane": "deepseek", "issue": 2},
        ],
        "gates": {
            "targeted_h4_repairs": 4,
            "deepseek_h4_issue_2_correct": True,
            "h4_aggregate_points": 5.0,
            "overall_aggregate_nonnegative": True,
            "positive_cells": 8,
            "manual_repeated_material_error_blocks": True,
        },
        "hashes": {
            "check_card": digest(HERE / "check-card-v1.md"),
            "audit_instruction": digest(PRIOR / "audit-instructions-v1.md"),
            "core_prompt": digest(ROOT / "prompts/core.md"),
            "answer_schema": digest(ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json"),
        },
        "artifacts": {str(path.relative_to(ROOT)): digest(path) for path in artifacts},
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "expected_calls": frozen["expected_calls"], "controls": len(controls)}, indent=2))


if __name__ == "__main__":
    main()
