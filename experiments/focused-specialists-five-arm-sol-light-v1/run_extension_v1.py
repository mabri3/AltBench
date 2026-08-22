"""Run the frozen one-lane Sol Light five-arm extension."""

from __future__ import annotations

import argparse
import importlib.util
import json
from dataclasses import replace
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT_DIR = ROOT / "experiments" / "focused-specialists-five-arm-v1"
PARENT_RUNNER = PARENT_DIR / "run_five_arm_v1.py"
DESIGN_PATH = HERE / "design-freeze-v1.json"
DRAFT_PATH = HERE / "draft-freeze-v1.json"
COMBINED_PATH = HERE / "combined-freeze-v1.json"
PREFIX = "focused-specialists-five-arm-sol-light-v1"
LANE = "sol_light"

spec = importlib.util.spec_from_file_location("sol_light_parent_runner", PARENT_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load parent runner")
PARENT = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PARENT)
BASE = PARENT.BASE
ACTIVE = PARENT.ACTIVE

PARENT.HERE = HERE
PARENT.ARTIFACT_ROOT = HERE / "run-v1"
PARENT.PREFIX = PREFIX
PARENT.LANES = (LANE,)
PARENT.MANIFEST_PATH = COMBINED_PATH


def sha256_bytes(value: bytes) -> str:
    return BASE.sha256_bytes(value)


def load_design() -> dict[str, Any]:
    design = json.loads(DESIGN_PATH.read_text(encoding="utf-8"))
    if design.get("version") != PREFIX:
        raise RuntimeError("Unexpected Sol Light design version")
    parent = PARENT.load_frozen.__globals__["MANIFEST_PATH"]
    # Validate the immutable parent through its own loader before using it.
    original_manifest = PARENT.MANIFEST_PATH
    original_prefix = PARENT.PREFIX
    try:
        PARENT.MANIFEST_PATH = PARENT_DIR / "freeze-manifest-v1.json"
        PARENT.PREFIX = "focused-specialists-five-arm-v1"
        PARENT.load_frozen()
    finally:
        PARENT.MANIFEST_PATH = original_manifest
        PARENT.PREFIX = original_prefix
    del parent
    for relative, expected in design["artifacts"].items():
        path = ROOT / relative
        if sha256_bytes(path.read_bytes()) != expected:
            raise RuntimeError(f"Frozen extension artifact changed: {relative}")
    for source in design["sources"]:
        if sha256_bytes((ROOT / source["raw_path"]).read_bytes()) != source["raw_sha256"]:
            raise RuntimeError(f"Frozen raw source changed: {source['id']}")
        if sha256_bytes((ROOT / source["text_path"]).read_bytes()) != source["sha256"]:
            raise RuntimeError(f"Frozen source changed: {source['id']}")
    for aid in design["internal_aids"].values():
        if sha256_bytes((ROOT / aid["path"]).read_bytes()) != aid["sha256"]:
            raise RuntimeError(f"Frozen aid changed: {aid['id']}")
    return design


def load_combined() -> dict[str, Any]:
    design = load_design()
    draft_freeze = json.loads(DRAFT_PATH.read_text(encoding="utf-8"))
    if draft_freeze.get("design_freeze_sha256") != sha256_bytes(DESIGN_PATH.read_bytes()):
        raise RuntimeError("Draft freeze does not match the design freeze")
    for draft in draft_freeze["drafts"].values():
        path = ROOT / draft["artifact_path"]
        if sha256_bytes(path.read_bytes()) != draft["sha256"]:
            raise RuntimeError(f"Frozen baseline changed: {draft['parent_cell_key']}")
    combined = {**design, "drafts": draft_freeze["drafts"]}
    COMBINED_PATH.write_text(json.dumps(combined, indent=2) + "\n", encoding="utf-8")
    return combined


