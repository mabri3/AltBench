"""Run one model lane of the frozen H6 source-grounded audit smoke test."""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Any, Mapping

from altbench.contracts import RunState, SourceRecord, StageContext
from altbench.judge import CodexJudgeRunner
from altbench.memory import FullContextMemoryStrategy
from altbench.providers import build_model_client
from altbench.stages import PromptStage
from run_hidden_work_record_v1 import (
    EXPECTED_SOURCE_HASHES,
    MODELS,
    ROOT,
    append_manifest,
    judge_input,
    manifest_state,
    messages_for,
    normalize_profile,
    parse_candidate,
    sha256_bytes,
    sha256_text,
    source_records,
    verify_live_models,
)
from run_playbook_full_v1 import QUESTIONS
from run_playbook_repair_v2 import resolved_judge_prompt


OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
ARTIFACT_ROOT = OUT_DIR / "source-grounded-audit-h6-v1"
REFERENCE_SNAPSHOT = (
    ROOT / ".altbench" / "runs" / "2bf17697056d40079d1980f6be50c978"
    / "starting-snapshot.json"
)
CORE_PATH = ROOT / "prompts" / "core.md"
JUDGE_PATH = ROOT / "prompts" / "judge.md"
AUDIT_PATH = OUT_DIR / "source-grounded-audit-h6-v1.md"
SCHEMA_PATH = OUT_DIR / "answer-only-schema-v1.json"
PREFIX = "source-grounded-audit-h6-v1"
EXPECTED_HASHES = {
    "reference_snapshot": "6182ec85e8dd67abe5148068cee9d35224c8ecea947d911949bf8e34997af870",
    "core": "32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e",
    "judge": "fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb",
    "audit": "68a7b40c6cef2f301d5a21ab850f436d19fe5a9f506078fa848f0b437e167a1c",
    "schema": "cde81d8b50cc1b75d60939851c52be053d28c526d9268874d0876a53a455f8c6",
}
EXPECTED_JUDGE_HASH = "d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb"


def load_and_verify() -> dict[str, Any]:
    paths = {
        "reference_snapshot": REFERENCE_SNAPSHOT,
        "core": CORE_PATH,
        "judge": JUDGE_PATH,
        "audit": AUDIT_PATH,
        "schema": SCHEMA_PATH,
    }
    actual = {name: sha256_bytes(path.read_bytes()) for name, path in paths.items()}
    if actual != EXPECTED_HASHES:
        raise RuntimeError(f"Frozen input hash mismatch: {actual}")
    snapshot = json.loads(REFERENCE_SNAPSHOT.read_text(encoding="utf-8"))
    source_hashes = tuple(source["sha256"] for source in snapshot["sources"])
    if source_hashes != EXPECTED_SOURCE_HASHES:
        raise RuntimeError(f"Source packet mismatch: {source_hashes}")
    judge = JUDGE_PATH.read_text(encoding="utf-8")
    judge_hash = sha256_text(resolved_judge_prompt(judge, "H6"))
    if judge_hash != EXPECTED_JUDGE_HASH:
        raise RuntimeError(f"Resolved H6 judge prompt mismatch: {judge_hash}")
    return {
        "snapshot": snapshot,
        "core": CORE_PATH.read_text(encoding="utf-8"),
        "judge": judge,
        "audit": AUDIT_PATH.read_text(encoding="utf-8"),
        "schema": json.loads(SCHEMA_PATH.read_text(encoding="utf-8")),
    }


