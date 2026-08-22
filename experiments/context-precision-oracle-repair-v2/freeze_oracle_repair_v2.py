"""Build and freeze the corrected-oracle playbook probe v2."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1 = ROOT / "experiments/context-precision-v1"
PRIOR = ROOT / "experiments/reg-b-casebook"
OUT = HERE / "freeze-manifest-v2.json"
PREFIX = "context-precision-oracle-repair-v2"
LANES = ("luna", "gemini", "deepseek")
ARMS = ("A_rules", "B_rules_playbook")
QUESTIONS = ("H1", "H2", "H3", "H4", "H5")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
    "deepseek": {"provider": "neuralwatt", "model": "deepseek-ai/DeepSeek-V4-Flash", "effort": "default"},
}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_prior_module():
    path = PRIOR / "run_playbook_full_v1.py"
    spec = importlib.util.spec_from_file_location("playbook_full_v1_oracle_repair", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load the prior casebook runner")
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


def block(lines: list[str], start: str, end: str) -> list[str]:
    first = lines.index(start)
    last = lines.index(end, first + 1)
    return lines[first:last]


def assert_markers(name: str, text: str, markers: list[str]) -> None:
    missing = [marker for marker in markers if marker not in text]
    if missing:
        raise RuntimeError(f"Corrected oracle {name} misses scored text: {missing}")


def write_corrected_sources() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    source_dir = HERE / "sources-v2/oracle"
    source_dir.mkdir(parents=True, exist_ok=True)

    full_2_path = V1 / "sources-v1/full/1002.2.txt"
    full_2 = full_2_path.read_text(encoding="utf-8").splitlines()
    selected_2 = [full_2[0], full_2[5], *block(full_2, "(c) Adverse action.", "(d) Age refers only to the age of natural persons and means the number of fully elapsed years from the date of an applicant's birth."), *block(full_2, "(e) Applicant means any person who requests or who has received an extension of credit from a creditor, and includes any person who is or may become contractually liable regarding an extension of credit. For purposes of § 1002.7(d), the term includes guarantors, sureties, endorsers, and similar parties.", "(g) Business credit refers to extensions of credit primarily for business or commercial (including agricultural) purposes, but excluding extensions of credit of the types described in § 1002.3(a)-(d).")]
    text_2 = "\n".join(selected_2) + "\n"
    assert_markers("1002.2", text_2, [
        "(i) A refusal to grant credit in substantially the amount or on substantially the terms requested in an application unless the creditor makes a counteroffer",
        "unless the creditor makes a counteroffer that is accepted by the applicant",
        "(f) Application means an oral or written request for an extension of credit",
        "A completed application means an application in connection with which a creditor has received all the information",
        "3. When an inquiry or prequalification request becomes an application.",
        "4. Examples of inquiries that are not applications.",
        "5. Examples of an application.",
        "6. Completed application - diligence requirement.",
    ])
    out_2 = source_dir / "1002.2.txt"
    out_2.write_text(text_2, encoding="utf-8")

    full_9_path = V1 / "sources-v1/full/1002.9.txt"
    full_9 = full_9_path.read_text(encoding="utf-8").splitlines()
    selected_9 = [full_9[0], *block(full_9, "Official interpretation", "(d) Oral notifications by small-volume creditors. In the case of a creditor that did not receive more than 150 applications during the preceding calendar year, the requirements of this section (including statements of specific reasons) are satisfied by oral notifications.")]
    text_9 = "\n".join(selected_9) + "\n"
    assert_markers("1002.9", text_9, [
        "5. Prequalification requests.",
        "(i) 30 days after receiving a completed application",
        "(ii) 30 days after taking adverse action on an incomplete application",
        "(iv) 90 days after notifying the applicant of a counteroffer if the applicant does not expressly accept or use the credit offered.",
        "(2) Content of notification when adverse action is taken.",
        "(ii) A disclosure of the applicant's right to a statement of specific reasons within 30 days",
        "(2) Statement of specific reasons.",
        "The regulation does not mandate that a specific number of reasons be disclosed",
        "(1) Notice alternatives. Within 30 days after receiving an application that is incomplete",
        "(i) Of action taken, in accordance with paragraph (a) of this section; or",
        "(ii) Of the incompleteness, in accordance with paragraph (c)(2) of this section.",
        "(2) Notice of incompleteness.",
        "(3) Oral request for information.",
    ])
    out_9 = source_dir / "1002.9.txt"
    out_9.write_text(text_9, encoding="utf-8")

    provenance = {
        "1002.2.txt": {
            "full_path": str(full_2_path.relative_to(ROOT)),
            "full_sha256": digest(full_2_path.read_bytes()),
            "selection": ["document heading", "definition preamble", "complete subsection (c)", "complete subsections (e) and (f)"],
        },
        "1002.9.txt": {
            "full_path": str(full_9_path.relative_to(ROOT)),
            "full_sha256": digest(full_9_path.read_bytes()),
            "selection": ["document heading", "general official interpretations", "complete subsections (a), (b), and (c)"],
        },
    }
    provenance_path = HERE / "source-selection-v2.json"
    provenance_path.write_text(json.dumps(provenance, indent=2) + "\n", encoding="utf-8")
    sources = []
    for source_id, path in (("2", out_2), ("9", out_9)):
        data = path.read_bytes()
        sources.append({"id": source_id, "name": source_id, "path": str(path.relative_to(ROOT)), "bytes": len(data), "sha256": digest(data)})
    return sources, provenance


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Experiment is already frozen")
    live_model_check()
    sources, provenance = write_corrected_sources()
    prior = load_prior_module()
    v1 = json.loads((V1 / "freeze-manifest-v1.json").read_text(encoding="utf-8"))

    schedule = {}
    for lane_index, lane in enumerate(LANES):
        for question_index, question in enumerate(QUESTIONS):
            a_first = (lane_index + question_index) % 2 == 0
            schedule[f"oracle:{lane}:{question}"] = {
                "candidate_order": list(ARMS if a_first else reversed(ARMS)),
                "candidate_a": ARMS[0] if a_first else ARMS[1],
                "candidate_b": ARMS[1] if a_first else ARMS[0],
            }

    artifact_paths = [
        HERE / "protocol-v2.md",
        Path(__file__),
        HERE / "run_oracle_repair_v2.py",
        HERE / "analyze_oracle_repair_v2.py",
        HERE / "source-selection-v2.json",
        V1 / "run_context_precision_v1.py",
        PRIOR / "run_playbook_full_v1.py",
        PRIOR / "matched-rule-summary-v2.md",
        PRIOR / "adverse-action-playbook-v1.md",
        ROOT / "prompts/core.md",
        PRIOR / "answer-only-schema-v1.json",
    ]
    frozen = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "On 2026-08-18 the user authorized a corrected-oracle run, asked this context to synthesize Sol, and reserved Opus for a separate run.",
        "hypothesis": "The rules-plus-playbook arm improves required-issue coverage at the corrected oracle dose.",
        "interpretation_limit": "This probe does not recover the failed three-dose causal comparison and must not be pooled with version 1.",
        "models": MODELS,
        "judge": JUDGE,
        "questions": {key: prior.QUESTIONS[key] for key in QUESTIONS},
        "checklists": {key: prior.CHECKLISTS[key] for key in QUESTIONS},
        "arms": list(ARMS),
        "doses": {"oracle": sources},
        "source_provenance": provenance,
        "schedule": schedule,
        "rules_sha256": digest((PRIOR / "matched-rule-summary-v2.md").read_bytes()),
        "playbook_sha256": digest((PRIOR / "adverse-action-playbook-v1.md").read_bytes()),
        "core_prompt_sha256": digest((ROOT / "prompts/core.md").read_bytes()),
        "answer_schema_sha256": digest((PRIOR / "answer-only-schema-v1.json").read_bytes()),
        "connection_retry_limit": 1,
        "minimum_detectable_effect_within_judge_sd": v1["minimum_detectable_effect_within_judge_sd"],
        "gates": {"coverage_points": 2.0, "standardized_effect_dz": v1["minimum_detectable_effect_within_judge_sd"], "manual_repeated_material_error_blocks": True},
        "expected_calls": {"new_candidates": 30, "sol_judgments": 15, "opus_reviews": 0},
        "artifacts": {str(path.relative_to(ROOT)): digest(path.read_bytes()) for path in artifact_paths},
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "manifest": str(OUT.relative_to(ROOT)), "source_bytes": {item["id"]: item["bytes"] for item in sources}, "expected_calls": frozen["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()

