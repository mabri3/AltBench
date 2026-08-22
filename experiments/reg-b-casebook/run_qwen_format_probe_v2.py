"""Run the frozen version 2 18-cell Qwen structure and format probe."""

from __future__ import annotations

import argparse
import copy
import json
import tomllib
from pathlib import Path
from typing import Any

from altbench.contracts import SourceInput
from altbench.sources import DirectSourceLoader

from run_playbook_full_v1 import (
    AUTHORITY_SOURCES,
    CHECKLISTS,
    OUT_DIR,
    QUESTIONS,
    TEMP_HARNESS,
    append_manifest,
    manifest_state,
    request,
    sha256_text,
    wait_for_run,
)
from run_playbook_repair_v2 import resolved_judge_prompt
from validate_qwen_format_sources_v1 import main as validate_source_identity


ROOT = Path(__file__).resolve().parents[2]
QWEN_MODEL = {
    "provider": "neuralwatt",
    "model": "qwen3.6-35b",
    "effort": "default",
}
EXPECTED_MODEL = dict(QWEN_MODEL)
MODEL_ID = "qwen3.6-35b"
CELL_PREFIX = "qwen-v2"
LANE = "qwen"
CHECK_LABEL = "Qwen format-probe v2"

LOCAL_FILES = {
    "matched-rule-summary-v2.md": OUT_DIR / "matched-rule-summary-v2.md",
    "casebook-v2.md": OUT_DIR / "casebook-v2.md",
    "adverse-action-playbook-v2.md": OUT_DIR / "adverse-action-playbook-v2.md",
    "adverse-action-playbook-schema-md-v1.md":
        OUT_DIR / "adverse-action-playbook-schema-md-v1.md",
    "adverse-action-playbook-schema-xml-v1.md":
        OUT_DIR / "adverse-action-playbook-schema-xml-v1.md",
}
EXPECTED_LOCAL_HASHES = {
    "matched-rule-summary-v2.md":
        "865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e",
    "casebook-v2.md":
        "4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f",
    "adverse-action-playbook-v2.md":
        "074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a",
    "adverse-action-playbook-schema-md-v1.md":
        "7ae39cb1076c48b4d78be8384691794e832db036fc13204b564d8758d1d565f6",
    "adverse-action-playbook-schema-xml-v1.md":
        "06b58b8a0046a71cb453859710fca7d9628b2b844a02517127af360545ce190d",
}

PROMPT_PATHS = {
    "core": ROOT / "prompts/core.md",
    "analyze": ROOT / "prompts/analyze.md",
    "research": ROOT / "prompts/research.md",
    "judge": ROOT / "prompts/judge.md",
    "harness": ROOT / "config/harness.toml",
}
EXPECTED_PROMPT_HASHES = {
    "core": "32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e",
    "analyze": "908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993",
    "research": "46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c",
    "judge": "fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb",
    "harness": "110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286",
}
EXPECTED_JUDGE_HASHES = {
    "H2": "8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c",
    "H5": "9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839",
    "H6": "d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb",
}

TREATMENT_FILES = {
    "A_current_markdown": [
        "matched-rule-summary-v2.md",
        "casebook-v2.md",
        "adverse-action-playbook-v2.md",
    ],
    "B_schema_markdown": [
        "matched-rule-summary-v2.md",
        "casebook-v2.md",
        "adverse-action-playbook-schema-md-v1.md",
    ],
    "C_schema_xml": [
        "matched-rule-summary-v2.md",
        "casebook-v2.md",
        "adverse-action-playbook-schema-xml-v1.md",
    ],
}

BLOCK_ORDER = [
    ("H2", 1, ["A_current_markdown", "B_schema_markdown", "C_schema_xml"]),
    ("H5", 1, ["B_schema_markdown", "C_schema_xml", "A_current_markdown"]),
    ("H6", 1, ["C_schema_xml", "A_current_markdown", "B_schema_markdown"]),
    ("H2", 2, ["C_schema_xml", "B_schema_markdown", "A_current_markdown"]),
    ("H5", 2, ["A_current_markdown", "C_schema_xml", "B_schema_markdown"]),
    ("H6", 2, ["B_schema_markdown", "A_current_markdown", "C_schema_xml"]),
]
EXPECTED_BLOCK_ORDER = copy.deepcopy(BLOCK_ORDER)

MANIFEST = OUT_DIR / "qwen-format-probe-manifest-v2.jsonl"
LOG = OUT_DIR / "qwen-format-probe-v2.log"


