"""Run the frozen DeepSeek H6 factored-verification test."""

from __future__ import annotations

import argparse
import json
import random
import urllib.request
from pathlib import Path
from typing import Any, Mapping

from altbench.contracts import ModelChoice, RunState, SourceRecord, StageContext
from altbench.judge import CodexJudgeRunner
from altbench.memory import FullContextMemoryStrategy
from altbench.providers import build_model_client
from altbench.stages import PromptStage
from run_hidden_work_record_v1 import (
    EXPECTED_SOURCE_HASHES,
    ROOT,
    append_manifest,
    judge_input,
    manifest_state,
    normalize_profile,
    parse_candidate,
    sha256_bytes,
    sha256_text,
    source_records,
)
from run_playbook_full_v1 import QUESTIONS
from run_playbook_repair_v2 import resolved_judge_prompt


OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
ARTIFACT_ROOT = OUT_DIR / "source-grounded-factored-h6-v1"
MANIFEST = OUT_DIR / "source-grounded-factored-h6-manifest-deepseek-v1.jsonl"
REFERENCE_SNAPSHOT = (
    ROOT / ".altbench" / "runs" / "2bf17697056d40079d1980f6be50c978"
    / "starting-snapshot.json"
)
CORE_PATH = ROOT / "prompts" / "core.md"
JUDGE_PATH = ROOT / "prompts" / "judge.md"
ANSWER_SCHEMA_PATH = OUT_DIR / "answer-only-schema-v1.json"
LEDGER_PROMPT_PATH = OUT_DIR / "source-grounded-claim-ledger-h6-v1.md"
LEDGER_SCHEMA_PATH = OUT_DIR / "source-grounded-claim-ledger-schema-h6-v1.json"
REVISION_PROMPT_PATH = OUT_DIR / "source-grounded-factored-revision-h6-v1.md"
PRIOR_DRAFT_PATH = (
    OUT_DIR / "source-grounded-audit-h6-v1" / "deepseek" / "H6" / "draft"
    / "answer.md"
)
PRIOR_CONTROL_PATH = (
    OUT_DIR / "source-grounded-audit-h6-v1" / "deepseek" / "H6" / "verified"
    / "answer.md"
)
MODEL = ModelChoice("neuralwatt", "deepseek-ai/DeepSeek-V4-Flash", "default")
PREFIX = "source-grounded-factored-h6-v1"
API_ROOT = "http://127.0.0.1:8765/api"
EXPECTED_HASHES = {
    "reference_snapshot": "6182ec85e8dd67abe5148068cee9d35224c8ecea947d911949bf8e34997af870",
    "core": "32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e",
    "judge": "fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb",
    "answer_schema": "cde81d8b50cc1b75d60939851c52be053d28c526d9268874d0876a53a455f8c6",
    "ledger_prompt": "29beb16d42c3ac54c5d1271da787ff2271ba989fe8d7a2e75d1b1dbeea8ef620",
    "ledger_schema": "3a698e87bd4cf7d0b7d096ad350e069169c0f2314a104446bfa010a574c6bed5",
    "revision_prompt": "774a93457677550c5cb88906f2e2bb0b62a3ba28e75c70a7281559722214e865",
    "prior_draft": "6c7ee1e16679f84594134178750e839dafd0132b9dc7e0ea967e2976698dc8e3",
    "prior_control": "456553067df7f6f3326b849352a6e0213bf741ea154fedcc7a8cc333fb28a7f7",
}
EXPECTED_JUDGE_HASH = "d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb"


def load_and_verify() -> dict[str, Any]:
    paths = {
        "reference_snapshot": REFERENCE_SNAPSHOT,
        "core": CORE_PATH,
        "judge": JUDGE_PATH,
        "answer_schema": ANSWER_SCHEMA_PATH,
        "ledger_prompt": LEDGER_PROMPT_PATH,
        "ledger_schema": LEDGER_SCHEMA_PATH,
        "revision_prompt": REVISION_PROMPT_PATH,
        "prior_draft": PRIOR_DRAFT_PATH,
        "prior_control": PRIOR_CONTROL_PATH,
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
        "answer_schema": json.loads(ANSWER_SCHEMA_PATH.read_text(encoding="utf-8")),
        "ledger_prompt": LEDGER_PROMPT_PATH.read_text(encoding="utf-8"),
        "ledger_schema": json.loads(LEDGER_SCHEMA_PATH.read_text(encoding="utf-8")),
        "revision_prompt": REVISION_PROMPT_PATH.read_text(encoding="utf-8"),
        "draft": PRIOR_DRAFT_PATH.read_text(encoding="utf-8"),
        "control": PRIOR_CONTROL_PATH.read_text(encoding="utf-8"),
    }


