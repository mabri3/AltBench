"""Run the corrected matched-budget pass-count probe."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1_PATH = ROOT / "experiments" / "matched-pass-v1" / "run_matched_pass_v1.py"

spec = importlib.util.spec_from_file_location("matched_pass_v1_runner", V1_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load matched-pass v1 runner")
RUNNER = importlib.util.module_from_spec(spec)
spec.loader.exec_module(RUNNER)

RUNNER.HERE = HERE
RUNNER.FREEZE = HERE / "freeze-manifest-v2.json"
RUNNER.ARTIFACT_ROOT = HERE / "run-v2"
RUNNER.PREFIX = "matched-pass-v2"
RUNNER.candidate_manifest = lambda lane: HERE / f"candidate-manifest-{lane}-v1.jsonl"
RUNNER.judge_manifest = lambda lane: HERE / f"judge-manifest-{lane}-v1.jsonl"


def shared_prompt() -> str:
    core = (ROOT / "prompts" / "core.md").read_text(encoding="utf-8")
    shared = (HERE / "shared-answer-instructions-v2.md").read_text(encoding="utf-8")
    return f"{core.rstrip()}\n\n---\n\n{shared.rstrip()}"


def revision_messages(question: str, draft: str, frozen: Mapping[str, Any]) -> list[dict[str, str]]:
    revision = (HERE / "neutral-revision-instructions-v2.md").read_text(encoding="utf-8")
    prompt = f"{shared_prompt().rstrip()}\n\n---\n\n{revision.rstrip()}"
    state = RUNNER.BASE.RunState(
        run_id="matched-pass-v2-R", arm="staged", question=question,
        sources=RUNNER.ACTIVE.rules_packet(frozen),
        history=[
            {"role": "user", "content": question},
            {"role": "assistant", "content": draft},
            {"role": "user", "content": "Revise the exact preceding draft. Return the complete revised answer."},
        ],
    )
    memory = RUNNER.BASE.FullContextMemoryStrategy().prepare("answer", state)
    context = RUNNER.BASE.StageContext(name="answer", prompt=prompt, run_state=state, memory=memory, search_enabled=False, fetch_selection_enabled=False)
    request = RUNNER.BASE.PromptStage("answer", model=None)._request(context)
    return [{"role": "system", "content": prompt}, {"role": "user", "content": request}]


def run_answer(lane: str, matter: str, condition: str, frozen: Mapping[str, Any], manifest: Path, draft_record: Mapping[str, Any] | None = None) -> dict[str, Any]:
    key = RUNNER.final_key(lane, matter, condition)
    question = frozen["matters"][matter]["question"]
    draft = None
    if condition == "R":
        if not draft_record or draft_record.get("status") != "answered":
            raise RuntimeError(f"A draft unavailable: {lane}:{matter}")
        draft = (ROOT / draft_record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
        if RUNNER.BASE.sha256_text(draft) != draft_record["answer_sha256"]:
            raise RuntimeError("A draft changed before revision")
    attempt = 1
    while True:
        started = {"cell_key": key, "status": "started", "kind": "final", "lane": lane, "matter_id": matter, "repetition": 1, "condition": condition, "attempt": attempt, "draft_sha256": RUNNER.BASE.sha256_text(draft) if draft else None}
        RUNNER.BASE.append_manifest(manifest, started)
        artifact_dir = RUNNER.ARTIFACT_ROOT / lane / matter / "r1" / condition / f"attempt-{attempt}"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        messages = revision_messages(question, draft, frozen) if condition == "R" else RUNNER.ACTIVE.stage_messages(question=question, prompt=shared_prompt(), sources=RUNNER.ACTIVE.rules_packet(frozen), name=f"{condition}_answer")
        schema = json.loads((ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json").read_text(encoding="utf-8"))
        (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n", encoding="utf-8")
        (artifact_dir / "schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        try:
            result = RUNNER.BASE.build_model_client(RUNNER.BASE.model_choice(frozen, lane)).call(messages, schema=schema)
            raw = result.text or ""
            parsed = RUNNER.BASE.parse_answer(raw)
            answer = parsed["answer"]
            (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
            (artifact_dir / "parsed-output.json").write_text(json.dumps(parsed, indent=2) + "\n", encoding="utf-8")
            if answer:
                (artifact_dir / "answer.md").write_text(answer, encoding="utf-8")
            record = {**started, "status": "answered" if answer else "no_answer", "schema_valid": parsed["schema_valid"], "parse_errors": parsed["parse_errors"], "answer_sha256": RUNNER.BASE.sha256_text(answer) if answer else None, "answer_words": len(answer.split()) if answer else 0, "word_limit": frozen["final_word_limit"], "word_limit_compliant": bool(answer) and len(answer.split()) <= frozen["final_word_limit"], **(RUNNER.ACTIVE.degeneration(answer, frozen) if answer else {"normalized_tokens": 0, "degenerate_output": False, "degeneration_flags": []}), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "artifact_dir": str(artifact_dir.relative_to(ROOT))}
        RUNNER.BASE.append_manifest(manifest, record)
        print("FINAL_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "provider_error" and attempt <= int(frozen["connection_retry_limit"]):
            attempt += 1
            continue
        return record


RUNNER.revision_messages = revision_messages
RUNNER.run_answer = run_answer


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    from collections import Counter

    RUNNER.BASE.verify_live_models(frozen)
    matter = frozen["schedule"]["blocks"][0]["matter_id"]
    question = frozen["matters"][matter]["question"]
    initial = RUNNER.ACTIVE.stage_messages(
        question=question, prompt=shared_prompt(),
        sources=RUNNER.ACTIVE.rules_packet(frozen), name="I_answer",
    )
    revised = revision_messages(question, "A_DRAFT_SENTINEL", frozen)
    initial_blob = "\n".join(item["content"] for item in initial)
    revised_blob = "\n".join(item["content"] for item in revised)
    shared = (HERE / "shared-answer-instructions-v2.md").read_text(encoding="utf-8").strip()
    if shared not in initial_blob or shared not in revised_blob:
        raise RuntimeError("Shared 500-word instruction is missing")
    if "A_DRAFT_SENTINEL" in initial_blob or "A_DRAFT_SENTINEL" not in revised_blob:
        raise RuntimeError("Draft isolation failed")
    for forbidden in ("casebook", "playbook"):
        if forbidden in initial_blob.lower() or forbidden in revised_blob.lower():
            raise RuntimeError(f"Forbidden packet leaked: {forbidden}")
    for contrast in frozen["contrasts"]:
        labels = [
            frozen["schedule"]["judge_pairs"][f"{lane}:{b['matter_id']}:r1:{contrast['id']}"]["candidate_a"]
            for b in frozen["schedule"]["blocks"]
        ]
        if Counter(labels) != Counter({contrast["numerator"]: 2, contrast["denominator"]: 2}):
            raise RuntimeError("Judge labels are not balanced")
    print(json.dumps({"status": "PASS", "lane": lane, "candidates": 12, "judges": 12, "shared_limit_verified": True}, indent=2))


RUNNER.check_only = check_only


if __name__ == "__main__":
    RUNNER.main()
