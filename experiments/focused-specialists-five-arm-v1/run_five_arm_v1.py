"""Run one provider lane of the frozen five-arm specialist experiment."""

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
MANIFEST_PATH = HERE / "freeze-manifest-v1.json"
ARTIFACT_ROOT = HERE / "run-v1"
PREFIX = "focused-specialists-five-arm-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("S0", "S1", "S2", "P", "C")
SPECIALISTS = ("decision", "challenge", "playbook", "casebook")


spec = importlib.util.spec_from_file_location("five_arm_active_base", ACTIVE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load active-casebook runner")
ACTIVE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ACTIVE)
BASE = ACTIVE.BASE


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if frozen.get("version") != PREFIX:
        raise RuntimeError("Unexpected experiment version")
    for relative, expected in frozen["artifacts"].items():
        path = ROOT / relative
        if BASE.sha256_bytes(path.read_bytes()) != expected:
            raise RuntimeError(f"Frozen artifact hash mismatch: {relative}")
    for source in frozen["sources"]:
        if BASE.sha256_bytes((ROOT / source["raw_path"]).read_bytes()) != source["raw_sha256"]:
            raise RuntimeError(f"Frozen raw source changed: {source['id']}")
        if BASE.sha256_bytes((ROOT / source["text_path"]).read_bytes()) != source["sha256"]:
            raise RuntimeError(f"Frozen source changed: {source['id']}")
    for aid in frozen["internal_aids"].values():
        if BASE.sha256_bytes((ROOT / aid["path"]).read_bytes()) != aid["sha256"]:
            raise RuntimeError(f"Frozen aid changed: {aid['id']}")
    for key, draft in frozen["drafts"].items():
        if BASE.sha256_bytes((ROOT / draft["artifact_path"]).read_bytes()) != draft["sha256"]:
            raise RuntimeError(f"Stored draft changed: {key}")
    return frozen


def candidate_manifest(lane: str) -> Path:
    return HERE / f"candidate-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return HERE / f"judge-manifest-{lane}-v1.jsonl"


