"""Run one isolated provider lane of the frozen Joint Credit v1 experiment."""

from __future__ import annotations

import argparse
import hashlib
import json
import urllib.request
from pathlib import Path
from typing import Any, Mapping

from altbench.contracts import ModelChoice, RunState, SourceRecord, StageContext
from altbench.judge import CodexJudgeRunner, DIMENSION_WEIGHTS
from altbench.memory import FullContextMemoryStrategy
from altbench.providers import build_model_client
from altbench.stages import PromptStage


ROOT = Path(__file__).resolve().parents[2]
PACKET_DIR = ROOT / "experiments" / "joint-credit-packet"
MANIFEST_PATH = PACKET_DIR / "freeze-manifest-v1.json"
ARTIFACT_ROOT = PACKET_DIR / "joint-credit-full-v1"
PREFIX = "joint-credit-full-v1"
CORE_PATH = ROOT / "prompts" / "core.md"
JUDGE_PATH = ROOT / "prompts" / "judge.md"
RULES_PATH = PACKET_DIR / "matched-rule-summary-v1.md"
CASEBOOK_PATH = PACKET_DIR / "casebook-v1.md"
PLAYBOOK_PATH = PACKET_DIR / "playbook-v1.md"
AUDIT_PATH = PACKET_DIR / "audit-instructions-v1.md"
SCHEMA_PATH = ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json"
API_ROOT = "http://127.0.0.1:8765/api"
CONTRASTS = (
    ("B-A", "B", "A"),
    ("C-A", "C", "A"),
    ("D-B", "D", "B"),
    ("D-C", "D", "C"),
    ("D-A", "D", "A"),
)


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


def append_manifest(path: Path, record: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True) + "\n")


