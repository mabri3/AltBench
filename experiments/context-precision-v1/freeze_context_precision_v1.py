"""Freeze the Context Dose Experiment v1 before any model call."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import statistics
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "freeze-manifest-v1.json"
PREFIX = "context-precision-v1"
PRIOR = ROOT / "experiments/reg-b-casebook"
TRANSFER = ROOT / "experiments/focused-rules-matched-budget-transfer-v1"
RUNS = ROOT / ".altbench/runs"
LANES = ("luna", "gemini", "deepseek")
DOSES = ("oracle", "original", "inflated")
ARMS = ("A_rules", "B_rules_playbook")
QUESTIONS = ("H1", "H2", "H3", "H4", "H5")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
    "deepseek": {"provider": "neuralwatt", "model": "deepseek-ai/DeepSeek-V4-Flash", "effort": "default"},
}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
INDEPENDENT_REVIEWER = {
    "provider": "antigravity", "model": "claude-opus-4-6-thinking", "effort": "high"
}


def digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def load_prior_module():
    path = PRIOR / "run_playbook_full_v1.py"
    spec = importlib.util.spec_from_file_location("playbook_full_v1", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load the prior runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def manifest_state(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        item = json.loads(line)
        result[item["cell_key"]] = item
    return result


def run_record(run_id: str) -> tuple[dict[str, Any], list[dict[str, Any]], str]:
    run_dir = RUNS / run_id
    snapshot = json.loads((run_dir / "starting-snapshot.json").read_text(encoding="utf-8"))
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text(encoding="utf-8").splitlines()]
    answer = (run_dir / "answer-raw-turn-0.md").read_text(encoding="utf-8")
    return snapshot, events, answer


def score(run_id: str) -> dict[str, float]:
    value = json.loads((RUNS / run_id / "judgment-turn-0.json").read_text(encoding="utf-8"))["revealed"]
    profile = value["profiles"]["raw"]
    return {
        "aggregate": float(value["aggregates"]["raw"]),
        "coverage": float(profile["material_issue_coverage"]["score"]),
    }


def source_spec(path: Path, source_id: str, name: str) -> dict[str, Any]:
    data = path.read_bytes()
    return {
        "id": source_id,
        "name": name,
        "path": str(path.relative_to(ROOT)),
        "bytes": len(data),
        "sha256": digest(data),
    }


def verify_live_models() -> None:
    with urllib.request.urlopen("http://127.0.0.1:8765/api/bootstrap", timeout=30) as response:
        bootstrap = json.load(response)
    providers = {item["name"]: item for item in bootstrap["providers"]}
    for selected in (*MODELS.values(), JUDGE, INDEPENDENT_REVIEWER):
        provider = providers.get(selected["provider"], {})
        if selected["model"] not in provider.get("models", []):
            raise RuntimeError(f"Exact live model unavailable: {selected}")
        if selected["effort"] not in provider.get("efforts", []):
            raise RuntimeError(f"Exact live effort unavailable: {selected}")


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Experiment is already frozen")
    verify_live_models()
    prior = load_prior_module()

    source_manifest = json.loads((HERE / "sources-v1/sources-manifest-v1.json").read_text())
    oracle = [
        source_spec(HERE / "sources-v1/oracle/1002.9.txt", "9", "9"),
        source_spec(HERE / "sources-v1/oracle/1002.2.txt", "2", "2"),
    ]
    original_files = [
        HERE / "sources-v1/full/1002.9.txt",
        HERE / "sources-v1/full/1002.2.txt",
    ]
    for path in original_files:
        if digest(path.read_bytes()) not in source_manifest[path.stem]["sha256"].values():
            raise RuntimeError(f"Source manifest mismatch: {path}")
    for item in oracle:
        oracle_lines = (ROOT / item["path"]).read_text().splitlines()
        full_lines = (HERE / f"sources-v1/full/{Path(item['path']).name}").read_text().splitlines()
        position = 0
        for line in oracle_lines:
            try:
                position = full_lines.index(line, position) + 1
            except ValueError as exc:
                raise RuntimeError(f"Oracle line not found verbatim in original: {line!r}") from exc

    transfer = json.loads((TRANSFER / "freeze-manifest-v1.json").read_text())
    inflated = []
    for item in transfer["sources"]:
        path = ROOT / item["text_path"]
        if digest(path.read_bytes()) != item["sha256"]:
            raise RuntimeError(f"Inflated source changed: {path}")
        inflated.append(source_spec(path, item["id"], item["name"]))

    controls: dict[str, Any] = {}
    deltas: dict[str, list[float]] = {"aggregate": [], "coverage": []}
    for lane in LANES:
        state = manifest_state(PRIOR / f"playbook-full-manifest-{lane}-v1.jsonl")
        for question in QUESTIONS:
            for repetition in (1, 2):
                pair_scores = {}
                for arm in ARMS:
                    key = f"{lane}:{question}:r{repetition}:{arm}"
                    item = state.get(key)
                    if not item or item.get("status") != "complete":
                        raise RuntimeError(f"Missing completed control: {key}")
                    snapshot, events, answer = run_record(item["run_id"])
                    raw_call = next(e for e in events if e.get("type") == "model_call" and e.get("arm") == "raw")
                    if snapshot["model"] != MODELS[lane]:
                        raise RuntimeError(f"Control model mismatch: {key}")
                    pair_scores[arm] = score(item["run_id"])
                    if repetition == 1:
                        controls[f"{lane}:{question}:{arm}"] = {
                            "run_id": item["run_id"],
                            "answer_sha256": digest(answer.encode()),
                            "message_sha256": digest(json.dumps(raw_call["messages"], sort_keys=True).encode()),
                            "source_sha256": [source["sha256"] for source in snapshot["sources"]],
                            "prompt_sha256": {name: value["sha256"] for name, value in snapshot["prompts"].items()},
                        }
                for metric in deltas:
                    deltas[metric].append(pair_scores[ARMS[1]][metric] - pair_scores[ARMS[0]][metric])

    dispersion = {name: statistics.stdev(values) for name, values in deltas.items()}
    # Normal approximation: two-sided alpha .05, 80% power, paired n=15.
    mde_standard_deviations = (1.959964 + 0.841621) / math.sqrt(15)

    schedule: dict[str, Any] = {}
    for dose_index, dose in enumerate(DOSES):
        for lane_index, lane in enumerate(LANES):
            for question_index, question in enumerate(QUESTIONS):
                key = f"{dose}:{lane}:{question}"
                a_first = (dose_index + lane_index + question_index) % 2 == 0
                schedule[key] = {
                    "candidate_order": list(ARMS if a_first else reversed(ARMS)),
                    "candidate_a": ARMS[0] if a_first else ARMS[1],
                    "candidate_b": ARMS[1] if a_first else ARMS[0],
                }

    artifact_paths = [
        HERE / "run-experiment-prompt-v1.md",
        HERE / "sources-v1/sources-manifest-v1.json",
        PRIOR / "run_playbook_full_v1.py",
        PRIOR / "matched-rule-summary-v2.md",
        PRIOR / "adverse-action-playbook-v1.md",
        ROOT / "prompts/core.md",
        ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json",
        Path(__file__),
        HERE / "run_context_precision_v1.py",
        HERE / "analyze_context_precision_v1.py",
    ]
    frozen_at = datetime.now(UTC).isoformat().replace("+00:00", "Z")
    manifest = {
        "version": PREFIX,
        "frozen_at": frozen_at,
        "authorization": "User explicitly instructed this context to run run-experiment-prompt-v1.md on 2026-08-18.",
        "hypothesis": "The playbook B-A effect is largest at oracle dose and smallest at inflated dose.",
        "models": MODELS,
        "judge": JUDGE,
        "independent_reviewer": INDEPENDENT_REVIEWER,
        "questions": {key: prior.QUESTIONS[key] for key in QUESTIONS},
        "checklists": {key: prior.CHECKLISTS[key] for key in QUESTIONS},
        "arms": list(ARMS),
        "doses": {
            "oracle": oracle,
            "original": {"reused_controls": True, "terminal_newline_only_copy_difference": True},
            "inflated": inflated,
        },
        "controls": controls,
        "schedule": schedule,
        "rules_sha256": prior.EXPECTED_LOCAL_HASHES["matched-rule-summary-v2.md"],
        "playbook_sha256": prior.EXPECTED_LOCAL_HASHES["adverse-action-playbook-v1.md"],
        "core_prompt_sha256": prior.EXPECTED_PROMPT_HASHES["core"],
        "answer_schema_sha256": digest((ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json").read_bytes()),
        "word_limit": None,
        "connection_retry_limit": 1,
        "prior_delta_dispersion": dispersion,
        "minimum_detectable_effect_within_judge_sd": mde_standard_deviations,
        "gates": {
            "coverage_points": 2.0,
            "per_cell_sign_counts": True,
            "standardized_effect": True,
            "citation_rate_differences": ["unresolvable", "outside_supplied"],
            "below_mde_is_null": True,
            "predicted_monotone_order": ["oracle", "original", "inflated"],
            "raw_aggregate_point_gate": False,
        },
        "expected_calls": {"new_candidates": 60, "sol_judgments": 45, "independent_reviews": 45},
        "artifacts": {str(path.relative_to(ROOT)): digest(path.read_bytes()) for path in artifact_paths},
    }
    OUT.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "manifest": str(OUT.relative_to(ROOT)), "mde_sd": mde_standard_deviations, "expected_calls": manifest["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()