def verify_live_model() -> None:
    with urllib.request.urlopen(f"{API_ROOT}/bootstrap", timeout=60) as response:
        bootstrap = json.load(response)
    providers = {item["name"]: item for item in bootstrap["providers"]}
    provider = providers.get(MODEL.provider)
    if not provider or MODEL.model not in provider.get("models", []):
        raise RuntimeError(f"Exact model is absent: {MODEL.provider}/{MODEL.model}")
    if MODEL.effort not in provider.get("efforts", []):
        raise RuntimeError(
            f"Exact effort is absent: {MODEL.provider}/{MODEL.model}/{MODEL.effort}"
        )


def active_context(
    *, question: str, draft: str, final_user_turn: str,
    sources: Mapping[str, SourceRecord],
) -> str:
    state = RunState(
        run_id="direct-factored-ledger",
        arm="staged",
        question=question,
        sources=dict(sources),
        history=[
            {"role": "user", "content": question},
            {"role": "assistant", "content": draft},
            {"role": "user", "content": final_user_turn},
        ],
    )
    return FullContextMemoryStrategy().prepare("analyze", state).content


def ledger_messages(
    *, frozen: Mapping[str, Any], sources: Mapping[str, SourceRecord],
) -> list[dict[str, str]]:
    task = (
        "Create the claim-support ledger for the exact draft. Return only the "
        "ledger object required by the schema. Do not draft the legal answer."
    )
    context = active_context(
        question=QUESTIONS["H6"], draft=frozen["draft"],
        final_user_turn=task, sources=sources,
    )
    request = "\n\n".join((
        f"Starting question:\n{QUESTIONS['H6']}",
        f"Active context:\n{context}",
        task,
    ))
    return [
        {"role": "system", "content": frozen["ledger_prompt"]},
        {"role": "user", "content": request},
    ]


def revision_messages(
    *, frozen: Mapping[str, Any], ledger: Mapping[str, Any],
    sources: Mapping[str, SourceRecord],
) -> list[dict[str, str]]:
    prompt = f"{frozen['core'].rstrip()}\n\n---\n\n{frozen['revision_prompt']}"
    ledger_text = json.dumps(ledger, indent=2, sort_keys=True)
    revision_request = (
        "Revise the exact preceding draft by using this frozen claim-support "
        "ledger. The ledger is an audit aid, not authority. Return the complete "
        "revised answer.\n\nClaim-support ledger:\n" + ledger_text
    )
    state = RunState(
        run_id="direct-factored-revision",
        arm="staged",
        question=QUESTIONS["H6"],
        sources=dict(sources),
        history=[
            {"role": "user", "content": QUESTIONS["H6"]},
            {"role": "assistant", "content": frozen["draft"]},
            {"role": "user", "content": revision_request},
        ],
    )
    memory = FullContextMemoryStrategy().prepare("answer", state)
    context = StageContext(
        name="answer", prompt=prompt, run_state=state, memory=memory,
        search_enabled=False, fetch_selection_enabled=False,
    )
    request = PromptStage("answer", model=None)._request(context)
    return [
        {"role": "system", "content": prompt},
        {"role": "user", "content": request},
    ]


def parse_ledger(raw: str) -> dict[str, Any]:
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError("ledger must be an object")
    required = {"claims", "coverage_gaps", "revision_requirements", "source_boundary_check"}
    if set(value) != required:
        raise ValueError(f"ledger fields must be {sorted(required)}")
    if not isinstance(value["source_boundary_check"], str):
        raise ValueError("source_boundary_check must be a string")
    for field in ("coverage_gaps", "revision_requirements"):
        if not isinstance(value[field], list) or not all(
            isinstance(item, str) for item in value[field]
        ):
            raise ValueError(f"{field} must be an array of strings")
    if not isinstance(value["claims"], list):
        raise ValueError("claims must be an array")
    claim_fields = {
        "claim_text", "source_status", "source_or_gap", "required_action", "reason"
    }
    for index, claim in enumerate(value["claims"]):
        if not isinstance(claim, dict) or set(claim) != claim_fields:
            raise ValueError(f"claims[{index}] has invalid fields")
        if not all(isinstance(claim[field], str) for field in claim_fields):
            raise ValueError(f"claims[{index}] fields must be strings")
        if claim["source_status"] not in {
            "supported", "unsupported", "missing_authority", "uncertain"
        }:
            raise ValueError(f"claims[{index}] has invalid source_status")
        if claim["required_action"] not in {"keep", "revise", "remove"}:
            raise ValueError(f"claims[{index}] has invalid required_action")
    return value