def specialist_prompt(specialist: str) -> str:
    name = "challenge-instructions-v1.md" if specialist == "challenge" else "associate-instructions-v1.md"
    return (PARENT_DIR / name).read_text(encoding="utf-8")


PARENT.specialist_prompt = specialist_prompt


def baseline_key(matter: str) -> str:
    return f"{PREFIX}:{LANE}:{matter}:r2:baseline:A"


def baseline_manifest() -> Path:
    return HERE / "baseline-manifest-sol_light-v1.jsonl"


def run_baseline_call(matter: str, frozen: Mapping[str, Any]) -> dict[str, Any]:
    key = baseline_key(matter)
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "baseline",
        "lane": LANE,
        "matter_id": matter,
        "repetition": 2,
        "condition": "A",
    }
    BASE.append_manifest(baseline_manifest(), started)
    artifact_dir = HERE / "baseline-v1" / LANE / matter / "r2" / "A"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    baseline_sources = ACTIVE.rules_packet(frozen)
    rules_id = frozen["internal_aids"]["rules"]["id"]
    baseline_sources[rules_id] = replace(
        baseline_sources[rules_id],
        name=Path(frozen["internal_aids"]["rules"]["path"]).name,
    )
    messages = ACTIVE.stage_messages(
        question=frozen["matters"][matter]["question"],
        prompt=core,
        sources=baseline_sources,
        name="answer",
    )
    schema = json.loads((ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json").read_text(encoding="utf-8"))
    (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
    (artifact_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    try:
        result = BASE.build_model_client(BASE.model_choice(frozen, LANE)).call(messages, schema=schema)
        raw = result.text or ""
        parsed = BASE.parse_answer(raw)
        answer = parsed["answer"]
        (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
        (artifact_dir / "parsed-output.json").write_text(json.dumps(parsed, indent=2) + "\n", encoding="utf-8")
        if answer:
            (artifact_dir / "answer.md").write_text(answer, encoding="utf-8")
        record = {
            **started,
            "status": "answered" if answer else "no_answer",
            "schema_valid": parsed["schema_valid"],
            "parse_errors": parsed["parse_errors"],
            "answer_sha256": BASE.sha256_text(answer) if answer else None,
            "answer_words": len(answer.split()) if answer else 0,
            "metrics": dict(result.metrics),
            "diagnostics": list(result.diagnostics),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            **started,
            "status": "provider_error",
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    BASE.append_manifest(baseline_manifest(), record)
    print("BASELINE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_baselines(frozen: Mapping[str, Any]) -> None:
    state = BASE.manifest_state(baseline_manifest())
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        key = baseline_key(matter)
        prior = state.get(key)
        if prior and prior.get("status") in {"answered", "no_answer", "provider_error"}:
            print(f"SKIP {key} {prior['status']}", flush=True)
        elif prior:
            raise RuntimeError(f"Incomplete baseline cannot be retried: {key}")
        else:
            state[key] = run_baseline_call(matter, frozen)


def check_design(frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    packet = ACTIVE.rules_packet(frozen)
    if any(aid["id"] in packet for name, aid in frozen["internal_aids"].items() if name != "rules"):
        raise RuntimeError("Baseline packet contains a passive aid")
    print(json.dumps({
        "status": "PASS",
        "candidate": frozen["models"][LANE],
        "judge": frozen["judge"],
        "baseline_calls": 4,
        "specialist_calls": 16,
        "final_calls": 20,
        "judge_calls": 24,
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("baseline", "candidate", "judge"), default="baseline")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    if args.phase == "baseline":
        frozen = load_design()
        if args.check_only:
            check_design(frozen)
        else:
            run_baselines(frozen)
        return
    frozen = load_combined()
    PARENT.load_frozen = lambda: frozen
    if args.check_only:
        PARENT.check_only(LANE, frozen)
    elif args.phase == "candidate":
        PARENT.run_candidates(LANE, frozen)
    else:
        PARENT.run_judges(LANE, frozen)


if __name__ == "__main__":
    main()
