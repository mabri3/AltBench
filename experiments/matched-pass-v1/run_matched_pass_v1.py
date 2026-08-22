"""Run one provider lane of the matched-budget pass-count probe."""

from __future__ import annotations

import argparse
import importlib.util
import json
from collections import Counter
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ACTIVE_PATH = ROOT / "experiments" / "active-casebook-v1" / "run_active_casebook_v1.py"
FREEZE = HERE / "freeze-manifest-v1.json"
ARTIFACT_ROOT = HERE / "run-v1"
PREFIX = "matched-pass-v1"
LANES = ("luna", "gemini", "deepseek")


def load_active() -> Any:
    spec = importlib.util.spec_from_file_location("matched_pass_active", ACTIVE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load active-casebook runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ACTIVE = load_active()
BASE = ACTIVE.BASE


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen.get("version") != PREFIX:
        raise RuntimeError("Unexpected experiment version")
    for relative, expected in frozen["artifacts"].items():
        if BASE.sha256_bytes((ROOT / relative).read_bytes()) != expected:
            raise RuntimeError(f"Frozen artifact hash mismatch: {relative}")
    for source in frozen["sources"]:
        if BASE.sha256_bytes((ROOT / source["text_path"]).read_bytes()) != source["sha256"]:
            raise RuntimeError(f"Frozen source changed: {source['id']}")
    aid = frozen["internal_aids"]["rules"]
    if BASE.sha256_bytes((ROOT / aid["path"]).read_bytes()) != aid["sha256"]:
        raise RuntimeError("Frozen rules changed")
    return frozen


def candidate_manifest(lane: str) -> Path:
    return HERE / f"candidate-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return HERE / f"judge-manifest-{lane}-v1.jsonl"


def final_key(lane: str, matter: str, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:{condition}"


def judge_key(lane: str, matter: str, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:judge:{contrast}"


def revision_messages(question: str, draft: str, frozen: Mapping[str, Any]) -> list[dict[str, str]]:
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    revision = (HERE / "neutral-revision-instructions-v1.md").read_text(encoding="utf-8")
    prompt = f"{core.rstrip()}\n\n---\n\n{revision.rstrip()}"
    state = BASE.RunState(
        run_id=f"{PREFIX}-R", arm="staged", question=question,
        sources=ACTIVE.rules_packet(frozen),
        history=[
            {"role": "user", "content": question},
            {"role": "assistant", "content": draft},
            {"role": "user", "content": "Revise the exact preceding draft. Return the complete revised answer."},
        ],
    )
    memory = BASE.FullContextMemoryStrategy().prepare("answer", state)
    context = BASE.StageContext(name="answer", prompt=prompt, run_state=state, memory=memory, search_enabled=False, fetch_selection_enabled=False)
    request = BASE.PromptStage("answer", model=None)._request(context)
    return [{"role": "system", "content": prompt}, {"role": "user", "content": request}]


def run_answer(lane: str, matter: str, condition: str, frozen: Mapping[str, Any], manifest: Path, draft_record: Mapping[str, Any] | None = None) -> dict[str, Any]:
    key = final_key(lane, matter, condition)
    question = frozen["matters"][matter]["question"]
    draft = None
    if condition == "R":
        if not draft_record or draft_record.get("status") != "answered":
            raise RuntimeError(f"A draft unavailable: {lane}:{matter}")
        draft = (ROOT / draft_record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
        if BASE.sha256_text(draft) != draft_record["answer_sha256"]:
            raise RuntimeError("A draft changed before revision")
    attempt = 1
    while True:
        started = {"cell_key": key, "status": "started", "kind": "final", "lane": lane, "matter_id": matter, "repetition": 1, "condition": condition, "attempt": attempt, "draft_sha256": BASE.sha256_text(draft) if draft else None}
        BASE.append_manifest(manifest, started)
        artifact_dir = ARTIFACT_ROOT / lane / matter / "r1" / condition / f"attempt-{attempt}"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
        messages = revision_messages(question, draft, frozen) if condition == "R" else ACTIVE.stage_messages(question=question, prompt=core, sources=ACTIVE.rules_packet(frozen), name=f"{condition}_answer")
        schema = json.loads((ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json").read_text(encoding="utf-8"))
        (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
        (artifact_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        try:
            result = BASE.build_model_client(BASE.model_choice(frozen, lane)).call(messages, schema=schema)
            raw = result.text or ""
            parsed = BASE.parse_answer(raw)
            answer = parsed["answer"]
            (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
            (artifact_dir / "parsed-output.json").write_text(json.dumps(parsed, indent=2) + "\n", encoding="utf-8")
            if answer:
                (artifact_dir / "answer.md").write_text(answer, encoding="utf-8")
            record = {**started, "status": "answered" if answer else "no_answer", "schema_valid": parsed["schema_valid"], "parse_errors": parsed["parse_errors"], "answer_sha256": BASE.sha256_text(answer) if answer else None, "answer_words": len(answer.split()) if answer else 0, "word_limit": frozen["final_word_limit"], "word_limit_compliant": bool(answer) and len(answer.split()) <= frozen["final_word_limit"], **(ACTIVE.degeneration(answer, frozen) if answer else {"normalized_tokens": 0, "degenerate_output": False, "degeneration_flags": []}), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        BASE.append_manifest(manifest, record)
        print("FINAL_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "provider_error" and attempt <= int(frozen["connection_retry_limit"]):
            attempt += 1
            continue
        return record


def answer(lane: str, matter: str, condition: str, state: Mapping[str, Mapping[str, Any]]) -> tuple[str, str]:
    record = state.get(final_key(lane, matter, condition))
    if not record or record.get("status") != "answered":
        raise RuntimeError(f"Answer unavailable: {lane}:{matter}:{condition}")
    value = (ROOT / record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
    if BASE.sha256_text(value) != record["answer_sha256"]:
        raise RuntimeError("Answer changed before judgment")
    return value, record["answer_sha256"]


def run_judge(lane: str, matter: str, contrast: Mapping[str, Any], frozen: Mapping[str, Any], candidates: Mapping[str, Mapping[str, Any]], manifest: Path) -> dict[str, Any]:
    cid, numerator, denominator = contrast["id"], contrast["numerator"], contrast["denominator"]
    key = judge_key(lane, matter, cid)
    answers, hashes = {}, {}
    for condition in (numerator, denominator):
        answers[condition], hashes[condition] = answer(lane, matter, condition, candidates)
    labels = frozen["schedule"]["judge_pairs"][f"{lane}:{matter}:r1:{cid}"]
    started = {"cell_key": key, "status": "started", "kind": "judge", "lane": lane, "matter_id": matter, "repetition": 1, "contrast": cid, "numerator": numerator, "denominator": denominator, "mapping": labels, "answer_sha256": hashes}
    BASE.append_manifest(manifest, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r1" / "judge" / cid
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = ACTIVE.judge_prompt(frozen=frozen, matter=matter, answers=answers, labels=labels)
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        raw, diagnostics = BASE.CodexJudgeRunner(schema_labels=tuple(labels))(prompt, artifact_dir)
        profiles = {condition: BASE.normalize_profile(raw["candidates"][label]) for label, condition in labels.items()}
        record = {**started, "status": "complete", "profiles": profiles, "comparison": str(raw.get("comparison", "")), "judge_latency_ms": diagnostics.get("latency_ms"), "judge_usage": diagnostics.get("usage", {}), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
    except Exception as exc:
        record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact_dir.relative_to(ROOT))}
    BASE.append_manifest(manifest, record)
    print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_candidates(lane: str, frozen: Mapping[str, Any]) -> None:
    manifest = candidate_manifest(lane)
    state = BASE.manifest_state(manifest)
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        akey = final_key(lane, matter, "A")
        if akey not in state:
            state[akey] = run_answer(lane, matter, "A", frozen, manifest)
        for condition in frozen["schedule"]["execution_order"][f"{lane}:{matter}:r1"]:
            key = final_key(lane, matter, condition)
            if key not in state:
                state[key] = run_answer(lane, matter, condition, frozen, manifest, state[akey])
    print(f"CANDIDATE_LANE_COMPLETE lane={lane}", flush=True)


def run_judges(lane: str, frozen: Mapping[str, Any]) -> None:
    candidates = BASE.manifest_state(candidate_manifest(lane))
    manifest = judge_manifest(lane)
    state = BASE.manifest_state(manifest)
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for contrast in frozen["contrasts"]:
            key = judge_key(lane, matter, contrast["id"])
            if key not in state:
                state[key] = run_judge(lane, matter, contrast, frozen, candidates, manifest)
    print(f"JUDGE_LANE_COMPLETE lane={lane}", flush=True)


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    matter = frozen["schedule"]["blocks"][0]["matter_id"]
    question = frozen["matters"][matter]["question"]
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    initial = ACTIVE.stage_messages(question=question, prompt=core, sources=ACTIVE.rules_packet(frozen), name="I_answer")
    revised = revision_messages(question, "A_DRAFT_SENTINEL", frozen)
    initial_blob = "\n".join(item["content"] for item in initial)
    revised_blob = "\n".join(item["content"] for item in revised)
    if "A_DRAFT_SENTINEL" in initial_blob or "A_DRAFT_SENTINEL" not in revised_blob:
        raise RuntimeError("Draft isolation failed")
    for forbidden in ("casebook", "playbook"):
        if forbidden in initial_blob.lower() or forbidden in revised_blob.lower():
            raise RuntimeError(f"Forbidden packet leaked: {forbidden}")
    for contrast in frozen["contrasts"]:
        labels = [frozen["schedule"]["judge_pairs"][f"{lane}:{b['matter_id']}:r1:{contrast['id']}"]["candidate_a"] for b in frozen["schedule"]["blocks"]]
        if Counter(labels) != Counter({contrast["numerator"]: 2, contrast["denominator"]: 2}):
            raise RuntimeError("Judge labels are not balanced")
    print(json.dumps({"status": "PASS", "lane": lane, "candidates": 12, "judges": 12}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=LANES)
    parser.add_argument("--phase", choices=("candidate", "judge"), default="candidate")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = load_frozen()
    if args.check_only:
        check_only(args.lane, frozen)
    elif args.phase == "candidate":
        run_candidates(args.lane, frozen)
    else:
        run_judges(args.lane, frozen)


if __name__ == "__main__":
    main()