def call_ledger(
    *, frozen: Mapping[str, Any], sources: Mapping[str, SourceRecord],
) -> dict[str, Any]:
    cell_key = f"{PREFIX}:deepseek:H6:ledger"
    append_manifest(MANIFEST, {
        "cell_key": cell_key, "status": "started", "kind": "candidate",
        "condition": "ledger", "draft_sha256": EXPECTED_HASHES["prior_draft"],
    })
    artifact_dir = ARTIFACT_ROOT / "deepseek" / "H6" / "ledger"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    messages = ledger_messages(frozen=frozen, sources=sources)
    (artifact_dir / "messages.json").write_text(
        json.dumps(messages, indent=2) + "\n", encoding="utf-8"
    )
    (artifact_dir / "schema.json").write_text(
        json.dumps(frozen["ledger_schema"], indent=2) + "\n", encoding="utf-8"
    )
    try:
        result = build_model_client(MODEL).call(messages, schema=frozen["ledger_schema"])
        raw = result.text or ""
        (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
        ledger = parse_ledger(raw)
        (artifact_dir / "ledger.json").write_text(
            json.dumps(ledger, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        record = {
            "cell_key": cell_key, "status": "complete", "kind": "candidate",
            "condition": "ledger", "schema_valid": True,
            "draft_sha256": EXPECTED_HASHES["prior_draft"],
            "raw_sha256": sha256_text(raw), "ledger_sha256": sha256_text(
                json.dumps(ledger, indent=2, sort_keys=True) + "\n"
            ),
            "claim_count": len(ledger["claims"]),
            "coverage_gap_count": len(ledger["coverage_gaps"]),
            "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            "cell_key": cell_key, "status": "ledger_error", "kind": "candidate",
            "condition": "ledger", "schema_valid": False,
            "draft_sha256": EXPECTED_HASHES["prior_draft"],
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    append_manifest(MANIFEST, record)
    print("LEDGER_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def call_revision(
    *, frozen: Mapping[str, Any], ledger_record: Mapping[str, Any],
    sources: Mapping[str, SourceRecord],
) -> dict[str, Any]:
    cell_key = f"{PREFIX}:deepseek:H6:factored"
    ledger_path = ROOT / ledger_record["artifact_dir"] / "ledger.json"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    ledger_sha256 = sha256_bytes(ledger_path.read_bytes())
    append_manifest(MANIFEST, {
        "cell_key": cell_key, "status": "started", "kind": "candidate",
        "condition": "factored", "draft_sha256": EXPECTED_HASHES["prior_draft"],
        "ledger_sha256": ledger_sha256,
    })
    artifact_dir = ARTIFACT_ROOT / "deepseek" / "H6" / "factored"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    messages = revision_messages(frozen=frozen, ledger=ledger, sources=sources)
    (artifact_dir / "messages.json").write_text(
        json.dumps(messages, indent=2) + "\n", encoding="utf-8"
    )
    (artifact_dir / "schema.json").write_text(
        json.dumps(frozen["answer_schema"], indent=2) + "\n", encoding="utf-8"
    )
    try:
        result = build_model_client(MODEL).call(messages, schema=frozen["answer_schema"])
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
            "kind": "candidate", "condition": "factored",
            "schema_valid": parsed["schema_valid"],
            "parse_errors": parsed["parse_errors"],
            "draft_sha256": EXPECTED_HASHES["prior_draft"],
            "ledger_sha256": ledger_sha256,
            "raw_sha256": sha256_text(raw),
            "answer_sha256": sha256_text(parsed["answer"]) if parsed["answer"] else None,
            "answer_words": len(parsed["answer"].split()) if parsed["answer"] else 0,
            "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            "cell_key": cell_key, "status": "provider_error", "kind": "candidate",
            "condition": "factored", "schema_valid": False,
            "draft_sha256": EXPECTED_HASHES["prior_draft"],
            "ledger_sha256": ledger_sha256,
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    append_manifest(MANIFEST, record)
    print("REVISION_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_judge(*, frozen: Mapping[str, Any], factored: Mapping[str, Any]) -> dict[str, Any]:
    cell_key = f"{PREFIX}:deepseek:H6:judge"
    answers = {
        "audited_control": frozen["control"],
        "factored": (ROOT / factored["artifact_dir"] / "answer.md").read_text(
            encoding="utf-8"
        ),
    }
    conditions = list(answers)
    random.SystemRandom().shuffle(conditions)
    labels = {
        f"candidate_{chr(97 + index)}": condition
        for index, condition in enumerate(conditions)
    }
    append_manifest(MANIFEST, {
        "cell_key": cell_key, "status": "started", "kind": "judge",
        "mapping": labels, "control_sha256": EXPECTED_HASHES["prior_control"],
        "factored_sha256": factored.get("answer_sha256"),
    })
    provenance = [
        {"name": source["name"], "location": source.get("final_url") or source["origin"]}
        for source in frozen["snapshot"]["sources"]
    ]
    prompt = judge_input(
        judge_prompt=resolved_judge_prompt(frozen["judge"], "H6"),
        question=QUESTIONS["H6"], provenance=provenance,
        answers=answers, labels=labels,
    )
    artifact_dir = ARTIFACT_ROOT / "deepseek" / "H6" / "judge"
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
            "cell_key": cell_key, "status": "complete", "kind": "judge",
            "mapping": labels, "profiles": profiles,
            "comparison": str(raw.get("comparison", "")),
            "judge_latency_ms": diagnostics.get("latency_ms"),
            "judge_usage": diagnostics.get("usage", {}),
            "control_sha256": EXPECTED_HASHES["prior_control"],
            "factored_sha256": factored.get("answer_sha256"),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            "cell_key": cell_key, "status": "judge_error", "kind": "judge",
            "mapping": labels, "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    append_manifest(MANIFEST, record)
    print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = load_and_verify()
    verify_live_model()
    sources = source_records(frozen["snapshot"])
    ledger_preview = ledger_messages(frozen=frozen, sources=sources)
    if frozen["draft"] not in ledger_preview[1]["content"]:
        raise RuntimeError("ledger message does not contain the exact frozen draft")
    if args.check_only:
        print("PASS: exact draft -> ledger -> factored revision -> stored-control judge")
        return

    prior = manifest_state(MANIFEST)
    ledger_key = f"{PREFIX}:deepseek:H6:ledger"
    ledger_record = prior.get(ledger_key)
    if ledger_record:
        if ledger_record["status"] not in {"complete", "ledger_error"}:
            raise RuntimeError(f"Incomplete ledger cannot be retried: {ledger_key}")
        print(f"SKIP {ledger_key} {ledger_record['status']}", flush=True)
    else:
        ledger_record = call_ledger(frozen=frozen, sources=sources)
    if ledger_record["status"] != "complete":
        print("STOP: ledger did not complete; no retry or revision", flush=True)
        return

    factored_key = f"{PREFIX}:deepseek:H6:factored"
    factored_record = prior.get(factored_key)
    if factored_record:
        if factored_record["status"] not in {"answered", "no_answer", "provider_error"}:
            raise RuntimeError(f"Incomplete revision cannot be retried: {factored_key}")
        print(f"SKIP {factored_key} {factored_record['status']}", flush=True)
    else:
        factored_record = call_revision(
            frozen=frozen, ledger_record=ledger_record, sources=sources,
        )
    if factored_record["status"] != "answered":
        print("STOP: factored revision did not answer; no retry or judge", flush=True)
        return


    judge_key = f"{PREFIX}:deepseek:H6:judge"
    judge_record = prior.get(judge_key)
    if judge_record:
        if judge_record["status"] not in {"complete", "judge_error"}:
            raise RuntimeError(f"Incomplete judge cannot be retried: {judge_key}")
        print(f"SKIP {judge_key} {judge_record['status']}", flush=True)
    else:
        judge_record = run_judge(frozen=frozen, factored=factored_record)
    print(
        f"TEST_COMPLETE ledger={ledger_record['status']} "
        f"factored={factored_record['status']} judge={judge_record['status']}",
        flush=True,
    )


if __name__ == "__main__":
    main()
