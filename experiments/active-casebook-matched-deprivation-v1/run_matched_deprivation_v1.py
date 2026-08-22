"""Run one provider lane of the matched-deprivation extension."""

from __future__ import annotations

import argparse
import importlib.util
import json
from collections import Counter
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "active-casebook-matched-deprivation-v1"
PARENT_DIR = ROOT / "experiments" / "active-casebook-v1"
ACTIVE_RUNNER_PATH = PARENT_DIR / "run_active_casebook_v1.py"
MANIFEST_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
ARTIFACT_ROOT = EXPERIMENT_DIR / "run-v1"
PREFIX = "active-casebook-matched-deprivation-v1"
LANES = ("luna", "gemini", "deepseek")


def load_active() -> Any:
    spec = importlib.util.spec_from_file_location("matched_deprivation_active", ACTIVE_RUNNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the frozen active-casebook runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ACTIVE = load_active()
BASE = ACTIVE.BASE


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if frozen.get("version") != PREFIX:
        raise RuntimeError("Unexpected experiment version")
    for relative, expected in frozen["artifacts"].items():
        if BASE.sha256_bytes((ROOT / relative).read_bytes()) != expected:
            raise RuntimeError(f"Frozen artifact hash mismatch: {relative}")
    for source in frozen["sources"]:
        if BASE.sha256_bytes((ROOT / source["raw_path"]).read_bytes()) != source["raw_sha256"]:
            raise RuntimeError(f"Frozen raw source changed: {source['id']}")
        if BASE.sha256_bytes((ROOT / source["text_path"]).read_bytes()) != source["sha256"]:
            raise RuntimeError(f"Frozen source changed: {source['id']}")
    for aid in frozen["internal_aids"].values():
        if BASE.sha256_bytes((ROOT / aid["path"]).read_bytes()) != aid["sha256"]:
            raise RuntimeError(f"Frozen aid changed: {aid['id']}")
    for draft in frozen["drafts"].values():
        if BASE.sha256_bytes((ROOT / draft["artifact_path"]).read_bytes()) != draft["sha256"]:
            raise RuntimeError("Stored A draft changed")
    for reused in frozen["reused_finals"].values():
        if BASE.sha256_bytes((ROOT / reused["artifact_path"]).read_bytes()) != reused["sha256"]:
            raise RuntimeError(f"Reused final changed: {reused['parent_cell_key']}")
    return frozen


def candidate_manifest(lane: str) -> Path:
    return EXPERIMENT_DIR / f"candidate-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return EXPERIMENT_DIR / f"judge-manifest-{lane}-v1.jsonl"


def specialist_key(lane: str, matter: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:memo:rules_summary_only"


def final_key(lane: str, matter: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:S1p"


def judge_key(lane: str, matter: str, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:judge:{contrast}"


def rule_summary_packet(frozen: Mapping[str, Any]) -> dict[str, Any]:
    aid = frozen["internal_aids"]["rules"]
    return {aid["id"]: ACTIVE.aid_record(aid, frozen)}


def run_specialist(lane: str, matter: str, frozen: Mapping[str, Any], manifest_path: Path) -> dict[str, Any]:
    key = specialist_key(lane, matter)
    started = {"cell_key": key, "status": "started", "kind": "specialist", "lane": lane, "matter_id": matter, "repetition": 1, "specialist_type": "rules_summary_only"}
    BASE.append_manifest(manifest_path, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r1" / "memo"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = (EXPERIMENT_DIR / "rules-summary-only-instructions-v1.md").read_text(encoding="utf-8")
    messages = ACTIVE.stage_messages(question=frozen["matters"][matter]["question"], prompt=prompt, sources=rule_summary_packet(frozen), name="rules_summary_only_view")
    schema = json.loads((PARENT_DIR / "memo-only-schema-v1.json").read_text(encoding="utf-8"))
    (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
    (artifact_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    try:
        result = BASE.build_model_client(BASE.model_choice(frozen, lane)).call(messages, schema=schema)
        raw = result.text or ""
        parsed = ACTIVE.parse_memo(raw)
        memo = parsed["memo"]
        (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
        (artifact_dir / "parsed-output.json").write_text(json.dumps(parsed, indent=2) + "\n", encoding="utf-8")
        if memo:
            (artifact_dir / "memo.md").write_text(memo, encoding="utf-8")
        record = {
            **started, "status": "answered" if memo else "no_answer",
            "schema_valid": parsed["schema_valid"], "parse_errors": parsed["parse_errors"],
            "memo_sha256": BASE.sha256_text(memo) if memo else None,
            "memo_words": len(memo.split()) if memo else 0,
            "word_limit": frozen["memo_word_limit"],
            "word_limit_compliant": bool(memo) and len(memo.split()) <= frozen["memo_word_limit"],
            "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact_dir.relative_to(ROOT))}
    BASE.append_manifest(manifest_path, record)
    print("SPECIALIST_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_final(lane: str, matter: str, frozen: Mapping[str, Any], specialist: Mapping[str, Any], manifest_path: Path) -> dict[str, Any]:
    key = final_key(lane, matter)
    draft_record = frozen["drafts"][f"{lane}:{matter}:r1"]
    draft = (ROOT / draft_record["artifact_path"]).read_text(encoding="utf-8")
    memo = None
    if specialist.get("status") == "answered":
        memo = (ROOT / specialist["artifact_dir"] / "memo.md").read_text(encoding="utf-8")
        if BASE.sha256_text(memo) != specialist.get("memo_sha256"):
            raise RuntimeError(f"Specialist memo changed before final: {key}")
    started = {
        "cell_key": key, "status": "started", "kind": "final", "lane": lane,
        "matter_id": matter, "repetition": 1, "condition": "S1p",
        "draft_condition": "A", "draft_sha256": draft_record["sha256"],
        "memo_type": "rules_summary_only", "memo_status": specialist.get("status"),
        "memo_sha256": BASE.sha256_text(memo) if memo else None,
    }
    BASE.append_manifest(manifest_path, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r1" / "S1p"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    messages = ACTIVE.auditor_messages(
        question=frozen["matters"][matter]["question"], draft=draft, memo=memo,
        memo_type="rules", sources=ACTIVE.rules_packet(frozen), frozen=frozen,
        condition="S1p",
    )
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
        record = {
            **started, "status": "answered" if answer else "no_answer",
            "schema_valid": parsed["schema_valid"], "parse_errors": parsed["parse_errors"],
            "raw_sha256": BASE.sha256_text(raw),
            "answer_sha256": BASE.sha256_text(answer) if answer else None,
            "answer_words": len(answer.split()) if answer else 0,
            "word_limit": frozen["final_word_limit"],
            "word_limit_compliant": bool(answer) and len(answer.split()) <= frozen["final_word_limit"],
            **(ACTIVE.degeneration(answer, frozen) if answer else {"normalized_tokens": 0, "degenerate_output": False, "degeneration_flags": []}),
            "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact_dir.relative_to(ROOT))}
    BASE.append_manifest(manifest_path, record)
    print("FINAL_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def answer_for_condition(lane: str, matter: str, condition: str, frozen: Mapping[str, Any], candidate_state: Mapping[str, Mapping[str, Any]]) -> tuple[str, str]:
    if condition == "S1p":
        record = candidate_state.get(final_key(lane, matter))
        if not record or record.get("status") != "answered":
            raise RuntimeError(f"S1p answer unavailable: {lane}:{matter}")
        path = ROOT / record["artifact_dir"] / "answer.md"
        expected = record["answer_sha256"]
    else:
        reused = frozen["reused_finals"][f"{lane}:{matter}:r1:{condition}"]
        path = ROOT / reused["artifact_path"]
        expected = reused["sha256"]
    answer = path.read_text(encoding="utf-8")
    digest = BASE.sha256_text(answer)
    if digest != expected:
        raise RuntimeError(f"Answer changed before judge: {lane}:{matter}:{condition}")
    return answer, digest


def run_judge(lane: str, matter: str, contrast: Mapping[str, Any], frozen: Mapping[str, Any], candidate_state: Mapping[str, Mapping[str, Any]], manifest_path: Path) -> dict[str, Any]:
    contrast_id = contrast["id"]
    numerator, denominator = contrast["numerator"], contrast["denominator"]
    key = judge_key(lane, matter, contrast_id)
    answers, hashes = {}, {}
    for condition in (numerator, denominator):
        answer, digest = answer_for_condition(lane, matter, condition, frozen, candidate_state)
        answers[condition], hashes[condition] = answer, digest
    labels = frozen["schedule"]["judge_pairs"][f"{lane}:{matter}:r1:{contrast_id}"]
    started = {
        "cell_key": key, "status": "started", "kind": "judge", "lane": lane,
        "matter_id": matter, "repetition": 1, "contrast": contrast_id,
        "numerator": numerator, "denominator": denominator,
        "mapping": labels, "answer_sha256": hashes,
    }
    BASE.append_manifest(manifest_path, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r1" / "judge" / contrast_id
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = ACTIVE.judge_prompt(frozen=frozen, matter=matter, answers=answers, labels=labels)
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        judge_runner = BASE.CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = judge_runner(prompt, artifact_dir)
        candidates = raw.get("candidates")
        if not isinstance(candidates, Mapping):
            raise ValueError("Judge returned no candidates object")
        profiles = {condition: BASE.normalize_profile(candidates.get(label)) for label, condition in labels.items()}
        record = {
            **started, "status": "complete", "profiles": profiles,
            "comparison": str(raw.get("comparison", "")),
            "judge_latency_ms": diagnostics.get("latency_ms"),
            "judge_usage": diagnostics.get("usage", {}),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact_dir.relative_to(ROOT))}
    BASE.append_manifest(manifest_path, record)
    print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_candidates(lane: str, frozen: Mapping[str, Any]) -> None:
    path = candidate_manifest(lane)
    state = BASE.manifest_state(path)
    terminal = {"answered", "no_answer", "provider_error"}
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        memo_key = specialist_key(lane, matter)
        memo = state.get(memo_key)
        if memo and memo.get("status") in terminal:
            print(f"SKIP {memo_key} {memo['status']}", flush=True)
        elif memo:
            raise RuntimeError(f"Incomplete specialist cannot be retried: {memo_key}")
        else:
            memo = run_specialist(lane, matter, frozen, path)
            state[memo_key] = memo
        answer_key = final_key(lane, matter)
        answer = state.get(answer_key)
        if answer and answer.get("status") in terminal:
            print(f"SKIP {answer_key} {answer['status']}", flush=True)
        elif answer:
            raise RuntimeError(f"Incomplete final cannot be retried: {answer_key}")
        else:
            state[answer_key] = run_final(lane, matter, frozen, memo, path)
    print(f"CANDIDATE_LANE_COMPLETE lane={lane}", flush=True)


def run_judges(lane: str, frozen: Mapping[str, Any]) -> None:
    candidate_state = BASE.manifest_state(candidate_manifest(lane))
    path = judge_manifest(lane)
    state = BASE.manifest_state(path)
    terminal = {"complete", "judge_error", "no_candidates"}
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for contrast in frozen["contrasts"]:
            key = judge_key(lane, matter, contrast["id"])
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete judge cannot be retried: {key}")
            else:
                state[key] = run_judge(lane, matter, contrast, frozen, candidate_state, path)
    print(f"JUDGE_LANE_COMPLETE lane={lane}", flush=True)


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    matter = frozen["schedule"]["blocks"][0]["matter_id"]
    question = frozen["matters"][matter]["question"]
    draft = (ROOT / frozen["drafts"][f"{lane}:{matter}:r1"]["artifact_path"]).read_text(encoding="utf-8")
    rule_text = (ROOT / frozen["internal_aids"]["rules"]["path"]).read_text(encoding="utf-8")
    case_text = (ROOT / frozen["internal_aids"]["casebook"]["path"]).read_text(encoding="utf-8")
    prompt = (EXPERIMENT_DIR / "rules-summary-only-instructions-v1.md").read_text(encoding="utf-8")
    messages = ACTIVE.stage_messages(question=question, prompt=prompt, sources=rule_summary_packet(frozen), name="rules_summary_only_view")
    blob = "\n".join(message["content"] for message in messages)
    if rule_text not in blob or case_text in blob or draft in blob:
        raise RuntimeError("Rules-summary-only specialist isolation failed")
    for source in frozen["sources"]:
        source_text = (ROOT / source["text_path"]).read_text(encoding="utf-8")
        if source_text in blob:
            raise RuntimeError(f"Rules specialist received official source: {source['id']}")
    final_messages = ACTIVE.auditor_messages(question=question, draft=draft, memo="S1P_MEMO_SENTINEL", memo_type="rules", sources=ACTIVE.rules_packet(frozen), frozen=frozen, condition="S1p")
    final_blob = "\n".join(message["content"] for message in final_messages)
    if draft not in final_blob or rule_text not in final_blob or case_text in final_blob or "S1P_MEMO_SENTINEL" not in final_blob:
        raise RuntimeError("S1p final-auditor context failed")
    for source in frozen["sources"]:
        if (ROOT / source["text_path"]).read_text(encoding="utf-8") not in final_blob:
            raise RuntimeError(f"S1p final auditor missed official source: {source['id']}")
    for contrast in frozen["contrasts"]:
        labels = [frozen["schedule"]["judge_pairs"][f"{lane}:{block['matter_id']}:r1:{contrast['id']}"]["candidate_a"] for block in frozen["schedule"]["blocks"]]
        if Counter(labels) != Counter({contrast["numerator"]: 2, contrast["denominator"]: 2}):
            raise RuntimeError(f"Judge labels are not balanced: {lane}:{contrast['id']}")
    print(json.dumps({"status": "PASS", "lane": lane, "new_specialists": 4, "new_finals": 4, "new_judges": 8}, indent=2))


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

