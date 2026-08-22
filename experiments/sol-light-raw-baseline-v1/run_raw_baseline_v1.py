"""Run the frozen Sol Light raw-baseline ladder."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
PARENT_RUNNER = ROOT / "experiments" / "focused-specialists-five-arm-sol-light-v1" / "run_extension_v1.py"
VERSION = "sol-light-raw-baseline-v1"
RAW_MANIFEST = HERE / "raw-manifest-v1.jsonl"
JUDGE_MANIFEST = HERE / "judge-manifest-v1.jsonl"
ARTIFACT_ROOT = HERE / "run-v1" / "sol_light"

spec = importlib.util.spec_from_file_location("raw_baseline_parent", PARENT_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load Sol Light parent runner")
PARENT = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PARENT)
BASE = PARENT.BASE
ACTIVE = PARENT.ACTIVE


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen.get("version") != VERSION:
        raise RuntimeError("Unexpected raw-baseline version")
    for relative, expected in frozen["artifacts"].items():
        path = ROOT / relative
        if BASE.sha256_bytes(path.read_bytes()) != expected:
            raise RuntimeError(f"Frozen artifact changed: {relative}")
    if BASE.sha256_bytes((ROOT / frozen["parent_freeze"]).read_bytes()) != frozen["parent_freeze_sha256"]:
        raise RuntimeError("Parent freeze changed")
    for source in frozen["sources"]:
        if BASE.sha256_bytes((ROOT / source["raw_path"]).read_bytes()) != source["raw_sha256"]:
            raise RuntimeError(f"Frozen raw authority changed: {source['id']}")
        if BASE.sha256_bytes((ROOT / source["text_path"]).read_bytes()) != source["sha256"]:
            raise RuntimeError(f"Frozen authority changed: {source['id']}")
    rules = frozen["internal_aids"]["rules"]
    if BASE.sha256_bytes((ROOT / rules["path"]).read_bytes()) != rules["sha256"]:
        raise RuntimeError("Frozen rules changed")
    for key, record in frozen["references"].items():
        if BASE.sha256_bytes((ROOT / record["artifact_path"]).read_bytes()) != record["sha256"]:
            raise RuntimeError(f"Frozen reference answer changed: {key}")
    return frozen


def raw_key(matter: str) -> str:
    return f"{VERSION}:sol_light:{matter}:B0"


def judge_key(matter: str, contrast: str) -> str:
    return f"{VERSION}:sol_light:{matter}:judge:{contrast}"


def raw_call(matter: str, frozen: Mapping[str, Any]) -> dict[str, Any]:
    key = raw_key(matter)
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "raw",
        "lane": "sol_light",
        "matter_id": matter,
        "condition": "B0",
        "source_ids": [],
    }
    BASE.append_manifest(RAW_MANIFEST, started)
    artifact_dir = ARTIFACT_ROOT / matter / "B0"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    messages = ACTIVE.stage_messages(
        question=frozen["matters"][matter]["question"],
        prompt=core,
        sources={},
        name="answer",
    )
    serialized = json.dumps(messages, ensure_ascii=False)
    forbidden = [
        source["id"] for source in frozen["sources"]
    ] + [
        source["final_url"] for source in frozen["sources"]
    ] + [
        frozen["internal_aids"]["rules"]["id"],
        frozen["internal_aids"]["rules"]["name"],
    ]
    leaked = [item for item in forbidden if item and item in serialized]
    if leaked:
        raise RuntimeError(f"Raw context leaked frozen legal material: {leaked}")
    schema = json.loads((ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json").read_text(encoding="utf-8"))
    (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
    (artifact_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    try:
        result = BASE.build_model_client(BASE.model_choice(frozen, "sol_light")).call(messages, schema=schema)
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
    BASE.append_manifest(RAW_MANIFEST, record)
    print("RAW_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def answer_for(condition: str, matter: str, frozen: Mapping[str, Any], raw_state: Mapping[str, Mapping[str, Any]]) -> tuple[str, str]:
    if condition == "B0":
        record = raw_state.get(raw_key(matter))
        if not record or record.get("status") != "answered":
            raise RuntimeError(f"Usable raw answer missing: {matter}")
        path = ROOT / record["artifact_dir"] / "answer.md"
        answer = path.read_text(encoding="utf-8")
        expected = record["answer_sha256"]
    else:
        record = frozen["references"][f"{matter}:{condition}"]
        path = ROOT / record["artifact_path"]
        answer = path.read_text(encoding="utf-8")
        expected = record["sha256"]
    if BASE.sha256_text(answer) != expected:
        raise RuntimeError(f"Answer hash changed: {matter}:{condition}")
    return answer, expected


def judge_prompt(frozen: Mapping[str, Any], matter: str, answers: Mapping[str, str], labels: Mapping[str, str]) -> str:
    base = ACTIVE.resolved_judge_prompt(frozen, matter)
    primary = "\n".join(f"- {source['name']}: {source['final_url']}" for source in frozen["sources"])
    rules = frozen["internal_aids"]["rules"]
    candidates = "\n\n".join(
        f"{label.replace('_', ' ').title()}:\n{answers[condition]}"
        for label, condition in labels.items()
    )
    return "\n\n".join((
        base,
        f"Question:\n{frozen['matters'][matter]['question']}",
        "Evaluator authority:\n" + primary,
        f"Evaluator matched-rule aid:\n- {rules['name']} ({rules['id']})\nThe aid is evaluator context, not primary authority.",
        "Candidate source access may differ. Do not infer access, model, condition, or harness identity. Score only what each answer actually says. Verify its legal claims against the evaluator materials.",
        candidates,
        "Score only the neutral candidate labels. Do not reveal the arm mapping.",
    ))


def judge_call(matter: str, contrast: Mapping[str, str], frozen: Mapping[str, Any], raw_state: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    contrast_id = contrast["id"]
    key = judge_key(matter, contrast_id)
    mapping = frozen["judge_pairs"][f"{matter}:{contrast_id}"]
    conditions = (contrast["numerator"], contrast["denominator"])
    answers: dict[str, str] = {}
    hashes: dict[str, str] = {}
    for condition in conditions:
        answers[condition], hashes[condition] = answer_for(condition, matter, frozen, raw_state)
    labels = {label: condition for label, condition in mapping.items()}
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "judge",
        "lane": "sol_light",
        "matter_id": matter,
        "contrast": contrast_id,
        "numerator": contrast["numerator"],
        "denominator": contrast["denominator"],
        "mapping": labels,
        "answer_sha256": hashes,
    }
    BASE.append_manifest(JUDGE_MANIFEST, started)
    artifact_dir = ARTIFACT_ROOT / matter / "judge" / contrast_id
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = judge_prompt(frozen, matter, answers, labels)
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


def run_raw(frozen: Mapping[str, Any]) -> None:
    state = BASE.manifest_state(RAW_MANIFEST)
    for matter in frozen["matters"]:
        key = raw_key(matter)
        prior = state.get(key)
        if prior and prior.get("status") in {"answered", "no_answer", "provider_error"}:
            print(f"SKIP {key} {prior['status']}", flush=True)
        elif prior:
            raise RuntimeError(f"Incomplete raw call cannot be retried: {key}")
        else:
            state[key] = raw_call(matter, frozen)


def run_judges(frozen: Mapping[str, Any]) -> None:
    raw_state = BASE.manifest_state(RAW_MANIFEST)
    state = BASE.manifest_state(JUDGE_MANIFEST)
    for matter in frozen["matters"]:
        for contrast in frozen["contrasts"]:
            key = judge_key(matter, contrast["id"])
            prior = state.get(key)
            if prior and prior.get("status") in {"complete", "judge_error"}:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete judge cannot be retried: {key}")
            else:
                state[key] = judge_call(matter, contrast, frozen, raw_state)


def check_only(frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    matter = next(iter(frozen["matters"]))
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    messages = ACTIVE.stage_messages(
        question=frozen["matters"][matter]["question"], prompt=core,
        sources={}, name="answer",
    )
    serialized = json.dumps(messages, ensure_ascii=False)
    forbidden = [source["id"] for source in frozen["sources"]]
    forbidden += [frozen["internal_aids"]["rules"]["id"]]
    if any(item in serialized for item in forbidden):
        raise RuntimeError("Raw-message preflight found legal packet content")
    print(json.dumps({
        "status": "PASS",
        "candidate": frozen["models"]["sol_light"],
        "judge": frozen["judge"],
        "raw_calls": 4,
        "judge_calls": 12,
        "raw_source_ids": [],
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("raw", "judge"), default="raw")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = load_frozen()
    if args.check_only:
        check_only(frozen)
    elif args.phase == "raw":
        run_raw(frozen)
    else:
        run_judges(frozen)


if __name__ == "__main__":
    main()