def specialist_key(lane: str, matter: str, specialist: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r2:memo:{specialist}"


def final_key(lane: str, matter: str, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r2:{condition}"


def judge_key(lane: str, matter: str, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r2:judge:{contrast}"


def aid_packet(frozen: Mapping[str, Any], *names: str) -> dict[str, Any]:
    packet: dict[str, Any] = {}
    for name in names:
        aid = frozen["internal_aids"][name]
        packet[aid["id"]] = ACTIVE.aid_record(aid, frozen)
    return packet


def specialist_packet(frozen: Mapping[str, Any], specialist: str) -> dict[str, Any]:
    if specialist in {"decision", "challenge"}:
        return aid_packet(frozen, "rules")
    if specialist == "playbook":
        return aid_packet(frozen, "rules", "playbook")
    if specialist == "casebook":
        return aid_packet(frozen, "rules", "casebook")
    raise ValueError(f"Unknown specialist: {specialist}")


def specialist_prompt(specialist: str) -> str:
    name = "challenge-instructions-v1.md" if specialist == "challenge" else "associate-instructions-v1.md"
    return (HERE / name).read_text(encoding="utf-8")


def run_specialist(
    *, lane: str, matter: str, specialist: str, frozen: Mapping[str, Any],
    manifest_path: Path,
) -> dict[str, Any]:
    key = specialist_key(lane, matter, specialist)
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "specialist",
        "lane": lane,
        "matter_id": matter,
        "repetition": 2,
        "specialist_type": specialist,
        "source_aids": {
            "decision": ["rules"],
            "challenge": ["rules"],
            "playbook": ["rules", "playbook"],
            "casebook": ["rules", "casebook"],
        }[specialist],
    }
    BASE.append_manifest(manifest_path, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r2" / "memos" / specialist
    artifact_dir.mkdir(parents=True, exist_ok=True)
    messages = ACTIVE.stage_messages(
        question=frozen["matters"][matter]["question"],
        prompt=specialist_prompt(specialist),
        sources=specialist_packet(frozen, specialist),
        name=f"{specialist}_associate",
    )
    schema = json.loads((ROOT / "experiments" / "active-casebook-v1" / "memo-only-schema-v1.json").read_text(encoding="utf-8"))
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
            **started,
            "status": "answered" if memo else "no_answer",
            "schema_valid": parsed["schema_valid"],
            "parse_errors": parsed["parse_errors"],
            "memo_sha256": BASE.sha256_text(memo) if memo else None,
            "memo_words": len(memo.split()) if memo else 0,
            "word_limit": frozen["memo_word_limit"],
            "word_limit_compliant": bool(memo) and len(memo.split()) <= frozen["memo_word_limit"],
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
    BASE.append_manifest(manifest_path, record)
    print("SPECIALIST_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def memo_text(
    *, lane: str, matter: str, specialist: str,
    state: Mapping[str, Mapping[str, Any]],
) -> tuple[str | None, str]:
    record = state.get(specialist_key(lane, matter, specialist))
    if not record or record.get("status") != "answered":
        return None, str(record.get("status") if record else "missing")
    path = ROOT / record["artifact_dir"] / "memo.md"
    memo = path.read_text(encoding="utf-8")
    if BASE.sha256_text(memo) != record.get("memo_sha256"):
        raise RuntimeError(f"Specialist memo changed: {lane}:{matter}:{specialist}")
    return memo, "answered"


def memos_for_condition(
    *, lane: str, matter: str, condition: str,
    state: Mapping[str, Mapping[str, Any]],
) -> tuple[list[tuple[str, str]], dict[str, str]]:
    required = {
        "S0": (),
        "S1": ("decision",),
        "S2": ("decision", "challenge"),
        "P": ("playbook",),
        "C": ("casebook",),
    }[condition]
    memos: list[tuple[str, str]] = []
    statuses: dict[str, str] = {}
    for specialist in required:
        memo, status = memo_text(lane=lane, matter=matter, specialist=specialist, state=state)
        statuses[specialist] = status
        if memo:
            memos.append((specialist, memo))
    return memos, statuses


def auditor_messages(
    *, question: str, draft: str, memos: list[tuple[str, str]],
    sources: Mapping[str, Any], condition: str,
) -> list[dict[str, str]]:
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    audit = (ROOT / "experiments" / "active-casebook-v1" / "auditor-instructions-v1.md").read_text(encoding="utf-8")
    prompt = f"{core.rstrip()}\n\n---\n\n{audit.rstrip()}"
    turn = "Revise the exact preceding draft under the supplied audit instructions. Return the complete revised answer."
    labels = {
        "decision": "FOCUSED RULES DECISION NOTE",
        "challenge": "INDEPENDENT CHALLENGE NOTE",
        "playbook": "RULES-AND-PLAYBOOK ASSOCIATE NOTE",
        "casebook": "RULES-AND-CASEBOOK ASSOCIATE NOTE",
    }
    for specialist, memo in memos:
        turn += (
            f"\n\n{labels[specialist]} — internal reasoning aid, not authority:\n"
            f"<specialist_memo type=\"{specialist}\">\n{memo}\n</specialist_memo>"
        )
    state = BASE.RunState(
        run_id=f"{PREFIX}-{condition}",
        arm="staged",
        question=question,
        sources=dict(sources),
        history=[
            {"role": "user", "content": question},
            {"role": "assistant", "content": draft},
            {"role": "user", "content": turn},
        ],
    )
    memory = BASE.FullContextMemoryStrategy().prepare("answer", state)
    context = BASE.StageContext(
        name="answer",
        prompt=prompt,
        run_state=state,
        memory=memory,
        search_enabled=False,
        fetch_selection_enabled=False,
    )
    request = BASE.PromptStage("answer", model=None)._request(context)
    return [{"role": "system", "content": prompt}, {"role": "user", "content": request}]


def run_final(
    *, lane: str, matter: str, condition: str, frozen: Mapping[str, Any],
    state: Mapping[str, Mapping[str, Any]], manifest_path: Path,
) -> dict[str, Any]:
    key = final_key(lane, matter, condition)
    draft_record = frozen["drafts"][f"{lane}:{matter}:r2"]
    draft = (ROOT / draft_record["artifact_path"]).read_text(encoding="utf-8")
    if BASE.sha256_text(draft) != draft_record["sha256"]:
        raise RuntimeError(f"Stored draft mismatch before final: {key}")
    memos, memo_statuses = memos_for_condition(
        lane=lane, matter=matter, condition=condition, state=state
    )
    memo_hashes = {name: BASE.sha256_text(memo) for name, memo in memos}
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "final",
        "lane": lane,
        "matter_id": matter,
        "repetition": 2,
        "condition": condition,
        "draft_condition": "A",
        "draft_sha256": draft_record["sha256"],
        "memo_statuses": memo_statuses,
        "memo_sha256": memo_hashes,
    }
    BASE.append_manifest(manifest_path, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r2" / condition
    artifact_dir.mkdir(parents=True, exist_ok=True)
    messages = auditor_messages(
        question=frozen["matters"][matter]["question"],
        draft=draft,
        memos=memos,
        sources=ACTIVE.rules_packet(frozen),
        condition=condition,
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
            **started,
            "status": "answered" if answer else "no_answer",
            "schema_valid": parsed["schema_valid"],
            "parse_errors": parsed["parse_errors"],
            "raw_sha256": BASE.sha256_text(raw),
            "answer_sha256": BASE.sha256_text(answer) if answer else None,
            "answer_words": len(answer.split()) if answer else 0,
            "word_limit": frozen["final_word_limit"],
            "word_limit_compliant": bool(answer) and len(answer.split()) <= frozen["final_word_limit"],
            **(
                ACTIVE.degeneration(answer, frozen)
                if answer
                else {"normalized_tokens": 0, "degenerate_output": False, "degeneration_flags": []}
            ),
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
    BASE.append_manifest(manifest_path, record)
    print("FINAL_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_judge(
    *, lane: str, matter: str, contrast: Mapping[str, Any], frozen: Mapping[str, Any],
    candidate_state: Mapping[str, Mapping[str, Any]], manifest_path: Path,
) -> dict[str, Any]:
    contrast_id = contrast["id"]
    numerator = contrast["numerator"]
    denominator = contrast["denominator"]
    key = judge_key(lane, matter, contrast_id)
    answers: dict[str, str] = {}
    hashes: dict[str, str] = {}
    for condition in (numerator, denominator):
        record = candidate_state.get(final_key(lane, matter, condition))
        if record and record.get("status") == "answered":
            answer = (ROOT / record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
            digest = BASE.sha256_text(answer)
            if digest != record.get("answer_sha256"):
                raise RuntimeError(f"Final answer changed before judge: {key}")
            answers[condition] = answer
            hashes[condition] = digest
    mapping = frozen["schedule"]["judge_pairs"][f"{lane}:{matter}:r2:{contrast_id}"]
    labels = {label: condition for label, condition in mapping.items() if condition in answers}
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "judge",
        "lane": lane,
        "matter_id": matter,
        "repetition": 2,
        "contrast": contrast_id,
        "numerator": numerator,
        "denominator": denominator,
        "mapping": labels,
        "answer_sha256": hashes,
    }
    BASE.append_manifest(manifest_path, started)
    if not answers:
        record = {**started, "status": "no_candidates"}
        BASE.append_manifest(manifest_path, record)
        return record
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r2" / "judge" / contrast_id
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = ACTIVE.judge_prompt(
        frozen=frozen,
        matter=matter,
        answers=answers,
        labels=labels,
    )
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        judge_runner = BASE.CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = judge_runner(prompt, artifact_dir)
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
    BASE.append_manifest(manifest_path, record)
    print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_candidates(lane: str, frozen: Mapping[str, Any]) -> None:
    path = candidate_manifest(lane)
    state = BASE.manifest_state(path)
    terminal = {"answered", "no_answer", "provider_error"}
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for specialist in frozen["schedule"]["specialist_orders"][f"{lane}:{matter}:r2"]:
            key = specialist_key(lane, matter, specialist)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete specialist cannot be retried: {key}")
            else:
                state[key] = run_specialist(
                    lane=lane,
                    matter=matter,
                    specialist=specialist,
                    frozen=frozen,
                    manifest_path=path,
                )
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for condition in frozen["schedule"]["final_orders"][f"{lane}:{matter}:r2"]:
            key = final_key(lane, matter, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete final cannot be retried: {key}")
            else:
                state[key] = run_final(
                    lane=lane,
                    matter=matter,
                    condition=condition,
                    frozen=frozen,
                    state=state,
                    manifest_path=path,
                )
    print(f"CANDIDATE_LANE_COMPLETE lane={lane}", flush=True)


def run_judges(lane: str, frozen: Mapping[str, Any]) -> None:
    candidates = BASE.manifest_state(candidate_manifest(lane))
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
                state[key] = run_judge(
                    lane=lane,
                    matter=matter,
                    contrast=contrast,
                    frozen=frozen,
                    candidate_state=candidates,
                    manifest_path=path,
                )
    print(f"JUDGE_LANE_COMPLETE lane={lane}", flush=True)


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    matter = frozen["schedule"]["blocks"][0]["matter_id"]
    question = frozen["matters"][matter]["question"]
    draft = (ROOT / frozen["drafts"][f"{lane}:{matter}:r2"]["artifact_path"]).read_text(encoding="utf-8")
    aid_texts = {
        name: (ROOT / aid["path"]).read_text(encoding="utf-8")
        for name, aid in frozen["internal_aids"].items()
    }
    for specialist in SPECIALISTS:
        messages = ACTIVE.stage_messages(
            question=question,
            prompt=specialist_prompt(specialist),
            sources=specialist_packet(frozen, specialist),
            name=f"{specialist}_associate",
        )
        blob = "\n".join(message["content"] for message in messages)
        expected = {
            "decision": {"rules"},
            "challenge": {"rules"},
            "playbook": {"rules", "playbook"},
            "casebook": {"rules", "casebook"},
        }[specialist]
        if draft in blob:
            raise RuntimeError(f"{specialist} associate received the stored draft")
        for name, text in aid_texts.items():
            if (text in blob) != (name in expected):
                raise RuntimeError(f"{specialist} aid isolation failed for {name}")
        for source in frozen["sources"]:
            if (ROOT / source["text_path"]).read_text(encoding="utf-8") in blob:
                raise RuntimeError(f"{specialist} received official authority")

    memo_sentinels = {
        "S0": [],
        "S1": [("decision", "DECISION_SENTINEL")],
        "S2": [("decision", "DECISION_SENTINEL"), ("challenge", "CHALLENGE_SENTINEL")],
        "P": [("playbook", "PLAYBOOK_SENTINEL")],
        "C": [("casebook", "CASEBOOK_SENTINEL")],
    }
    for condition, memos in memo_sentinels.items():
        messages = auditor_messages(
            question=question,
            draft=draft,
            memos=memos,
            sources=ACTIVE.rules_packet(frozen),
            condition=condition,
        )
        blob = "\n".join(message["content"] for message in messages)
        if draft not in blob or aid_texts["rules"] not in blob:
            raise RuntimeError(f"Final auditor context failed for {condition}")
        if aid_texts["casebook"] in blob or aid_texts["playbook"] in blob:
            raise RuntimeError(f"Final auditor received a passive aid for {condition}")
        for _, sentinel in memos:
            if sentinel not in blob:
                raise RuntimeError(f"Final auditor missed a memo for {condition}")
        for source in frozen["sources"]:
            if (ROOT / source["text_path"]).read_text(encoding="utf-8") not in blob:
                raise RuntimeError(f"Final auditor missed authority for {condition}:{source['id']}")

    for contrast in frozen["contrasts"]:
        first = [
            frozen["schedule"]["judge_pairs"][f"{lane}:{block['matter_id']}:r2:{contrast['id']}"]["candidate_a"]
            for block in frozen["schedule"]["blocks"]
        ]
        if Counter(first) != Counter({contrast["numerator"]: 2, contrast["denominator"]: 2}):
            raise RuntimeError(f"Judge labels are not balanced: {lane}:{contrast['id']}")
    print(json.dumps({
        "status": "PASS",
        "lane": lane,
        "model": frozen["models"][lane],
        "specialist_calls": 16,
        "final_calls": 20,
        "judge_calls": 24,
    }, indent=2))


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
