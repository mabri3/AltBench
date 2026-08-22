"""Run one provider lane of the frozen active-casebook probe."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "active-casebook-v1"
BASE_RUNNER_PATH = ROOT / "experiments" / "joint-credit-packet" / "run_joint_credit_v1.py"
MANIFEST_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
ARTIFACT_ROOT = EXPERIMENT_DIR / "run-v1"
PREFIX = "active-casebook-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("S0", "S1", "S2")
SPECIALISTS = ("rules", "casebook")


def load_base() -> Any:
    spec = importlib.util.spec_from_file_location("active_casebook_base", BASE_RUNNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the reviewed experiment runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BASE = load_base()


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
    return EXPERIMENT_DIR / f"candidate-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return EXPERIMENT_DIR / f"judge-manifest-{lane}-v1.jsonl"


def specialist_key(lane: str, matter: str, specialist: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:memo:{specialist}"


def final_key(lane: str, matter: str, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:{condition}"


def judge_key(lane: str, matter: str, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:judge:{contrast}"


def source_record(source: Mapping[str, Any]) -> Any:
    return BASE.SourceRecord(
        id=source["id"], kind="url", name=source["name"], origin=source["origin"],
        final_url=source["final_url"], text=(ROOT / source["text_path"]).read_text(encoding="utf-8"),
        sha256=source["sha256"], loaded_at=source["loaded_at"],
    )


def aid_record(aid: Mapping[str, Any], frozen: Mapping[str, Any]) -> Any:
    text = (ROOT / aid["path"]).read_text(encoding="utf-8")
    return BASE.SourceRecord(
        id=aid["id"], kind="local_text", name=aid["name"],
        origin=f"local:{aid['path']}", final_url=None, text=text,
        sha256=BASE.sha256_text(text), loaded_at=frozen["frozen_at"],
    )


def official_packet(frozen: Mapping[str, Any]) -> dict[str, Any]:
    return {source["id"]: source_record(source) for source in frozen["sources"]}


def rules_packet(frozen: Mapping[str, Any]) -> dict[str, Any]:
    packet = official_packet(frozen)
    aid = frozen["internal_aids"]["rules"]
    packet[aid["id"]] = aid_record(aid, frozen)
    return packet


def casebook_packet(frozen: Mapping[str, Any]) -> dict[str, Any]:
    aid = frozen["internal_aids"]["casebook"]
    return {aid["id"]: aid_record(aid, frozen)}


def stage_messages(*, question: str, prompt: str, sources: Mapping[str, Any], name: str) -> list[dict[str, str]]:
    state = BASE.RunState(
        run_id=f"{PREFIX}-{name}", arm="staged", question=question,
        sources=dict(sources), history=[{"role": "user", "content": question}],
    )
    memory = BASE.FullContextMemoryStrategy().prepare(name, state)
    context = BASE.StageContext(
        name=name, prompt=prompt, run_state=state, memory=memory,
        search_enabled=False, fetch_selection_enabled=False,
    )
    request = BASE.PromptStage(name, model=None)._request(context)
    return [{"role": "system", "content": prompt}, {"role": "user", "content": request}]


def auditor_messages(
    *, question: str, draft: str, memo: str | None, memo_type: str | None,
    sources: Mapping[str, Any], frozen: Mapping[str, Any], condition: str,
) -> list[dict[str, str]]:
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    audit = (EXPERIMENT_DIR / "auditor-instructions-v1.md").read_text(encoding="utf-8")
    prompt = f"{core.rstrip()}\n\n---\n\n{audit.rstrip()}"
    turn = "Revise the exact preceding draft under the supplied audit instructions. Return the complete revised answer."
    if memo:
        label = "INDEPENDENT RULES ISSUE MEMO" if memo_type == "rules" else "CASEBOOK ANALOGY MAP"
        turn += (
            f"\n\n{label} — internal reasoning aid, not authority:\n"
            f"<specialist_memo>\n{memo}\n</specialist_memo>"
        )
    state = BASE.RunState(
        run_id=f"{PREFIX}-{condition}", arm="staged", question=question,
        sources=dict(sources), history=[
            {"role": "user", "content": question},
            {"role": "assistant", "content": draft},
            {"role": "user", "content": turn},
        ],
    )
    memory = BASE.FullContextMemoryStrategy().prepare("answer", state)
    context = BASE.StageContext(
        name="answer", prompt=prompt, run_state=state, memory=memory,
        search_enabled=False, fetch_selection_enabled=False,
    )
    request = BASE.PromptStage("answer", model=None)._request(context)
    return [{"role": "system", "content": prompt}, {"role": "user", "content": request}]


def parse_memo(raw: str) -> dict[str, Any]:
    errors: list[str] = []
    try:
        value = json.loads(raw)
        if isinstance(value, Mapping) and isinstance(value.get("memo"), str) and value["memo"].strip():
            return {"memo": value["memo"].strip(), "schema_valid": True, "parse_errors": []}
        errors.append("JSON did not contain a nonempty memo string")
    except json.JSONDecodeError as exc:
        errors.append(f"JSON decode failed: {exc}")
    fallback = raw.strip()
    return {"memo": fallback, "schema_valid": False, "parse_errors": errors}


def degeneration(answer: str, frozen: Mapping[str, Any]) -> dict[str, Any]:
    rule = frozen["degeneration_rule"]
    tokens = re.findall(r"[a-z0-9§]+", answer.lower())
    flags: list[str] = []
    if len(tokens) >= int(rule["minimum_normalized_tokens"]):
        counts = Counter(tokens)
        token, count = counts.most_common(1)[0]
        if count / len(tokens) >= float(rule["single_token_fraction"]):
            flags.append(f"single_token_fraction:{token}:{count / len(tokens):.6f}")
        longest = current = 1
        for index in range(1, len(tokens)):
            current = current + 1 if tokens[index] == tokens[index - 1] else 1
            longest = max(longest, current)
        if longest >= int(rule["consecutive_identical_token_run"]):
            flags.append(f"consecutive_identical_token_run:{longest}")
        grams = Counter(tuple(tokens[index:index + 5]) for index in range(len(tokens) - 4))
        if grams:
            gram, occurrences = grams.most_common(1)[0]
            coverage = occurrences * 5 / len(tokens)
            if occurrences >= int(rule["five_token_sequence_occurrences"]) and coverage >= float(rule["five_token_sequence_token_coverage"]):
                flags.append(f"five_token_sequence_occurrences:{occurrences}:coverage:{coverage:.6f}:{' '.join(gram)}")
    return {"normalized_tokens": len(tokens), "degenerate_output": bool(flags), "degeneration_flags": flags}


def run_specialist(
    *, lane: str, matter: str, specialist: str, frozen: Mapping[str, Any],
    manifest_path: Path,
) -> dict[str, Any]:
    key = specialist_key(lane, matter, specialist)
    started = {
        "cell_key": key, "status": "started", "kind": "specialist", "lane": lane,
        "matter_id": matter, "repetition": 1, "specialist_type": specialist,
    }
    BASE.append_manifest(manifest_path, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r1" / "memos" / specialist
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt_path = EXPERIMENT_DIR / f"{specialist}-view-instructions-v1.md"
    prompt = prompt_path.read_text(encoding="utf-8")
    packet = rules_packet(frozen) if specialist == "rules" else casebook_packet(frozen)
    messages = stage_messages(
        question=frozen["matters"][matter]["question"], prompt=prompt,
        sources=packet, name=f"{specialist}_view",
    )
    schema = json.loads((EXPERIMENT_DIR / "memo-only-schema-v1.json").read_text(encoding="utf-8"))
    (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
    (artifact_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    try:
        result = BASE.build_model_client(BASE.model_choice(frozen, lane)).call(messages, schema=schema)
        raw = result.text or ""
        parsed = parse_memo(raw)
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


def memo_for_condition(
    *, lane: str, matter: str, condition: str,
    state: Mapping[str, Mapping[str, Any]],
) -> tuple[str | None, str | None, str]:
    specialist = {"S1": "rules", "S2": "casebook"}.get(condition)
    if specialist is None:
        return None, None, "not_applicable"
    record = state.get(specialist_key(lane, matter, specialist))
    if not record or record.get("status") != "answered":
        return None, specialist, str(record.get("status") if record else "missing")
    path = ROOT / record["artifact_dir"] / "memo.md"
    memo = path.read_text(encoding="utf-8")
    if BASE.sha256_text(memo) != record.get("memo_sha256"):
        raise RuntimeError(f"Specialist memo changed before final call: {lane}:{matter}:{specialist}")
    return memo, specialist, "answered"


def run_final(
    *, lane: str, matter: str, condition: str, frozen: Mapping[str, Any],
    state: Mapping[str, Mapping[str, Any]], manifest_path: Path,
) -> dict[str, Any]:
    key = final_key(lane, matter, condition)
    draft_record = frozen["drafts"][f"{lane}:{matter}:r1"]
    draft = (ROOT / draft_record["artifact_path"]).read_text(encoding="utf-8")
    if BASE.sha256_text(draft) != draft_record["sha256"]:
        raise RuntimeError(f"Stored draft mismatch before final call: {key}")
    memo, memo_type, memo_status = memo_for_condition(lane=lane, matter=matter, condition=condition, state=state)
    started = {
        "cell_key": key, "status": "started", "kind": "final", "lane": lane,
        "matter_id": matter, "repetition": 1, "condition": condition,
        "draft_condition": "A", "draft_sha256": draft_record["sha256"],
        "memo_type": memo_type, "memo_status": memo_status,
        "memo_sha256": BASE.sha256_text(memo) if memo else None,
    }
    BASE.append_manifest(manifest_path, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r1" / condition
    artifact_dir.mkdir(parents=True, exist_ok=True)
    messages = auditor_messages(
        question=frozen["matters"][matter]["question"], draft=draft,
        memo=memo, memo_type=memo_type, sources=rules_packet(frozen),
        frozen=frozen, condition=condition,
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
            **(degeneration(answer, frozen) if answer else {"normalized_tokens": 0, "degenerate_output": False, "degeneration_flags": []}),
            "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact_dir.relative_to(ROOT))}
    BASE.append_manifest(manifest_path, record)
    print("FINAL_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def resolved_judge_prompt(frozen: Mapping[str, Any], matter: str) -> str:
    base = (ROOT / "prompts" / "judge.md").read_text(encoding="utf-8").rstrip()
    checks = "\n".join(f"{index}. {item}" for index, item in enumerate(frozen["matters"][matter]["required_issue_checks"], start=1))
    guards = "\n".join(f"- {item}" for item in frozen["matters"][matter]["error_guards"])
    source_guard = (EXPERIMENT_DIR / "evaluator-source-guard-v1.md").read_text(encoding="utf-8")
    return (
        f"{base}\n\nFrozen issue checklist:\n{checks}\n\nFrozen error guards:\n{guards}\n\n"
        f"{source_guard.rstrip()}\n\nEvaluate every checklist item and guard. Treat a missing material item as coverage loss and an incorrect or overstated proposition as accuracy loss. The checklist and source guard are evaluator-only."
    )


def judge_prompt(
    *, frozen: Mapping[str, Any], matter: str, answers: Mapping[str, str],
    labels: Mapping[str, str],
) -> str:
    primary = "\n".join(f"- {source['name']}: {source['final_url']}" for source in frozen["sources"])
    rules = frozen["internal_aids"]["rules"]
    candidates = "\n\n".join(
        f"{label.replace('_', ' ').title()}:\n{answers[condition]}"
        for label, condition in labels.items()
    )
    return "\n\n".join((
        resolved_judge_prompt(frozen, matter),
        f"Question:\n{frozen['matters'][matter]['question']}",
        "Official primary-source provenance available to every final auditor:\n" + primary,
        f"Internal matched-rule aid available to every final auditor:\n- {rules['name']} ({rules['id']})\nThis aid is candidate context, not primary authority.",
        candidates,
        "Score only the neutral candidate labels. Do not infer provider, model, condition, specialist, or harness identity.",
    ))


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
                raise RuntimeError(f"Final answer changed before judging: {key}")
            answers[condition] = answer
            hashes[condition] = digest
    mapping = frozen["schedule"]["judge_pairs"][f"{lane}:{matter}:r1:{contrast_id}"]
    labels = {label: condition for label, condition in mapping.items() if condition in answers}
    started = {
        "cell_key": key, "status": "started", "kind": "judge", "lane": lane,
        "matter_id": matter, "repetition": 1, "contrast": contrast_id,
        "numerator": numerator, "denominator": denominator,
        "mapping": labels, "answer_sha256": hashes,
    }
    BASE.append_manifest(manifest_path, started)
    if not answers:
        record = {**started, "status": "no_candidates"}
        BASE.append_manifest(manifest_path, record)
        return record
    artifact_dir = ARTIFACT_ROOT / lane / matter / "r1" / "judge" / contrast_id
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = judge_prompt(frozen=frozen, matter=matter, answers=answers, labels=labels)
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        runner = BASE.CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = runner(prompt, artifact_dir)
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
        for specialist in frozen["schedule"]["specialist_orders"][f"{lane}:{matter}:r1"]:
            key = specialist_key(lane, matter, specialist)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete specialist cannot be retried: {key}")
            else:
                state[key] = run_specialist(lane=lane, matter=matter, specialist=specialist, frozen=frozen, manifest_path=path)
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for condition in frozen["schedule"]["final_orders"][f"{lane}:{matter}:r1"]:
            key = final_key(lane, matter, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete final cannot be retried: {key}")
            else:
                state[key] = run_final(lane=lane, matter=matter, condition=condition, frozen=frozen, state=state, manifest_path=path)
    print(f"CANDIDATE_LANE_COMPLETE lane={lane} terminal={sum(record.get('status') in terminal for record in state.values())}/20", flush=True)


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
                state[key] = run_judge(lane=lane, matter=matter, contrast=contrast, frozen=frozen, candidate_state=candidates, manifest_path=path)
    print(f"JUDGE_LANE_COMPLETE lane={lane} terminal={sum(record.get('status') in terminal for record in state.values())}/12", flush=True)


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    matter = frozen["schedule"]["blocks"][0]["matter_id"]
    question = frozen["matters"][matter]["question"]
    draft = (ROOT / frozen["drafts"][f"{lane}:{matter}:r1"]["artifact_path"]).read_text(encoding="utf-8")
    rules_prompt = (EXPERIMENT_DIR / "rules-view-instructions-v1.md").read_text(encoding="utf-8")
    case_prompt = (EXPERIMENT_DIR / "casebook-view-instructions-v1.md").read_text(encoding="utf-8")
    rule_messages = stage_messages(question=question, prompt=rules_prompt, sources=rules_packet(frozen), name="rules_view")
    case_messages = stage_messages(question=question, prompt=case_prompt, sources=casebook_packet(frozen), name="casebook_view")
    rule_blob = json.dumps(rule_messages)
    case_blob = json.dumps(case_messages)
    case_text = (ROOT / frozen["internal_aids"]["casebook"]["path"]).read_text(encoding="utf-8")
    rule_text = (ROOT / frozen["internal_aids"]["rules"]["path"]).read_text(encoding="utf-8")
    if draft in rule_blob or draft in case_blob:
        raise RuntimeError("A specialist received the stored draft")
    if case_text not in case_messages[1]["content"] or rule_text in case_messages[1]["content"]:
        raise RuntimeError("Casebook specialist context is not isolated")
    if rule_text not in rule_messages[1]["content"] or case_text in rule_messages[1]["content"]:
        raise RuntimeError("Rules specialist context is not isolated")
    for source in frozen["sources"]:
        name = source["name"]
        if name not in rule_blob or name in case_blob:
            raise RuntimeError(f"Specialist official-source isolation failed: {name}")
    sentinels = {"S0": None, "S1": "RULE_MEMO_SENTINEL", "S2": "CASE_MEMO_SENTINEL"}
    for condition, sentinel in sentinels.items():
        memo_type = {"S1": "rules", "S2": "casebook"}.get(condition)
        messages = auditor_messages(question=question, draft=draft, memo=sentinel, memo_type=memo_type, sources=rules_packet(frozen), frozen=frozen, condition=condition)
        content = "\n".join(message["content"] for message in messages)
        if draft not in content or rule_text not in content or case_text in content:
            raise RuntimeError(f"Final auditor context failed for {condition}")
        if sentinel and sentinel not in content:
            raise RuntimeError(f"Specialist memo missing from {condition}")
    specialist_first = [frozen["schedule"]["specialist_orders"][f"{lane}:{block['matter_id']}:r1"][0] for block in frozen["schedule"]["blocks"]]
    if Counter(specialist_first) != Counter({"rules": 2, "casebook": 2}):
        raise RuntimeError(f"Specialist order is not balanced for {lane}")
    for contrast in frozen["contrasts"]:
        labels = [frozen["schedule"]["judge_pairs"][f"{lane}:{block['matter_id']}:r1:{contrast['id']}"]["candidate_a"] for block in frozen["schedule"]["blocks"]]
        if Counter(labels) != Counter({contrast["numerator"]: 2, contrast["denominator"]: 2}):
            raise RuntimeError(f"Judge labels are not balanced for {lane}:{contrast['id']}")
    print(json.dumps({
        "status": "PASS", "lane": lane, "model": frozen["models"][lane],
        "specialist_calls": 8, "final_calls": 12, "judge_calls": 12,
        "specialist_first_balance": dict(Counter(specialist_first)),
        "final_first": [frozen["schedule"]["final_orders"][f"{lane}:{block['matter_id']}:r1"][0] for block in frozen["schedule"]["blocks"]],
        "memo_word_limit": frozen["memo_word_limit"], "final_word_limit": frozen["final_word_limit"],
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