def cells() -> list[tuple[str, int, str]]:
    return [
        (question_id, repetition, treatment)
        for question_id, repetition, treatments in BLOCK_ORDER
        for treatment in treatments
    ]


def emit(message: str) -> None:
    print(message, flush=True)
    with LOG.open("a") as handle:
        handle.write(message + "\n")


def verify_local_freeze() -> tuple[dict[str, str], dict[str, str]]:
    validate_source_identity()
    local_sources = {name: path.read_text() for name, path in LOCAL_FILES.items()}
    source_hashes = {name: sha256_text(text) for name, text in local_sources.items()}
    if source_hashes != EXPECTED_LOCAL_HASHES:
        raise RuntimeError(f"Local source hash mismatch: {source_hashes}")

    prompt_baseline = {name: path.read_text() for name, path in PROMPT_PATHS.items()}
    prompt_hashes = {name: sha256_text(text) for name, text in prompt_baseline.items()}
    if prompt_hashes != EXPECTED_PROMPT_HASHES:
        raise RuntimeError(f"Saved prompt hash mismatch: {prompt_hashes}")
    judge_hashes = {
        question_id: sha256_text(
            resolved_judge_prompt(prompt_baseline["judge"], question_id)
        )
        for question_id in ("H2", "H5", "H6")
    }
    if judge_hashes != EXPECTED_JUDGE_HASHES:
        raise RuntimeError(f"Resolved judge prompt hash mismatch: {judge_hashes}")
    if QWEN_MODEL != EXPECTED_MODEL or QWEN_MODEL["model"] != MODEL_ID:
        raise RuntimeError(f"Candidate identity mismatch: {QWEN_MODEL}")
    if "fast" in QWEN_MODEL["model"].lower():
        raise RuntimeError("Reasoning-disabled Qwen Fast is not permitted")
    if BLOCK_ORDER != EXPECTED_BLOCK_ORDER or len(cells()) != 18:
        raise RuntimeError(f"Frozen cell order mismatch: {BLOCK_ORDER}")
    if any(question_id not in {"H2", "H5", "H6"} for question_id, _, _ in cells()):
        raise RuntimeError("Unexpected question in frozen cells")

    harness = tomllib.loads(TEMP_HARNESS)
    if harness.get("stages") != ["builtin:answer"]:
        raise RuntimeError("Temporary Harness must contain only Answer")
    if harness.get("carry_stage_notes") is not False:
        raise RuntimeError("Stage-note carry must be disabled")
    if harness.get("memory", {}).get("strategy") != "full_context":
        raise RuntimeError("Memory must be full_context")
    if harness.get("research", {}).get("transports") != []:
        raise RuntimeError("Research transports must be disabled")
    if "plugins" in harness or "workspace" in harness:
        raise RuntimeError("Plugins and Workspace must be absent")
    if sha256_text(TEMP_HARNESS) != (
        "7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a"
    ):
        raise RuntimeError("Temporary Harness hash mismatch")
    return local_sources, prompt_baseline


def verify_live_model(bootstrap: dict[str, Any]) -> None:
    provider = next(
        (item for item in bootstrap["providers"] if item.get("name") == "neuralwatt"),
        None,
    )
    if provider is None:
        raise RuntimeError("NeuralWatt is absent from the live provider catalog")
    if MODEL_ID not in provider.get("models", []):
        raise RuntimeError(f"The exact {MODEL_ID} model is absent")
    if "default" not in provider.get("efforts", []):
        raise RuntimeError("NeuralWatt default effort is absent")



AUTHORITY_HASHES = [
    "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
    "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
]


def verify_source_preflight() -> None:
    loader = DirectSourceLoader()
    actual = [
        loader.load(SourceInput(kind="url", value=source["value"])).sha256
        for source in AUTHORITY_SOURCES
    ]
    if actual != AUTHORITY_HASHES:
        raise RuntimeError(f"Live authority source hash mismatch: {actual}")


def sources_for(treatment: str, local_sources: dict[str, str]) -> list[dict[str, str]]:
    sources = copy.deepcopy(AUTHORITY_SOURCES)
    sources.extend(
        {"kind": "local_text", "name": name, "value": local_sources[name]}
        for name in TREATMENT_FILES[treatment]
    )
    return sources


