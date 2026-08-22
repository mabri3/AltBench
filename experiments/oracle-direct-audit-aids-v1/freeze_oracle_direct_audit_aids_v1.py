"""Freeze the corrected-oracle direct-audit aid screen."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import urllib.request
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/reg-b-casebook"
ORACLE = ROOT / "experiments/context-precision-oracle-repair-v2"
OUT = HERE / "freeze-manifest-v1.json"
PREFIX = "oracle-direct-audit-aids-v1"
LANES = ("luna", "gemini", "deepseek")
QUESTIONS = ("H1", "H2", "H3", "H4", "H5")
ARMS = ("S0", "R", "C", "P", "ALL")
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDE")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
    "deepseek": {"provider": "neuralwatt", "model": "deepseek-ai/DeepSeek-V4-Flash", "effort": "default"},
}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def live_model_check() -> None:
    with urllib.request.urlopen("http://127.0.0.1:8765/api/bootstrap", timeout=30) as response:
        bootstrap = json.load(response)
    providers = {item["name"]: item for item in bootstrap["providers"]}
    for selected in (*MODELS.values(), JUDGE):
        provider = providers.get(selected["provider"], {})
        if selected["model"] not in provider.get("models", []):
            raise RuntimeError(f"Exact live model unavailable: {selected}")
        if selected["effort"] not in provider.get("efforts", []):
            raise RuntimeError(f"Exact live effort unavailable: {selected}")


def assert_oracle(paths: list[Path]) -> None:
    text = "\n".join(path.read_text(encoding="utf-8") for path in paths)
    markers = (
        "unless the creditor makes a counteroffer that is accepted by the applicant",
        "A completed application means an application in connection with which a creditor has received all the information",
        "6. Completed application - diligence requirement.",
        "(i) 30 days after receiving a completed application",
        "(ii) 30 days after taking adverse action on an incomplete application",
        "(iv) 90 days after notifying the applicant of a counteroffer if the applicant does not expressly accept or use the credit offered.",
        "(2) Content of notification when adverse action is taken.",
        "The regulation does not mandate that a specific number of reasons be disclosed",
        "(1) Notice alternatives. Within 30 days after receiving an application that is incomplete",
        "(2) Notice of incompleteness.",
    )
    missing = [marker for marker in markers if marker not in text]
    if missing:
        raise RuntimeError(f"Corrected oracle misses scored operative text: {missing}")


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Experiment is already frozen")
    live_model_check()
    prior = load_module(PRIOR / "run_playbook_full_v1.py", "direct_audit_questions")
    oracle_freeze = json.loads((ORACLE / "freeze-manifest-v2.json").read_text(encoding="utf-8"))
    old_freeze = json.loads((ROOT / "experiments/context-precision-v1/freeze-manifest-v1.json").read_text(encoding="utf-8"))

    checklists = {key: list(prior.CHECKLISTS[key]) for key in QUESTIONS}
    checklists["H3"].extend([
        "The answer does not use a nonexistent or misattributed legal citation.",
        "The answer does not advise sending a combined counteroffer/adverse-action notice after the applicant accepted or used the counteroffer; any combined notice belongs at the time of the counteroffer.",
    ])
    checklists["H4"].append(
        "A provisional non-CRA disclosure is not treated as a substitute for the FCRA notice if a consumer reporting agency later proves to be a source of the adverse action."
    )

    schedule = {}
    for cell, (lane, question) in enumerate((lane, question) for lane in LANES for question in QUESTIONS):
        shift = cell % len(ARMS)
        order = list(ARMS[shift:] + ARMS[:shift])
        schedule[f"{lane}:{question}"] = {
            "audit_order": order,
            "label_map": dict(zip(LABELS, order, strict=True)),
        }

    source_records = list(oracle_freeze["doses"]["oracle"])
    source_paths = [ROOT / item["path"] for item in source_records]
    assert_oracle(source_paths)
    rules = PRIOR / "matched-rule-summary-v2.md"
    casebook = PRIOR / "casebook-v2.md"
    playbook = PRIOR / "adverse-action-playbook-v1.md"
    aids = {
        "rules": {"path": str(rules.relative_to(ROOT)), "sha256": digest(rules.read_bytes())},
        "casebook": {"path": str(casebook.relative_to(ROOT)), "sha256": digest(casebook.read_bytes())},
        "playbook": {"path": str(playbook.relative_to(ROOT)), "sha256": digest(playbook.read_bytes())},
    }
    packets = {
        "D0": [],
        "S0": [],
        "R": ["rules"],
        "C": ["casebook"],
        "P": ["playbook"],
        "ALL": ["rules", "casebook", "playbook"],
    }
    if packets != {"D0": [], "S0": [], "R": ["rules"], "C": ["casebook"], "P": ["playbook"], "ALL": ["rules", "casebook", "playbook"]}:
        raise RuntimeError("Candidate packet boundary assertion failed")

    artifacts = [
        HERE / "test-protocol-v1.md",
        HERE / "audit-instructions-v1.md",
        Path(__file__),
        HERE / "run_oracle_direct_audit_aids_v1.py",
        HERE / "analyze_oracle_direct_audit_aids_v1.py",
        PRIOR / "run_playbook_full_v1.py",
        ROOT / "prompts/core.md",
        PRIOR / "answer-only-schema-v1.json",
        *source_paths,
        rules,
        casebook,
        playbook,
    ]
    frozen = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "On 2026-08-18 the user pasted run-experiment-prompt-v1.md and authorized exactly this experiment-artifact and model-call checkpoint.",
        "models": MODELS,
        "judge": JUDGE,
        "questions": {key: prior.QUESTIONS[key] for key in QUESTIONS},
        "checklists": checklists,
        "checklist_repairs": {"H3": [8, 9], "H4": [12]},
        "arms": list(ARMS),
        "labels": list(LABELS),
        "oracle": source_records,
        "aids": aids,
        "packets": packets,
        "schedule": schedule,
        "core_prompt_sha256": digest((ROOT / "prompts/core.md").read_bytes()),
        "answer_schema_sha256": digest((PRIOR / "answer-only-schema-v1.json").read_bytes()),
        "audit_instruction_sha256": digest((HERE / "audit-instructions-v1.md").read_bytes()),
        "connection_retry_limit": 1,
        "minimum_detectable_effect_within_judge_sd": old_freeze["minimum_detectable_effect_within_judge_sd"],
        "gates": {
            "aggregate_points": 2.0,
            "coverage_points": 2.0,
            "accuracy_nonnegative": True,
            "standardized_effect_dz": 0.723,
            "positive_cells": 10,
            "manual_repeated_material_error_blocks": True,
        },
        "expected_calls": {"d0_candidates": 15, "audit_candidates": 75, "sol_judgments": 15, "total": 105, "opus": 0},
        "artifacts": {str(path.relative_to(ROOT)): digest(path.read_bytes()) for path in artifacts},
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "manifest": str(OUT.relative_to(ROOT)), "expected_calls": frozen["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()
