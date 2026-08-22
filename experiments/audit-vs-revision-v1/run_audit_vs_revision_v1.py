"""Run one lane of the frozen C2-versus-E mechanism experiment."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "audit-vs-revision-v1"
PARENT_DIR = ROOT / "experiments" / "joint-credit-transfer-v1"
BASE_RUNNER_PATH = ROOT / "experiments" / "joint-credit-packet" / "run_joint_credit_v1.py"
MANIFEST_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
ARTIFACT_ROOT = EXPERIMENT_DIR / "run-v1"
PREFIX = "audit-vs-revision-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("C2", "E")


def load_base() -> Any:
    spec = importlib.util.spec_from_file_location("audit_revision_base", BASE_RUNNER_PATH)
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
    for key, draft in frozen["drafts"].items():
        if BASE.sha256_bytes((ROOT / draft["artifact_path"]).read_bytes()) != draft["sha256"]:
            raise RuntimeError(f"Stored A draft changed: {key}")
    if len(frozen["schedule"]["blocks"]) != 8:
        raise RuntimeError("Frozen schedule has the wrong block count")
    if len(frozen["schedule"]["candidate_orders"]) != 24:
        raise RuntimeError("Frozen candidate schedule has the wrong size")
    if len(frozen["schedule"]["judge_pairs"]) != 24:
        raise RuntimeError("Frozen judge schedule has the wrong size")
    return frozen


def candidate_manifest(lane: str) -> Path:
    return EXPERIMENT_DIR / f"candidate-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return EXPERIMENT_DIR / f"judge-manifest-{lane}-v1.jsonl"


def candidate_key(lane: str, matter: str, repetition: int, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:{condition}"


def judge_key(lane: str, matter: str, repetition: int) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:judge:C2-E"


def source_packet(frozen: Mapping[str, Any]) -> dict[str, Any]:
    packet: dict[str, Any] = {}
    for source in frozen["sources"]:
        packet[source["id"]] = BASE.SourceRecord(
            id=source["id"],
            kind="url",
            name=source["name"],
            origin=source["origin"],
            final_url=source["final_url"],
            text=(ROOT / source["text_path"]).read_text(encoding="utf-8"),
            sha256=source["sha256"],
            loaded_at=source["loaded_at"],
        )
    aid = frozen["internal_aid"]
    path = ROOT / aid["path"]
    text = path.read_text(encoding="utf-8")
    packet[aid["id"]] = BASE.SourceRecord(
        id=aid["id"],
        kind="local_text",
        name=aid["name"],
        origin=f"local:{aid['path']}",
        final_url=None,
        text=text,
        sha256=BASE.sha256_text(text),
        loaded_at=frozen["frozen_at"],
    )
    return packet


def condition_instruction(condition: str, frozen: Mapping[str, Any]) -> str:
    if condition == "C2":
        specific = (PARENT_DIR / "audit-instructions-v1.md").read_text(encoding="utf-8")
    elif condition == "E":
        specific = (EXPERIMENT_DIR / "neutral-revision-instructions-v1.md").read_text(encoding="utf-8")
    else:
        raise ValueError(f"Unexpected condition: {condition}")
    return (
        f"{specific.rstrip()}\n\n"
        "Shared output constraint: Return only the complete revised answer. "
        f"Use no more than {frozen['word_limit']} words."
    )


def prompt_messages(
    *, question: str, draft: str, core: str, sources: Mapping[str, Any],
    condition: str, frozen: Mapping[str, Any],
) -> list[dict[str, str]]:
    instruction = condition_instruction(condition, frozen)
    prompt = f"{core.rstrip()}\n\n---\n\n{instruction}"
    state = BASE.RunState(
        run_id=f"{PREFIX}-{condition}",
        arm="staged",
        question=question,
        sources=dict(sources),
        history=[
            {"role": "user", "content": question},
            {"role": "assistant", "content": draft},
            {
                "role": "user",
                "content": (
                    "Revise the exact preceding draft under the supplied revision "
                    "instructions. Return the complete revised answer."
                ),
            },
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
    return [
        {"role": "system", "content": prompt},
        {"role": "user", "content": request},
    ]


def degeneration(answer: str, frozen: Mapping[str, Any]) -> dict[str, Any]:
    rule = frozen["degeneration_rule"]
    tokens = re.findall(r"[a-z0-9§]+", answer.lower())
    flags: list[str] = []
    if len(tokens) >= int(rule["minimum_normalized_tokens"]):
        counts = Counter(tokens)
        token, count = counts.most_common(1)[0]
        fraction = count / len(tokens)
        if fraction >= float(rule["single_token_fraction"]):
            flags.append(f"single_token_fraction:{token}:{fraction:.6f}")
        longest = 1
        current = 1
        for index in range(1, len(tokens)):
            if tokens[index] == tokens[index - 1]:
                current += 1
                longest = max(longest, current)
            else:
                current = 1
        if longest >= int(rule["consecutive_identical_token_run"]):
            flags.append(f"consecutive_identical_token_run:{longest}")
        five_grams = Counter(tuple(tokens[index:index + 5]) for index in range(len(tokens) - 4))
        if five_grams:
            gram, occurrences = five_grams.most_common(1)[0]
            coverage = occurrences * 5 / len(tokens)
            if (
                occurrences >= int(rule["five_token_sequence_occurrences"])
                and coverage >= float(rule["five_token_sequence_token_coverage"])
            ):
                flags.append(
                    f"five_token_sequence_occurrences:{occurrences}:"
                    f"coverage:{coverage:.6f}:{' '.join(gram)}"
                )
    return {
        "normalized_tokens": len(tokens),
        "degenerate_output": bool(flags),
        "degeneration_flags": flags,
    }


def run_candidate_call(
    *, lane: str, matter: str, repetition: int, condition: str,
    frozen: Mapping[str, Any], packet: Mapping[str, Any], manifest_path: Path,
) -> dict[str, Any]:
    key = candidate_key(lane, matter, repetition, condition)
    draft_record = frozen["drafts"][f"{lane}:{matter}:r{repetition}"]
    draft = (ROOT / draft_record["artifact_path"]).read_text(encoding="utf-8")
    draft_sha256 = BASE.sha256_text(draft)
    if draft_sha256 != draft_record["sha256"]:
        raise RuntimeError(f"Stored draft mismatch before call: {key}")
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "candidate",
        "lane": lane,
        "matter_id": matter,
        "repetition": repetition,
        "condition": condition,
        "draft_condition": "A",
        "draft_sha256": draft_sha256,
    }
    BASE.append_manifest(manifest_path, started)
    artifact_dir = ARTIFACT_ROOT / lane / matter / f"r{repetition}" / condition
    artifact_dir.mkdir(parents=True, exist_ok=True)
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    schema = json.loads((ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json").read_text(encoding="utf-8"))
    messages = prompt_messages(
        question=frozen["matters"][matter]["question"],
        draft=draft,
        core=core,
        sources=packet,
        condition=condition,
        frozen=frozen,
    )
    (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
    (artifact_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    try:
        result = BASE.build_model_client(BASE.model_choice(frozen, lane)).call(messages, schema=schema)
        raw = result.text or ""
        parsed = BASE.parse_answer(raw)
        (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
        (artifact_dir / "parsed-output.json").write_text(json.dumps(parsed, indent=2) + "\n", encoding="utf-8")
        answer = parsed["answer"]
        degenerate = degeneration(answer, frozen) if answer else {
            "normalized_tokens": 0,
            "degenerate_output": False,
            "degeneration_flags": [],
        }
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
            "word_limit": frozen["word_limit"],
            "word_limit_compliant": bool(answer) and len(answer.split()) <= frozen["word_limit"],
            **degenerate,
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
    print("CANDIDATE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def resolved_judge_prompt(base: str, matter: Mapping[str, Any]) -> str:
    checks = "\n".join(
        f"{index}. {item}" for index, item in enumerate(matter["required_issue_checks"], start=1)
    )
    guards = "\n".join(f"- {item}" for item in matter["error_guards"])
    return (
        f"{base.rstrip()}\n\nFrozen issue checklist for this matter:\n{checks}\n\n"
        f"Frozen error guards:\n{guards}\n\n"
        "Evaluate each candidate against every checklist item and error guard. "
        "Treat a missing material item as a coverage loss and an incorrect or "
        "overstated proposition as an accuracy loss. Do not infer content that "
        "the candidate did not state. The checklist is evaluator-only.\n"
    )


def judge_prompt(
    *, frozen: Mapping[str, Any], matter: str, answers: Mapping[str, str],
    labels: Mapping[str, str],
) -> str:
    base = resolved_judge_prompt(
        (ROOT / "prompts" / "judge.md").read_text(encoding="utf-8"),
        frozen["matters"][matter],
    )
    primary = "\n".join(
        f"- {source['name']}: {source['final_url']}" for source in frozen["sources"]
    )
    aid = frozen["internal_aid"]
    candidates = "\n\n".join(
        f"{label.replace('_', ' ').title()}:\n{answers[condition]}"
        for label, condition in labels.items()
    )
    return "\n\n".join((
        base,
        f"Question:\n{frozen['matters'][matter]['question']}",
        "Official primary-source provenance available to both candidates:\n" + primary,
        (
            "Internal reasoning aid available to both candidates:\n"
            f"- {aid['name']} ({aid['id']})\n"
            "This aid is supplied candidate context, not primary authority. Do not "
            "describe it as unavailable or fabricated. Continue to score whether "
            "official authority supports material legal claims."
        ),
        candidates,
        "Score only the neutral candidate labels supplied above. Do not infer or "
        "discuss provider, model, condition, or harness identity.",
    ))


def run_judge_call(
    *, lane: str, matter: str, repetition: int, frozen: Mapping[str, Any],
    candidate_state: Mapping[str, Mapping[str, Any]], manifest_path: Path,
) -> dict[str, Any]:
    key = judge_key(lane, matter, repetition)
    answers: dict[str, str] = {}
    hashes: dict[str, str] = {}
    for condition in CONDITIONS:
        record = candidate_state.get(candidate_key(lane, matter, repetition, condition))
        if record and record.get("status") == "answered":
            path = ROOT / record["artifact_dir"] / "answer.md"
            answer = path.read_text(encoding="utf-8")
            digest = BASE.sha256_text(answer)
            if digest != record.get("answer_sha256"):
                raise RuntimeError(f"Candidate changed before judging: {key}")
            answers[condition] = answer
            hashes[condition] = digest
    mapping = frozen["schedule"]["judge_pairs"][f"{lane}:{matter}:r{repetition}"]
    labels = {label: condition for label, condition in mapping.items() if condition in answers}
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "judge",
        "lane": lane,
        "matter_id": matter,
        "repetition": repetition,
        "contrast": "C2-E",
        "numerator": "C2",
        "denominator": "E",
        "mapping": labels,
        "answer_sha256": hashes,
    }
    BASE.append_manifest(manifest_path, started)
    if not answers:
        record = {**started, "status": "no_candidates"}
        BASE.append_manifest(manifest_path, record)
        return record
    artifact_dir = ARTIFACT_ROOT / lane / matter / f"r{repetition}" / "judge" / "C2-E"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = judge_prompt(frozen=frozen, matter=matter, answers=answers, labels=labels)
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
    BASE.append_manifest(manifest_path, record)
    print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_candidates(lane: str, frozen: Mapping[str, Any]) -> None:
    path = candidate_manifest(lane)
    state = BASE.manifest_state(path)
    packet = source_packet(frozen)
    terminal = {"answered", "no_answer", "provider_error"}
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        repetition = int(block["repetition"])
        order = frozen["schedule"]["candidate_orders"][f"{lane}:{matter}:r{repetition}"]
        for condition in order:
            key = candidate_key(lane, matter, repetition, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
                continue
            if prior:
                raise RuntimeError(f"Incomplete candidate cannot be retried: {key}")
            state[key] = run_candidate_call(
                lane=lane,
                matter=matter,
                repetition=repetition,
                condition=condition,
                frozen=frozen,
                packet=packet,
                manifest_path=path,
            )
    records = [record for record in state.values() if record.get("kind") == "candidate"]
    print(f"CANDIDATE_LANE_COMPLETE lane={lane} terminal={len(records)}/16", flush=True)


def run_judges(lane: str, frozen: Mapping[str, Any]) -> None:
    candidates = BASE.manifest_state(candidate_manifest(lane))
    path = judge_manifest(lane)
    state = BASE.manifest_state(path)
    terminal = {"complete", "judge_error", "no_candidates"}
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        repetition = int(block["repetition"])
        key = judge_key(lane, matter, repetition)
        prior = state.get(key)
        if prior and prior.get("status") in terminal:
            print(f"SKIP {key} {prior['status']}", flush=True)
            continue
        if prior:
            raise RuntimeError(f"Incomplete judge cannot be retried: {key}")
        state[key] = run_judge_call(
            lane=lane,
            matter=matter,
            repetition=repetition,
            frozen=frozen,
            candidate_state=candidates,
            manifest_path=path,
        )
    records = [record for record in state.values() if record.get("kind") == "judge"]
    print(f"JUDGE_LANE_COMPLETE lane={lane} terminal={len(records)}/8", flush=True)


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    BASE.verify_live_models(frozen)
    packet = source_packet(frozen)
    sample = frozen["schedule"]["blocks"][0]
    matter = sample["matter_id"]
    repetition = int(sample["repetition"])
    draft_record = frozen["drafts"][f"{lane}:{matter}:r{repetition}"]
    draft = (ROOT / draft_record["artifact_path"]).read_text(encoding="utf-8")
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    blobs = {}
    for condition in CONDITIONS:
        messages = prompt_messages(
            question=frozen["matters"][matter]["question"],
            draft=draft,
            core=core,
            sources=packet,
            condition=condition,
            frozen=frozen,
        )
        blob = json.dumps(messages)
        if not any(draft in message["content"] for message in messages):
            raise RuntimeError(f"Exact stored draft missing from {condition} prompt")
        if frozen["internal_aid"]["name"] not in blob:
            raise RuntimeError(f"Matched rules missing from {condition} prompt")
        blobs[condition] = len(blob)
    orders = [
        frozen["schedule"]["candidate_orders"][
            f"{lane}:{block['matter_id']}:r{block['repetition']}"
        ][0]
        for block in frozen["schedule"]["blocks"]
    ]
    if Counter(orders) != Counter({"C2": 4, "E": 4}):
        raise RuntimeError(f"Candidate order is not balanced for {lane}: {orders}")
    labels = [
        frozen["schedule"]["judge_pairs"][
            f"{lane}:{block['matter_id']}:r{block['repetition']}"
        ]["candidate_a"]
        for block in frozen["schedule"]["blocks"]
    ]
    if Counter(labels) != Counter({"C2": 4, "E": 4}):
        raise RuntimeError(f"Judge labels are not balanced for {lane}: {labels}")
    print(json.dumps({
        "status": "PASS",
        "lane": lane,
        "model": frozen["models"][lane],
        "candidate_calls": 16,
        "judge_calls": 8,
        "candidate_a_balance": dict(Counter(labels)),
        "first_condition_balance": dict(Counter(orders)),
        "sample_message_characters": blobs,
        "word_limit": frozen["word_limit"],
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