def raw_scores(evaluation: dict[str, Any]) -> tuple[Any, Any]:
    """Read Raw scores from both the earlier and current evaluation shapes."""
    raw_result = evaluation.get("raw") or {}
    aggregate = raw_result.get("aggregate")
    dimensions = raw_result.get("dimensions")
    if aggregate is None:
        aggregate = (evaluation.get("aggregates") or {}).get("raw")
    if dimensions is None:
        profile = (evaluation.get("profiles") or {}).get("raw") or {}
        dimensions = {
            name: item.get("score")
            for name, item in profile.items()
            if isinstance(item, dict) and isinstance(item.get("score"), (int, float))
        } or None
    return aggregate, dimensions


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    local_sources, local_prompts = verify_local_freeze()
    if args.check_only:
        print(f"PASS: 18 frozen {CHECK_LABEL} cells")
        return

    verify_source_preflight()
    emit("PREFLIGHT exact model catalog and both frozen CFPB sources are reachable")
    bootstrap = request("GET", "/bootstrap")
    verify_live_model(bootstrap)
    prompt_baseline = copy.deepcopy(bootstrap["prompts"])
    live_prompt_hashes = {
        name: sha256_text(prompt_baseline[name]) for name in EXPECTED_PROMPT_HASHES
    }
    if live_prompt_hashes != EXPECTED_PROMPT_HASHES:
        raise RuntimeError(f"Live prompt baseline hash mismatch: {live_prompt_hashes}")
    if any(prompt_baseline[name] != local_prompts[name] for name in local_prompts):
        raise RuntimeError("Live prompt content differs from the saved prompt files")

    prior = manifest_state(MANIFEST)
    terminal = {"complete", "no_answer", "evaluation_error"}
    for index, (question_id, repetition, treatment) in enumerate(cells(), start=1):
        cell_key = f"{CELL_PREFIX}:{question_id}:r{repetition}:{treatment}"
        old = prior.get(cell_key)
        if old and old["status"] in terminal:
            emit(f"SKIP {index:02d}/18 {cell_key} {old.get('run_id')}")
            continue

        if old and old["status"] == "started":
            run_id = old["run_id"]
            emit(f"RESUME {index:02d}/18 {cell_key} {run_id}")
        else:
            prompts = copy.deepcopy(prompt_baseline)
            prompts["harness"] = TEMP_HARNESS
            prompts["judge"] = resolved_judge_prompt(
                prompt_baseline["judge"], question_id
            )
            payload = {
                "question": QUESTIONS[question_id],
                "sources": sources_for(treatment, local_sources),
                "model": QWEN_MODEL,
                "prompts": prompts,
                "prompt_baseline": prompt_baseline,
            }
            started = request("POST", "/runs", payload)
            run_id = started["run_id"]
            append_manifest(MANIFEST, {
                "cell_key": cell_key,
                "status": "started",
                "lane": LANE,
                "question": question_id,
                "repetition": repetition,
                "treatment": treatment,
                "run_id": run_id,
            })
            emit(f"START {index:02d}/18 {cell_key} {run_id}")

        answered = wait_for_run(run_id, evaluated=False)
        raw_status = (answered.get("raw") or {}).get("status")
        staged_status = (answered.get("staged") or {}).get("status")
        evaluation_status = (answered.get("evaluation") or {}).get("status")
        if evaluation_status not in {"complete", "error"} and (
            raw_status == "answered" or staged_status == "answered"
        ):
            request("POST", f"/runs/{run_id}/evaluate", {})
            answered = wait_for_run(run_id, evaluated=True)
            evaluation_status = (answered.get("evaluation") or {}).get("status")

        if raw_status != "answered":
            status = "no_answer"
        elif evaluation_status != "complete":
            status = "evaluation_error"
        else:
            status = "complete"
        evaluation = answered.get("evaluation") or {}
        aggregate, dimensions = raw_scores(evaluation)
        record: dict[str, Any] = {
            "cell_key": cell_key,
            "status": status,
            "lane": LANE,
            "question": question_id,
            "repetition": repetition,
            "treatment": treatment,
            "run_id": run_id,
            "raw_status": raw_status,
            "staged_status": staged_status,
            "evaluation_status": evaluation_status,
            "aggregate": aggregate,
            "dimensions": dimensions,
        }
        append_manifest(MANIFEST, record)
        prior[cell_key] = record
        emit("DONE " + json.dumps(record, sort_keys=True))
        if index in {6, 12, 18}:
            emit(f"GROUP_COMPLETE cells={index}/18")

    final = manifest_state(MANIFEST)
    complete = sum(record["status"] == "complete" for record in final.values())
    emit(f"LANE_COMPLETE {CELL_PREFIX} complete={complete}/18")


if __name__ == "__main__":
    main()