def manifest_state(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if not path.exists():
        return state
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            state[record["cell_key"]] = record
    return state


def load_frozen() -> dict[str, Any]:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if manifest.get("version") != PREFIX:
        raise RuntimeError("Unexpected freeze manifest version")
    for relative, expected in manifest["artifacts"].items():
        path = ROOT / relative
        actual = sha256_bytes(path.read_bytes())
        if actual != expected:
            raise RuntimeError(f"Frozen artifact hash mismatch: {relative}: {actual}")
    for source in manifest["sources"]:
        raw_path = ROOT / source["raw_path"]
        text_path = ROOT / source["text_path"]
        if sha256_bytes(raw_path.read_bytes()) != source["raw_sha256"]:
            raise RuntimeError(f"Frozen raw source hash mismatch: {source['id']}")
        if sha256_bytes(text_path.read_bytes()) != source["sha256"]:
            raise RuntimeError(f"Frozen text source hash mismatch: {source['id']}")
    judge_pairs = manifest["schedule"]["judge_pairs"]
    if len(manifest["schedule"]["candidate_blocks"]) != 8 or len(judge_pairs) != 120:
        raise RuntimeError("Frozen execution schedule has the wrong size")
    return manifest


def verify_live_models(manifest: Mapping[str, Any]) -> None:
    with urllib.request.urlopen(f"{API_ROOT}/bootstrap", timeout=60) as response:
        bootstrap = json.load(response)
    providers = {item["name"]: item for item in bootstrap["providers"]}
    selections = list(manifest["models"].values()) + [manifest["judge"]]
    for selection in selections:
        provider = providers.get(selection["provider"])
        if not provider or selection["model"] not in provider.get("models", []):
            raise RuntimeError(
                f"Exact model is absent: {selection['provider']}/{selection['model']}"
            )
        if selection["effort"] not in provider.get("efforts", []):
            raise RuntimeError(
                "Exact effort is absent: "
                f"{selection['provider']}/{selection['model']}/{selection['effort']}"
            )


def model_choice(manifest: Mapping[str, Any], lane: str) -> ModelChoice:
    selected = manifest["models"][lane]
    return ModelChoice(selected["provider"], selected["model"], selected["effort"])


def local_record(path: Path, source_id: str, loaded_at: str) -> SourceRecord:
    text = path.read_text(encoding="utf-8")
    relative = str(path.relative_to(ROOT))
    return SourceRecord(
        id=source_id,
        kind="local_text",
        name=path.name,
        origin=f"local:{relative}",
        final_url=None,
        text=text,
        sha256=sha256_text(text),
        loaded_at=loaded_at,
    )


def source_packets(manifest: Mapping[str, Any]) -> dict[str, dict[str, SourceRecord]]:
    official: dict[str, SourceRecord] = {}
    for source in manifest["sources"]:
        official[source["id"]] = SourceRecord(
            id=source["id"],
            kind="url",
            name=source["name"],
            origin=source["origin"],
            final_url=source["final_url"],
            text=(ROOT / source["text_path"]).read_text(encoding="utf-8"),
            sha256=source["sha256"],
            loaded_at=source["loaded_at"],
        )
    loaded_at = manifest["frozen_at"]
    rules = local_record(RULES_PATH, "T1-rules", loaded_at)
    casebook = local_record(CASEBOOK_PATH, "T2-casebook", loaded_at)
    playbook = local_record(PLAYBOOK_PATH, "T3-playbook", loaded_at)
    rules_packet = {**official, rules.id: rules}
    full_packet = {**rules_packet, casebook.id: casebook, playbook.id: playbook}
    return {"A": rules_packet, "B": full_packet, "C": rules_packet, "D": full_packet}


def prompt_messages(
    *,
    question: str,
    core: str,
    sources: Mapping[str, SourceRecord],
    condition: str,
    draft: str | None = None,
    audit: str = "",
) -> list[dict[str, str]]:
    if condition in {"A", "B"}:
        prompt = core
        history = [{"role": "user", "content": question}]
        arm = "raw"
    else:
        if not draft:
            raise ValueError("A revision requires the exact stored draft")
        prompt = f"{core.rstrip()}\n\n---\n\n{audit}"
        history = [
            {"role": "user", "content": question},
            {"role": "assistant", "content": draft},
            {
                "role": "user",
                "content": (
                    "Audit and revise the preceding draft under the source-grounded "
                    "audit instructions. Return the complete revised answer."
                ),
            },
        ]
        arm = "staged"
    state = RunState(
        run_id=f"direct-{condition}",
        arm=arm,
        question=question,
        sources=dict(sources),
        history=history,
    )
    memory = FullContextMemoryStrategy().prepare("answer", state)
    context = StageContext(
        name="answer",
        prompt=prompt,
        run_state=state,
        memory=memory,
        search_enabled=False,
        fetch_selection_enabled=False,
    )
    request = PromptStage("answer", model=None)._request(context)
    return [
        {"role": "system", "content": prompt},
        {"role": "user", "content": request},
    ]


def parse_answer(raw: str) -> dict[str, Any]:
    errors: list[str] = []
    value: Any = None
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON: {exc}")
    answer: str | None = None
    if isinstance(value, dict):
        candidate = value.get("answer")
        if isinstance(candidate, str) and candidate.strip():
            answer = candidate.strip()
        else:
            errors.append("answer must be a non-empty string")
        if set(value) != {"answer"}:
            errors.append("top-level fields must be ['answer']")
    if answer is None and raw.strip():
        answer = raw.strip()
    return {"answer": answer, "schema_valid": not errors, "parse_errors": errors}


def candidate_key(lane: str, matter_id: str, repetition: int, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter_id}:r{repetition}:{condition}"


def candidate_artifact_dir(lane: str, matter_id: str, repetition: int, condition: str) -> Path:
    return ARTIFACT_ROOT / lane / matter_id / f"r{repetition}" / condition


def run_candidate_call(
    *,
    lane: str,
    matter_id: str,
    repetition: int,
    condition: str,
    question: str,
    core: str,
    audit: str,
    schema: Mapping[str, Any],
    sources: Mapping[str, SourceRecord],
    manifest_path: Path,
    draft_record: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    key = candidate_key(lane, matter_id, repetition, condition)
    draft: str | None = None
    draft_sha256: str | None = None
    draft_condition: str | None = None
    if draft_record is not None:
        draft_condition = str(draft_record["condition"])
        draft_path = ROOT / str(draft_record["artifact_dir"]) / "answer.md"
        draft = draft_path.read_text(encoding="utf-8")
        draft_sha256 = sha256_text(draft)
        if draft_sha256 != draft_record.get("answer_sha256"):
            raise RuntimeError(f"Stored draft changed before revision: {key}")
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "candidate",
        "lane": lane,
        "matter_id": matter_id,
        "repetition": repetition,
        "condition": condition,
        "draft_condition": draft_condition,
        "draft_sha256": draft_sha256,
    }
    append_manifest(manifest_path, started)
    artifact_dir = candidate_artifact_dir(lane, matter_id, repetition, condition)
    artifact_dir.mkdir(parents=True, exist_ok=True)
    messages = prompt_messages(
        question=question,
        core=core,
        sources=sources,
        condition=condition,
        draft=draft,
        audit=audit,
    )
    (artifact_dir / "messages.json").write_text(
        json.dumps(messages, indent=2) + "\n", encoding="utf-8"
    )
    (artifact_dir / "schema.json").write_text(
        json.dumps(schema, indent=2) + "\n", encoding="utf-8"
    )
    try:
        result = build_model_client(model_choice(load_frozen(), lane)).call(
            messages, schema=dict(schema)
        )
        raw = result.text or ""
        parsed = parse_answer(raw)
        (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
        (artifact_dir / "parsed-output.json").write_text(
            json.dumps(parsed, indent=2) + "\n", encoding="utf-8"
        )
        if parsed["answer"]:
            (artifact_dir / "answer.md").write_text(parsed["answer"], encoding="utf-8")
        record = {
            **started,
            "status": "answered" if parsed["answer"] else "no_answer",
            "schema_valid": parsed["schema_valid"],
            "parse_errors": parsed["parse_errors"],
            "raw_sha256": sha256_text(raw),
            "answer_sha256": sha256_text(parsed["answer"]) if parsed["answer"] else None,
            "answer_words": len(parsed["answer"].split()) if parsed["answer"] else 0,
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
    append_manifest(manifest_path, record)
    print("CANDIDATE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def resolved_judge_prompt(base: str, matter: Mapping[str, Any]) -> str:
    checks = "\n".join(
        f"{index}. {item}"
        for index, item in enumerate(matter["required_issue_checks"], start=1)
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


def judge_input(
    *,
    judge_prompt: str,
    question: str,
    provenance: list[dict[str, str]],
    answers: Mapping[str, str],
    labels: Mapping[str, str],
) -> str:
    source_lines = "\n".join(
        f"- {source['name']}: {source['location']}" for source in provenance
    )
    candidates = "\n\n".join(
        f"{label.replace('_', ' ').title()}:\n{answers[condition]}"
        for label, condition in labels.items()
    )
    return "\n\n".join((
        judge_prompt,
        f"Question:\n{question}",
        "Primary-source provenance available to the candidates:\n" + source_lines,
        candidates,
        "Score only the neutral candidate labels supplied above. Do not infer or "
        "discuss provider, model, condition, or harness identity.",
    ))


def normalize_profile(value: Any) -> dict[str, Any]:
    if not isinstance(value, Mapping) or not isinstance(value.get("dimensions"), Mapping):
        raise ValueError("Judge profile is invalid")
    dimensions: dict[str, dict[str, Any]] = {}
    for name in DIMENSION_WEIGHTS:
        raw = value["dimensions"].get(name)
        if not isinstance(raw, Mapping) or not isinstance(raw.get("score"), (int, float)):
            raise ValueError(f"Judge dimension is invalid: {name}")
        dimensions[name] = {
            "score": max(0.0, min(100.0, float(raw["score"]))),
            "rationale": str(raw.get("rationale", "")),
        }
    aggregate = sum(
        dimensions[name]["score"] * weight for name, weight in DIMENSION_WEIGHTS.items()
    )
    findings = value.get("material_findings", [])
    return {
        "dimensions": dimensions,
        "aggregate": round(aggregate, 3),
        "findings": [str(item) for item in findings] if isinstance(findings, list) else [],
    }


def run_judge_call(
    *,
    lane: str,
    matter_id: str,
    repetition: int,
    contrast: str,
    numerator: str,
    denominator: str,
    frozen: Mapping[str, Any],
    candidate_state: Mapping[str, Mapping[str, Any]],
    manifest_path: Path,
) -> dict[str, Any]:
    key = f"{PREFIX}:{lane}:{matter_id}:r{repetition}:judge:{contrast}"
    pair_records = {
        condition: candidate_state.get(candidate_key(lane, matter_id, repetition, condition))
        for condition in (numerator, denominator)
    }
    answers: dict[str, str] = {}
    answer_hashes: dict[str, str] = {}
    for condition, record in pair_records.items():
        if record and record.get("status") == "answered":
            path = ROOT / str(record["artifact_dir"]) / "answer.md"
            answer = path.read_text(encoding="utf-8")
            digest = sha256_text(answer)
            if digest != record.get("answer_sha256"):
                raise RuntimeError(f"Candidate answer changed before judging: {key}")
            answers[condition] = answer
            answer_hashes[condition] = digest
    frozen_mapping = frozen["schedule"]["judge_pairs"][
        f"{lane}:{matter_id}:r{repetition}:{contrast}"
    ]
    labels = {
        label: condition
        for label, condition in frozen_mapping.items()
        if condition in answers
    }
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "judge",
        "lane": lane,
        "matter_id": matter_id,
        "repetition": repetition,
        "contrast": contrast,
        "numerator": numerator,
        "denominator": denominator,
        "mapping": labels,
        "answer_sha256": answer_hashes,
    }
    append_manifest(manifest_path, started)
    if not answers:
        record = {**started, "status": "no_candidates"}
        append_manifest(manifest_path, record)
        return record
    matter = frozen["matters"][matter_id]
    provenance = [
        {"name": source["name"], "location": source["final_url"]}
        for source in frozen["sources"]
    ]
    prompt = judge_input(
        judge_prompt=resolved_judge_prompt(
            JUDGE_PATH.read_text(encoding="utf-8"), matter
        ),
        question=matter["question"],
        provenance=provenance,
        answers=answers,
        labels=labels,
    )
    artifact_dir = (
        ARTIFACT_ROOT / lane / matter_id / f"r{repetition}" / "judge" / contrast
    )
    artifact_dir.mkdir(parents=True, exist_ok=True)
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        runner = CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = runner(prompt, artifact_dir)
        raw_candidates = raw.get("candidates")
        if not isinstance(raw_candidates, Mapping):
            raise ValueError("Judge returned no candidates object")
        profiles = {
            condition: normalize_profile(raw_candidates.get(label))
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
    append_manifest(manifest_path, record)
    print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_candidates(lane: str, frozen: Mapping[str, Any]) -> None:
    manifest_path = PACKET_DIR / f"joint-credit-full-manifest-{lane}-v1.jsonl"
    state = manifest_state(manifest_path)
    packets = source_packets(frozen)
    core = CORE_PATH.read_text(encoding="utf-8")
    audit = AUDIT_PATH.read_text(encoding="utf-8")
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    terminal = {"answered", "no_answer", "provider_error", "no_draft"}
    for block in frozen["schedule"]["candidate_blocks"]:
        matter_id = block["matter_id"]
        repetition = int(block["repetition"])
        question = frozen["matters"][matter_id]["question"]
        for condition in block["direct_order"]:
            key = candidate_key(lane, matter_id, repetition, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
                continue
            if prior:
                raise RuntimeError(f"Incomplete candidate cannot be retried: {key}")
            state[key] = run_candidate_call(
                lane=lane,
                matter_id=matter_id,
                repetition=repetition,
                condition=condition,
                question=question,
                core=core,
                audit=audit,
                schema=schema,
                sources=packets[condition],
                manifest_path=manifest_path,
            )
        for condition in block["revision_order"]:
            key = candidate_key(lane, matter_id, repetition, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
                continue
            if prior:
                raise RuntimeError(f"Incomplete revision cannot be retried: {key}")
            draft_condition = "A" if condition == "C" else "B"
            draft_record = state.get(
                candidate_key(lane, matter_id, repetition, draft_condition)
            )
            if not draft_record or draft_record.get("status") != "answered":
                record = {
                    "cell_key": key,
                    "status": "no_draft",
                    "kind": "candidate",
                    "lane": lane,
                    "matter_id": matter_id,
                    "repetition": repetition,
                    "condition": condition,
                    "draft_condition": draft_condition,
                }
                append_manifest(manifest_path, record)
                state[key] = record
                continue
            state[key] = run_candidate_call(
                lane=lane,
                matter_id=matter_id,
                repetition=repetition,
                condition=condition,
                question=question,
                core=core,
                audit=audit,
                schema=schema,
                sources=packets[condition],
                manifest_path=manifest_path,
                draft_record=draft_record,
            )
    terminal_records = [
        record for key, record in state.items()
        if key.startswith(f"{PREFIX}:{lane}:") and record.get("kind") == "candidate"
    ]
    print(
        f"CANDIDATE_LANE_COMPLETE lane={lane} terminal={len(terminal_records)}/32",
        flush=True,
    )


def run_judges(lane: str, frozen: Mapping[str, Any]) -> None:
    candidate_manifest = PACKET_DIR / f"joint-credit-full-manifest-{lane}-v1.jsonl"
    judge_manifest = PACKET_DIR / f"joint-credit-full-judge-manifest-{lane}-v1.jsonl"
    candidate_state = manifest_state(candidate_manifest)
    judge_state = manifest_state(judge_manifest)
    terminal = {"complete", "judge_error", "no_candidates"}
    for block in frozen["schedule"]["candidate_blocks"]:
        matter_id = block["matter_id"]
        repetition = int(block["repetition"])
        for contrast, numerator, denominator in CONTRASTS:
            key = f"{PREFIX}:{lane}:{matter_id}:r{repetition}:judge:{contrast}"
            prior = judge_state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
                continue
            if prior:
                raise RuntimeError(f"Incomplete judge cannot be retried: {key}")
            judge_state[key] = run_judge_call(
                lane=lane,
                matter_id=matter_id,
                repetition=repetition,
                contrast=contrast,
                numerator=numerator,
                denominator=denominator,
                frozen=frozen,
                candidate_state=candidate_state,
                manifest_path=judge_manifest,
            )
    terminal_records = [
        record for key, record in judge_state.items()
        if key.startswith(f"{PREFIX}:{lane}:") and record.get("kind") == "judge"
    ]
    print(
        f"JUDGE_LANE_COMPLETE lane={lane} terminal={len(terminal_records)}/40",
        flush=True,
    )


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    verify_live_models(frozen)
    packets = source_packets(frozen)
    core = CORE_PATH.read_text(encoding="utf-8")
    audit = AUDIT_PATH.read_text(encoding="utf-8")
    matter = frozen["matters"]["CX-12"]
    direct = prompt_messages(
        question=matter["question"],
        core=core,
        sources=packets["B"],
        condition="B",
    )
    revision = prompt_messages(
        question=matter["question"],
        core=core,
        sources=packets["D"],
        condition="D",
        draft="Stored draft placeholder.",
        audit=audit,
    )
    candidate_blob = json.dumps({"direct": direct, "revision": revision})
    if any(item in candidate_blob for item in matter["required_issue_checks"]):
        raise RuntimeError("Evaluator checklist leaked into candidate messages")
    print(json.dumps({
        "status": "PASS",
        "lane": lane,
        "model": frozen["models"][lane],
        "candidate_blocks": len(frozen["schedule"]["candidate_blocks"]),
        "candidate_calls": 32,
        "judge_pairs": 40,
        "rules_sources": len(packets["A"]),
        "full_sources": len(packets["B"]),
        "largest_preflight_message_characters": max(
            sum(len(message["content"]) for message in direct),
            sum(len(message["content"]) for message in revision),
        ),
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=("luna", "gemini", "deepseek"))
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