def revision_messages(
    *, question: str, draft: str, core: str, audit: str,
    sources: Mapping[str, SourceRecord],
) -> list[dict[str, str]]:
    prompt = f"{core.rstrip()}\n\n---\n\n{audit}"
    revision_request = (
        "Audit and revise the preceding draft under the source-grounded audit "
        "instructions. Return the complete revised answer."
    )
    state = RunState(
        run_id="direct-source-grounded-audit",
        arm="staged",
        question=question,
        sources=dict(sources),
        history=[
            {"role": "user", "content": question},
            {"role": "assistant", "content": draft},
            {"role": "user", "content": revision_request},
        ],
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


def call_candidate(
    *, lane: str, condition: str, messages: list[dict[str, str]],
    schema: Mapping[str, Any], manifest: Path, draft_sha256: str | None = None,
) -> dict[str, Any]:
    cell_key = f"{PREFIX}:{lane}:H6:{condition}"
    append_manifest(manifest, {
        "cell_key": cell_key,
        "status": "started",
        "kind": "candidate",
        "lane": lane,
        "question_id": "H6",
        "condition": condition,
        "draft_sha256": draft_sha256,
    })
    artifact_dir = ARTIFACT_ROOT / lane / "H6" / condition
    artifact_dir.mkdir(parents=True, exist_ok=True)
    (artifact_dir / "messages.json").write_text(
        json.dumps(messages, indent=2) + "\n", encoding="utf-8"
    )
    (artifact_dir / "schema.json").write_text(
        json.dumps(schema, indent=2) + "\n", encoding="utf-8"
    )
    try:
        result = build_model_client(MODELS[lane]).call(messages, schema=schema)
        raw = result.text or ""
        parsed = parse_candidate(raw, "control")
        (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
        (artifact_dir / "parsed-output.json").write_text(
            json.dumps(parsed, indent=2) + "\n", encoding="utf-8"
        )
        if parsed["answer"]:
            (artifact_dir / "answer.md").write_text(parsed["answer"], encoding="utf-8")
        record = {
            "cell_key": cell_key,
            "status": "answered" if parsed["answer"] else "no_answer",
            "kind": "candidate",
            "lane": lane,
            "question_id": "H6",
            "condition": condition,
            "schema_valid": parsed["schema_valid"],
            "parse_errors": parsed["parse_errors"],
            "raw_sha256": sha256_text(raw),
            "answer_sha256": sha256_text(parsed["answer"]) if parsed["answer"] else None,
            "answer_words": len(parsed["answer"].split()) if parsed["answer"] else 0,
            "metrics": dict(result.metrics),
            "diagnostics": list(result.diagnostics),
            "draft_sha256": draft_sha256,
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            "cell_key": cell_key,
            "status": "provider_error",
            "kind": "candidate",
            "lane": lane,
            "question_id": "H6",
            "condition": condition,
            "draft_sha256": draft_sha256,
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    append_manifest(manifest, record)
    print("CANDIDATE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_judge(
    *, lane: str, frozen: Mapping[str, Any],
    candidates: Mapping[str, Mapping[str, Any]], manifest: Path,
) -> dict[str, Any]:
    cell_key = f"{PREFIX}:{lane}:H6:judge"
    answers = {
        condition: (ROOT / record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
        for condition, record in candidates.items()
        if record.get("status") == "answered"
    }
    if not answers:
        record = {
            "cell_key": cell_key,
            "status": "no_candidates",
            "kind": "judge",
            "lane": lane,
            "question_id": "H6",
        }
        append_manifest(manifest, record)
        return record
    conditions = list(answers)
    random.SystemRandom().shuffle(conditions)
    labels = {
        f"candidate_{chr(97 + index)}": value
        for index, value in enumerate(conditions)
    }
    append_manifest(manifest, {
        "cell_key": cell_key,
        "status": "started",
        "kind": "judge",
        "lane": lane,
        "question_id": "H6",
        "mapping": labels,
    })
    provenance = [
        {"name": source["name"], "location": source.get("final_url") or source["origin"]}
        for source in frozen["snapshot"]["sources"]
    ]
    prompt = judge_input(
        judge_prompt=resolved_judge_prompt(frozen["judge"], "H6"),
        question=QUESTIONS["H6"],
        provenance=provenance,
        answers=answers,
        labels=labels,
    )
    artifact_dir = ARTIFACT_ROOT / lane / "H6" / "judge"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        runner = CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = runner(prompt, artifact_dir)
        raw_candidates = raw.get("candidates")
        if not isinstance(raw_candidates, Mapping):
            raise ValueError("judge returned no candidates object")
        profiles = {
            condition: normalize_profile(raw_candidates.get(label))
            for label, condition in labels.items()
        }
        record = {
            "cell_key": cell_key,
            "status": "complete",
            "kind": "judge",
            "lane": lane,
            "question_id": "H6",
            "mapping": labels,
            "profiles": profiles,
            "comparison": str(raw.get("comparison", "")),
            "judge_latency_ms": diagnostics.get("latency_ms"),
            "judge_usage": diagnostics.get("usage", {}),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            "cell_key": cell_key,
            "status": "judge_error",
            "kind": "judge",
            "lane": lane,
            "question_id": "H6",
            "mapping": labels,
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    append_manifest(manifest, record)
    print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=tuple(MODELS))
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = load_and_verify()
    verify_live_models()
    if args.check_only:
        print(f"PASS: one H6 draft, one grounded revision, and one judge for {args.lane}")
        return
    manifest = OUT_DIR / f"source-grounded-audit-h6-manifest-{args.lane}-v1.jsonl"
    prior = manifest_state(manifest)
    sources = source_records(frozen["snapshot"])
    terminal_candidate = {"answered", "no_answer", "provider_error"}
    terminal_judge = {"complete", "judge_error", "no_candidates"}

    draft_key = f"{PREFIX}:{args.lane}:H6:draft"
    old_draft = prior.get(draft_key)
    if old_draft and old_draft["status"] in terminal_candidate:
        draft_record = old_draft
        print(f"SKIP {draft_key} {old_draft['status']}", flush=True)
    elif old_draft and old_draft["status"] == "started":
        raise RuntimeError(f"Incomplete started draft cannot be retried: {draft_key}")
    else:
        draft_record = call_candidate(
            lane=args.lane,
            condition="draft",
            messages=messages_for(
                question=QUESTIONS["H6"],
                core=frozen["core"],
                instructions="",
                sources=sources,
                treatment="control",
            ),
            schema=frozen["schema"],
            manifest=manifest,
        )
        prior[draft_key] = draft_record

    verified_key = f"{PREFIX}:{args.lane}:H6:verified"
    old_verified = prior.get(verified_key)
    if old_verified and old_verified["status"] in terminal_candidate:
        verified_record = old_verified
        print(f"SKIP {verified_key} {old_verified['status']}", flush=True)
    elif old_verified and old_verified["status"] == "started":
        raise RuntimeError(f"Incomplete started revision cannot be retried: {verified_key}")
    elif draft_record.get("status") != "answered":
        verified_record = {
            "cell_key": verified_key,
            "status": "no_draft",
            "kind": "candidate",
            "lane": args.lane,
            "question_id": "H6",
            "condition": "verified",
        }
        append_manifest(manifest, verified_record)
        prior[verified_key] = verified_record
    else:
        draft = (ROOT / draft_record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
        verified_record = call_candidate(
            lane=args.lane,
            condition="verified",
            messages=revision_messages(
                question=QUESTIONS["H6"],
                draft=draft,
                core=frozen["core"],
                audit=frozen["audit"],
                sources=sources,
            ),
            schema=frozen["schema"],
            manifest=manifest,
            draft_sha256=sha256_text(draft),
        )
        prior[verified_key] = verified_record

    judge_key = f"{PREFIX}:{args.lane}:H6:judge"
    old_judge = prior.get(judge_key)
    if old_judge and old_judge["status"] in terminal_judge:
        judge_record = old_judge
        print(f"SKIP {judge_key} {old_judge['status']}", flush=True)
    elif old_judge and old_judge["status"] == "started":
        raise RuntimeError(f"Incomplete started judge cannot be retried: {judge_key}")
    else:
        judge_record = run_judge(
            lane=args.lane,
            frozen=frozen,
            candidates={"draft": draft_record, "verified": verified_record},
            manifest=manifest,
        )
    print(
        f"LANE_COMPLETE lane={args.lane} draft={draft_record['status']} "
        f"verified={verified_record['status']} judge={judge_record['status']}",
        flush=True,
    )


if __name__ == "__main__":
    main()
