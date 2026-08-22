"""Run the frozen Gemma 4 31B raw-baseline extension."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
PARENT_RUNNER = ROOT / "experiments" / "sol-light-raw-baseline-v1" / "run_raw_baseline_v1.py"
VERSION = "gemma-raw-baseline-v1"
CANDIDATE_MANIFEST = HERE / "candidate-manifest-v1.jsonl"
JUDGE_MANIFEST = HERE / "judge-manifest-v1.jsonl"
ARTIFACT_ROOT = HERE / "run-v1" / "gemma"

spec = importlib.util.spec_from_file_location("gemma_raw_parent", PARENT_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load raw-baseline parent runner")
PARENT = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PARENT)
BASE = PARENT.BASE
ACTIVE = PARENT.ACTIVE


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen.get("version") != VERSION:
        raise RuntimeError("Unexpected Gemma raw-baseline version")
    for relative, expected in frozen["artifacts"].items():
        path = ROOT / relative
        if BASE.sha256_bytes(path.read_bytes()) != expected:
            raise RuntimeError(f"Frozen artifact changed: {relative}")
    if BASE.sha256_bytes((ROOT / frozen["parent_freeze"]).read_bytes()) != frozen["parent_freeze_sha256"]:
        raise RuntimeError("Sol parent freeze changed")
    for source in frozen["sources"]:
        if BASE.sha256_bytes((ROOT / source["raw_path"]).read_bytes()) != source["raw_sha256"]:
            raise RuntimeError(f"Frozen raw authority changed: {source['id']}")
        if BASE.sha256_bytes((ROOT / source["text_path"]).read_bytes()) != source["sha256"]:
            raise RuntimeError(f"Frozen authority changed: {source['id']}")
    rules = frozen["internal_aids"]["rules"]
    if BASE.sha256_bytes((ROOT / rules["path"]).read_bytes()) != rules["sha256"]:
        raise RuntimeError("Frozen rules changed")
    for matter, record in frozen["sol_references"].items():
        if BASE.sha256_bytes((ROOT / record["artifact_path"]).read_bytes()) != record["sha256"]:
            raise RuntimeError(f"Frozen Sol raw answer changed: {matter}")
    return frozen


def candidate_key(matter: str) -> str:
    return f"{VERSION}:gemma:{matter}:G0"


def judge_key(matter: str) -> str:
    return f"{VERSION}:gemma:{matter}:judge:G0-SOL-B0"


def candidate_call(matter: str, frozen: Mapping[str, Any]) -> dict[str, Any]:
    key = candidate_key(matter)
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "raw",
        "lane": "gemma",
        "matter_id": matter,
        "condition": "G0",
        "source_ids": [],
    }
    BASE.append_manifest(CANDIDATE_MANIFEST, started)
    artifact_dir = ARTIFACT_ROOT / matter / "G0"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    messages = ACTIVE.stage_messages(
        question=frozen["matters"][matter]["question"],
        prompt=core,
        sources={},
        name="answer",
    )
    serialized = json.dumps(messages, ensure_ascii=False)
    forbidden = [source["id"] for source in frozen["sources"]]
    forbidden += [source["final_url"] for source in frozen["sources"]]
    forbidden += [frozen["internal_aids"]["rules"]["id"], frozen["internal_aids"]["rules"]["name"]]
    leaked = [item for item in forbidden if item and item in serialized]
    if leaked:
        raise RuntimeError(f"Gemma raw context leaked legal material: {leaked}")
    schema = json.loads((ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json").read_text(encoding="utf-8"))
    (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
    (artifact_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    try:
        result = BASE.build_model_client(BASE.model_choice(frozen, "gemma")).call(messages, schema=schema)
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
    BASE.append_manifest(CANDIDATE_MANIFEST, record)
    print("CANDIDATE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def answers_for(matter: str, frozen: Mapping[str, Any], state: Mapping[str, Mapping[str, Any]]) -> tuple[dict[str, str], dict[str, str]]:
    gemma_record = state.get(candidate_key(matter))
    if not gemma_record or gemma_record.get("status") != "answered":
        raise RuntimeError(f"Usable Gemma answer missing: {matter}")
    gemma_path = ROOT / gemma_record["artifact_dir"] / "answer.md"
    gemma = gemma_path.read_text(encoding="utf-8")
    if BASE.sha256_text(gemma) != gemma_record["answer_sha256"]:
        raise RuntimeError(f"Gemma answer changed: {matter}")
    sol_record = frozen["sol_references"][matter]
    sol = (ROOT / sol_record["artifact_path"]).read_text(encoding="utf-8")
    if BASE.sha256_text(sol) != sol_record["sha256"]:
        raise RuntimeError(f"Sol answer changed: {matter}")
    return {"G0": gemma, "SOL-B0": sol}, {"G0": gemma_record["answer_sha256"], "SOL-B0": sol_record["sha256"]}


def judge_call(matter: str, frozen: Mapping[str, Any], state: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    key = judge_key(matter)
    answers, hashes = answers_for(matter, frozen, state)
    labels = frozen["judge_pairs"][matter]
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "judge",
        "lane": "gemma",
        "matter_id": matter,
        "contrast": "G0-SOL-B0",
        "numerator": "G0",
        "denominator": "SOL-B0",
        "mapping": labels,
        "answer_sha256": hashes,
    }
    BASE.append_manifest(JUDGE_MANIFEST, started)
    artifact_dir = ARTIFACT_ROOT / matter / "judge" / "G0-SOL-B0"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = PARENT.judge_prompt(frozen, matter, answers, labels)
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        runner = BASE.CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = runner(prompt, artifact_dir)
        candidates = raw.get("candidates")
        if not isinstance(candidates, Mapping):
            raise ValueError("Judge returned no candidates object")
        profiles = {
            condition: BASE.normalize_profile(candidates.get(label))
            for label, condition in labels.items()
        }
        record = {
            **started,
            "status": "complete",
            "profiles": profiles,
            "comparison": str(raw.get("comparison", "")),
            "judge_latency_ms": diagnostics.get("latency_ms"),
            "judge_usage": diagnostics.get("usage", {}),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            **started,
            "status": "judge_error",
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    BASE.append_manifest(JUDGE_MANIFEST, record)
    print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_candidates(frozen: Mapping[str, Any]) -> None:
    state = BASE.manifest_state(CANDIDATE_MANIFEST)
    for matter in frozen["matters"]:
        key = candidate_key(matter)
        prior = state.get(key)
        if prior and prior.get("status") in {"answered", "no_answer", "provider_error"}:
            print(f"SKIP {key} {prior['status']}", flush=True)
        elif prior:
            raise RuntimeError(f"Incomplete Gemma call cannot be retried: {key}")
        else:
            state[key] = candidate_call(matter, frozen)


def run_judges(frozen: Mapping[str, Any]) -> None:
    candidates = BASE.manifest_state(CANDIDATE_MANIFEST)
    state = BASE.manifest_state(JUDGE_MANIFEST)
    for matter in frozen["matters"]:
        key = judge_key(matter)
        prior = state.get(key)
        if prior and prior.get("status") in {"complete", "judge_error"}:
            print(f"SKIP {key} {prior['status']}", flush=True)
        elif prior:
            raise RuntimeError(f"Incomplete judge cannot be retried: {key}")
        else:
            state[key] = judge_call(matter, frozen, candidates)


def check_only(frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    matter = next(iter(frozen["matters"]))
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    messages = ACTIVE.stage_messages(question=frozen["matters"][matter]["question"], prompt=core, sources={}, name="answer")
    serialized = json.dumps(messages, ensure_ascii=False)
    forbidden = [source["id"] for source in frozen["sources"]]
    forbidden += [frozen["internal_aids"]["rules"]["id"]]
    if any(item in serialized for item in forbidden):
        raise RuntimeError("Gemma raw preflight found legal packet content")
    print(json.dumps({
        "status": "PASS",
        "candidate": frozen["models"]["gemma"],
        "judge": frozen["judge"],
        "candidate_calls": 4,
        "judge_calls": 4,
        "raw_source_ids": [],
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("candidate", "judge"), default="candidate")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = load_frozen()
    if args.check_only:
        check_only(frozen)
    elif args.phase == "candidate":
        run_candidates(frozen)
    else:
        run_judges(frozen)


if __name__ == "__main__":
    main()

