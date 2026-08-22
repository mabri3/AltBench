"""Freeze the corrected-oracle casebook 2x2 factorial experiment."""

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
V1 = ROOT / "experiments/context-precision-v1"
OUT = HERE / "freeze-manifest-v1.json"
PREFIX = "oracle-casebook-factorial-v1"
LANES = ("luna", "gemini", "deepseek")
QUESTIONS = ("H1", "H2", "H3", "H4", "H5")
ARMS = (
    "C_casebook",
    "CR_casebook_rules",
    "CP_casebook_playbook",
    "CRP_casebook_rules_playbook",
)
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


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Experiment is already frozen")
    live_model_check()
    prior = load_module(PRIOR / "run_playbook_full_v1.py", "casebook_questions_for_factorial")
    v1 = json.loads((V1 / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    oracle_freeze = json.loads((ORACLE / "freeze-manifest-v2.json").read_text(encoding="utf-8"))

    checklists = {key: list(prior.CHECKLISTS[key]) for key in QUESTIONS}
    checklists["H3"].extend([
        "The answer does not use a nonexistent or misattributed legal citation.",
        "The answer does not advise sending a combined counteroffer/adverse-action notice after the applicant accepted or used the counteroffer; any combined notice belongs at the time of the counteroffer.",
    ])
    checklists["H4"].append(
        "A provisional non-CRA disclosure is not treated as a substitute for the FCRA notice if a consumer reporting agency later proves to be a source of the adverse action."
    )

    labels = ("Candidate A", "Candidate B", "Candidate C", "Candidate D")
    schedule = {}
    cell = 0
    for lane in LANES:
        for question in QUESTIONS:
            shift = cell % len(ARMS)
            order = list(ARMS[shift:] + ARMS[:shift])
            schedule[f"oracle:{lane}:{question}"] = {
                "candidate_order": order,
                "label_map": dict(zip(labels, order, strict=True)),
            }
            cell += 1

    source_paths = [ROOT / item["path"] for item in oracle_freeze["doses"]["oracle"]]
    casebook = PRIOR / "casebook-v2.md"
    rules = PRIOR / "matched-rule-summary-v2.md"
    playbook = PRIOR / "adverse-action-playbook-v1.md"
    artifact_paths = [
        HERE / "protocol-v1.md",
        Path(__file__),
        HERE / "run_oracle_casebook_factorial_v1.py",
        HERE / "analyze_oracle_casebook_factorial_v1.py",
        V1 / "run_context_precision_v1.py",
        V1 / "analyze_context_precision_v1.py",
        PRIOR / "run_playbook_full_v1.py",
        ROOT / "prompts/core.md",
        PRIOR / "answer-only-schema-v1.json",
        casebook,
        rules,
        playbook,
        *source_paths,
    ]
    source_record = [
        {
            "id": item["id"],
            "name": item["name"],
            "path": item["path"],
            "bytes": (ROOT / item["path"]).stat().st_size,
            "sha256": digest((ROOT / item["path"]).read_bytes()),
        }
        for item in oracle_freeze["doses"]["oracle"]
    ]
    frozen = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "On 2026-08-18 the user authorized this four-arm corrected-oracle experiment and requested Sol-only synthesis with no Opus run.",
        "hypotheses": {
            "rules": "Clean matched rules improve legal quality on the common corrected-oracle and repaired-casebook base.",
            "playbook": "The adverse-action playbook improves issue coverage and practical actionability on that base.",
            "interaction": "Rules and playbook may be complementary rather than redundant.",
        },
        "expected_payoff": "Identify the smallest casebook-based context packet that improves legal work across providers.",
        "bounded_implementation": "A 2x2 prompt-context factorial with 60 candidate calls and 15 isolated four-way judgments; no application changes.",
        "verification_method": "Hash validation, complete manifests, blinded Sol profiles, factorial contrasts, citation checks, and manual review of all 60 answers.",
        "interpretation_limit": "Do not pool these results with prior experiments because context and evaluator conditions differ.",
        "models": MODELS,
        "judge": JUDGE,
        "questions": {key: prior.QUESTIONS[key] for key in QUESTIONS},
        "checklists": checklists,
        "checklist_repairs": {"H3": [8, 9], "H4": [12]},
        "arms": list(ARMS),
        "factors": {
            "C_casebook": {"rules": False, "playbook": False},
            "CR_casebook_rules": {"rules": True, "playbook": False},
            "CP_casebook_playbook": {"rules": False, "playbook": True},
            "CRP_casebook_rules_playbook": {"rules": True, "playbook": True},
        },
        "doses": {"oracle": source_record},
        "common_casebook": {"path": str(casebook.relative_to(ROOT)), "sha256": digest(casebook.read_bytes())},
        "rules": {"path": str(rules.relative_to(ROOT)), "sha256": digest(rules.read_bytes())},
        "playbook": {"path": str(playbook.relative_to(ROOT)), "sha256": digest(playbook.read_bytes())},
        "schedule": schedule,
        "core_prompt_sha256": digest((ROOT / "prompts/core.md").read_bytes()),
        "answer_schema_sha256": digest((PRIOR / "answer-only-schema-v1.json").read_bytes()),
        "connection_retry_limit": 1,
        "minimum_detectable_effect_within_judge_sd": v1["minimum_detectable_effect_within_judge_sd"],
        "gates": {"coverage_points": 2.0, "standardized_effect_dz": v1["minimum_detectable_effect_within_judge_sd"], "manual_repeated_material_error_blocks": True},
        "expected_calls": {"new_candidates": 60, "sol_judgments": 15, "opus_reviews": 0},
        "artifacts": {str(path.relative_to(ROOT)): digest(path.read_bytes()) for path in artifact_paths},
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "manifest": str(OUT.relative_to(ROOT)), "expected_calls": frozen["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()
