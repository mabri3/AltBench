"""Run one provider lane of the frozen single-call hidden work-record smoke test."""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import urllib.request
from pathlib import Path
from typing import Any, Mapping

from altbench.contracts import ModelChoice, RunState, SourceRecord, StageContext
from altbench.judge import CodexJudgeRunner, DIMENSION_WEIGHTS
from altbench.memory import FullContextMemoryStrategy
from altbench.providers import build_model_client
from altbench.stages import PromptStage
from run_playbook_full_v1 import QUESTIONS
from run_playbook_repair_v2 import resolved_judge_prompt


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
ARTIFACT_ROOT = OUT_DIR / "hidden-work-record-v1"
REFERENCE_SNAPSHOT = (
    ROOT / ".altbench" / "runs" / "2bf17697056d40079d1980f6be50c978"
    / "starting-snapshot.json"
)
CORE_PATH = ROOT / "prompts" / "core.md"
JUDGE_PATH = ROOT / "prompts" / "judge.md"
INSTRUCTION_PATH = OUT_DIR / "hidden-work-record-instructions-v1.md"
CONTROL_SCHEMA_PATH = OUT_DIR / "answer-only-schema-v1.json"
HIDDEN_SCHEMA_PATH = OUT_DIR / "hidden-work-record-schema-v1.json"
API_ROOT = "http://127.0.0.1:8765/api"

MODELS = {
    "luna": ModelChoice("chatgpt", "gpt-5.6-luna", "medium"),
    "gemini": ModelChoice("antigravity", "gemini-3.7-flash-medium", "medium"),
    "deepseek": ModelChoice("neuralwatt", "deepseek-ai/DeepSeek-V4-Flash", "default"),
}
ORDER = (
    ("H2", ("control", "hidden")),
    ("H5", ("hidden", "control")),
    ("H6", ("control", "hidden")),
)
EXPECTED_HASHES = {
    "reference_snapshot": "6182ec85e8dd67abe5148068cee9d35224c8ecea947d911949bf8e34997af870",
    "core": "32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e",
    "judge": "fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb",
    "instructions": "4e68dc349f7e8e68d281475cb143161487d7bc4308f6bf3d72b1bb778406206f",
    "control_schema": "cde81d8b50cc1b75d60939851c52be053d28c526d9268874d0876a53a455f8c6",
    "hidden_schema": "909e73ec5d088c4ece34ddf8a878ff21b875d6bd526ec20f13a0c04218d1e4fb",
}
EXPECTED_SOURCE_HASHES = (
    "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
    "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
    "865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e",
    "4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f",
    "074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a",
)
EXPECTED_JUDGE_HASHES = {
    "H2": "8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c",
    "H5": "9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839",
    "H6": "d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb",
}


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


def append_manifest(path: Path, record: Mapping[str, Any]) -> None:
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


def load_and_verify() -> dict[str, Any]:
    paths = {
        "reference_snapshot": REFERENCE_SNAPSHOT,
        "core": CORE_PATH,
        "judge": JUDGE_PATH,
        "instructions": INSTRUCTION_PATH,
        "control_schema": CONTROL_SCHEMA_PATH,
        "hidden_schema": HIDDEN_SCHEMA_PATH,
    }
    actual = {name: sha256_bytes(path.read_bytes()) for name, path in paths.items()}
    if actual != EXPECTED_HASHES:
        raise RuntimeError(f"Frozen input hash mismatch: {actual}")
    snapshot = json.loads(REFERENCE_SNAPSHOT.read_text(encoding="utf-8"))
    source_hashes = tuple(source["sha256"] for source in snapshot["sources"])
    if source_hashes != EXPECTED_SOURCE_HASHES:
        raise RuntimeError(f"Source packet mismatch: {source_hashes}")
    judge = JUDGE_PATH.read_text(encoding="utf-8")
    judge_hashes = {
        question: sha256_text(resolved_judge_prompt(judge, question))
        for question in ("H2", "H5", "H6")
    }
    if judge_hashes != EXPECTED_JUDGE_HASHES:
        raise RuntimeError(f"Resolved judge prompt mismatch: {judge_hashes}")
    return {
        "snapshot": snapshot,
        "core": CORE_PATH.read_text(encoding="utf-8"),
        "judge": judge,
        "instructions": INSTRUCTION_PATH.read_text(encoding="utf-8"),
        "schemas": {
            "control": json.loads(CONTROL_SCHEMA_PATH.read_text(encoding="utf-8")),
            "hidden": json.loads(HIDDEN_SCHEMA_PATH.read_text(encoding="utf-8")),
        },
    }


def verify_live_models() -> None:
    with urllib.request.urlopen(f"{API_ROOT}/bootstrap", timeout=60) as response:
        bootstrap = json.load(response)
    providers = {item["name"]: item for item in bootstrap["providers"]}
    for choice in MODELS.values():
        provider = providers.get(choice.provider)
        if not provider or choice.model not in provider.get("models", []):
            raise RuntimeError(f"Exact model is absent: {choice.provider}/{choice.model}")
        if choice.effort not in provider.get("efforts", []):
            raise RuntimeError(
                f"Exact effort is absent: {choice.provider}/{choice.model}/{choice.effort}"
            )


def source_records(snapshot: Mapping[str, Any]) -> dict[str, SourceRecord]:
    return {
        source["id"]: SourceRecord(**{
            key: source[key]
            for key in (
                "id", "kind", "name", "origin", "final_url", "text", "sha256", "loaded_at"
            )
        })
        for source in snapshot["sources"]
    }


def messages_for(
    *, question: str, core: str, instructions: str, sources: Mapping[str, SourceRecord],
    treatment: str,
) -> list[dict[str, str]]:
    prompt = core if treatment == "control" else f"{core.rstrip()}\n\n---\n\n{instructions}"
    state = RunState(
        run_id=f"direct-{treatment}", arm="raw", question=question,
        sources=dict(sources), history=[{"role": "user", "content": question}],
    )
    memory = FullContextMemoryStrategy().prepare("answer", state)
    context = StageContext(
        name="answer", prompt=prompt, run_state=state, memory=memory,
        search_enabled=False, fetch_selection_enabled=False,
    )
    request = PromptStage("answer", model=None)._request(context)
    if treatment == "hidden":
        request += (
            "\n\nReturn the `worksheet` object first and the user-facing `answer` second. "
            "The user and evaluator will see only `answer`."
        )
    return [
        {"role": "system", "content": prompt},
        {"role": "user", "content": request},
    ]


def parse_candidate(raw: str, treatment: str) -> dict[str, Any]:
    value: Any = None
    errors: list[str] = []
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON: {exc}")
    schema_valid = False
    worksheet: dict[str, Any] | None = None
    answer: str | None = None
    if isinstance(value, dict):
        answer_value = value.get("answer")
        if isinstance(answer_value, str) and answer_value.strip():
            answer = answer_value.strip()
        else:
            errors.append("answer must be a non-empty string")
        expected_keys = {"answer"} if treatment == "control" else {"worksheet", "answer"}
        if set(value) != expected_keys:
            errors.append(f"top-level fields must be {sorted(expected_keys)}")
        if treatment == "hidden":
            candidate = value.get("worksheet")
            if isinstance(candidate, dict):
                worksheet = candidate
                required = {
                    "current_conclusion", "material_issues", "missing_facts_or_authority",
                    "final_answer_requirements", "consistency_check",
                }
                if set(candidate) != required:
                    errors.append(f"worksheet fields must be {sorted(required)}")
                if not isinstance(candidate.get("current_conclusion"), str):
                    errors.append("worksheet.current_conclusion must be a string")
                if not isinstance(candidate.get("consistency_check"), str):
                    errors.append("worksheet.consistency_check must be a string")
                for field in ("missing_facts_or_authority", "final_answer_requirements"):
                    items = candidate.get(field)
                    if not isinstance(items, list) or not all(isinstance(item, str) for item in items):
                        errors.append(f"worksheet.{field} must be an array of strings")
                issues = candidate.get("material_issues")
                if not isinstance(issues, list):
                    errors.append("worksheet.material_issues must be an array")
                else:
                    issue_fields = {
                        "issue", "source_status", "controlling_source", "finding",
                        "must_carry_forward",
                    }
                    for index, issue in enumerate(issues):
                        if not isinstance(issue, dict) or set(issue) != issue_fields:
                            errors.append(f"worksheet.material_issues[{index}] has invalid fields")
                            continue
                        if not all(isinstance(issue.get(key), str) for key in (
                            "issue", "source_status", "controlling_source", "finding"
                        )):
                            errors.append(f"worksheet.material_issues[{index}] has non-string text")
                        if issue.get("source_status") not in {"supported", "missing", "uncertain"}:
                            errors.append(f"worksheet.material_issues[{index}] has invalid source_status")
                        if not isinstance(issue.get("must_carry_forward"), bool):
                            errors.append(
                                f"worksheet.material_issues[{index}].must_carry_forward must be boolean"
                            )
            else:
                errors.append("worksheet must be an object")
        schema_valid = not errors
    # Preserve usable non-empty provider text when strict parsing fails.
    if answer is None and raw.strip():
        answer = raw.strip()
    leak_terms = ("must_carry_forward", "source_status", "hidden analysis", "worksheet")
    return {
        "answer": answer,
        "worksheet": worksheet,
        "schema_valid": schema_valid,
        "parse_errors": errors,
        "work_record_leak": bool(
            treatment == "hidden" and answer
            and any(term in answer.casefold() for term in leak_terms)
        ),
    }


def normalize_profile(value: Any) -> dict[str, Any]:
    if not isinstance(value, Mapping) or not isinstance(value.get("dimensions"), Mapping):
        raise ValueError("judge profile is invalid")
    dimensions: dict[str, dict[str, Any]] = {}
    for name in DIMENSION_WEIGHTS:
        raw = value["dimensions"].get(name)
        if not isinstance(raw, Mapping) or not isinstance(raw.get("score"), (int, float)):
            raise ValueError(f"judge dimension is invalid: {name}")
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


def judge_input(
    *, judge_prompt: str, question: str, provenance: list[dict[str, str]],
    answers: Mapping[str, str], labels: Mapping[str, str],
) -> str:
    source_lines = "\n".join(
        f"- {source['name']}: {source['location']}" for source in provenance
    )
    candidates = "\n\n".join(
        f"{label.replace('_', ' ').title()}:\n{answers[treatment]}"
        for label, treatment in labels.items()
    )
    return "\n\n".join((
        judge_prompt,
        f"Question:\n{question}",
        "Starting or discovered source provenance available to the candidates:\n" + source_lines,
        candidates,
        "Score only the candidate labels supplied above. A missing second candidate means "
        "the peer produced no answer; do not invent or score it.",
    ))


def run_candidate(
    *, lane: str, question_id: str, treatment: str, frozen: Mapping[str, Any],
    sources: Mapping[str, SourceRecord], manifest: Path,
) -> dict[str, Any]:
    cell_key = f"hidden-work-record-v1:{lane}:{question_id}:{treatment}"
    append_manifest(manifest, {
        "cell_key": cell_key, "status": "started", "kind": "candidate",
        "lane": lane, "question_id": question_id, "treatment": treatment,
    })
    artifact_dir = ARTIFACT_ROOT / lane / question_id / treatment
    artifact_dir.mkdir(parents=True, exist_ok=True)
    messages = messages_for(
        question=QUESTIONS[question_id], core=frozen["core"],
        instructions=frozen["instructions"], sources=sources, treatment=treatment,
    )
    schema = frozen["schemas"][treatment]
    (artifact_dir / "messages.json").write_text(
        json.dumps(messages, indent=2) + "\n", encoding="utf-8"
    )
    (artifact_dir / "schema.json").write_text(
        json.dumps(schema, indent=2) + "\n", encoding="utf-8"
    )
    try:
        result = build_model_client(MODELS[lane]).call(messages, schema=schema)
        raw = result.text or ""
        parsed = parse_candidate(raw, treatment)
        (artifact_dir / "raw-output.txt").write_text(raw, encoding="utf-8")
        (artifact_dir / "parsed-output.json").write_text(
            json.dumps(parsed, indent=2) + "\n", encoding="utf-8"
        )
        if parsed["answer"]:
            (artifact_dir / "answer.md").write_text(parsed["answer"], encoding="utf-8")
        if parsed["worksheet"] is not None:
            (artifact_dir / "worksheet.json").write_text(
                json.dumps(parsed["worksheet"], indent=2) + "\n", encoding="utf-8"
            )
        status = "answered" if parsed["answer"] else "no_answer"
        record = {
            "cell_key": cell_key, "status": status, "kind": "candidate",
            "lane": lane, "question_id": question_id, "treatment": treatment,
            "schema_valid": parsed["schema_valid"],
            "parse_errors": parsed["parse_errors"],
            "work_record_leak": parsed["work_record_leak"],
            "raw_sha256": sha256_text(raw),
            "answer_sha256": sha256_text(parsed["answer"]) if parsed["answer"] else None,
            "answer_words": len(parsed["answer"].split()) if parsed["answer"] else 0,
            "metrics": dict(result.metrics),
            "diagnostics": list(result.diagnostics),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            "cell_key": cell_key, "status": "provider_error", "kind": "candidate",
            "lane": lane, "question_id": question_id, "treatment": treatment,
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    append_manifest(manifest, record)
    print("CANDIDATE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_judge(
    *, lane: str, question_id: str, frozen: Mapping[str, Any],
    candidate_records: Mapping[str, Mapping[str, Any]], manifest: Path,
) -> dict[str, Any]:
    cell_key = f"hidden-work-record-v1:{lane}:{question_id}:judge"
    answers: dict[str, str] = {}
    for treatment, record in candidate_records.items():
        if record.get("status") == "answered":
            answer_path = ROOT / record["artifact_dir"] / "answer.md"
            answers[treatment] = answer_path.read_text(encoding="utf-8")
    if not answers:
        record = {
            "cell_key": cell_key, "status": "no_candidates", "kind": "judge",
            "lane": lane, "question_id": question_id,
        }
        append_manifest(manifest, record)
        return record
    treatments = list(answers)
    random.SystemRandom().shuffle(treatments)
    labels = {f"candidate_{chr(97 + index)}": value for index, value in enumerate(treatments)}
    append_manifest(manifest, {
        "cell_key": cell_key, "status": "started", "kind": "judge",
        "lane": lane, "question_id": question_id, "mapping": labels,
    })
    provenance = [
        {"name": source["name"], "location": source.get("final_url") or source["origin"]}
        for source in frozen["snapshot"]["sources"]
    ]
    prompt = judge_input(
        judge_prompt=resolved_judge_prompt(frozen["judge"], question_id),
        question=QUESTIONS[question_id], provenance=provenance,
        answers=answers, labels=labels,
    )
    artifact_dir = ARTIFACT_ROOT / lane / question_id / "judge"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        runner = CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = runner(prompt, artifact_dir)
        raw_candidates = raw.get("candidates")
        if not isinstance(raw_candidates, Mapping):
            raise ValueError("judge returned no candidates object")
        profiles = {
            treatment: normalize_profile(raw_candidates.get(label))
            for label, treatment in labels.items()
        }
        record = {
            "cell_key": cell_key, "status": "complete", "kind": "judge",
            "lane": lane, "question_id": question_id, "mapping": labels,
            "profiles": profiles, "comparison": str(raw.get("comparison", "")),
            "judge_latency_ms": diagnostics.get("latency_ms"),
            "judge_usage": diagnostics.get("usage", {}),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            "cell_key": cell_key, "status": "judge_error", "kind": "judge",
            "lane": lane, "question_id": question_id, "mapping": labels,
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
        print(f"PASS: six candidate cells and three paired judges for {args.lane}")
        return
    manifest = OUT_DIR / f"hidden-work-record-manifest-{args.lane}-v1.jsonl"
    prior = manifest_state(manifest)
    sources = source_records(frozen["snapshot"])
    terminal_candidate = {"answered", "no_answer", "provider_error"}
    terminal_judge = {"complete", "judge_error", "no_candidates"}
    for question_id, treatments in ORDER:
        candidates: dict[str, dict[str, Any]] = {}
        for treatment in treatments:
            key = f"hidden-work-record-v1:{args.lane}:{question_id}:{treatment}"
            old = prior.get(key)
            if old and old["status"] in terminal_candidate:
                record = old
                print(f"SKIP {key} {old['status']}", flush=True)
            elif old and old["status"] == "started":
                raise RuntimeError(f"Incomplete started candidate cannot be retried: {key}")
            else:
                record = run_candidate(
                    lane=args.lane, question_id=question_id, treatment=treatment,
                    frozen=frozen, sources=sources, manifest=manifest,
                )
                prior[key] = record
            candidates[treatment] = record
        judge_key = f"hidden-work-record-v1:{args.lane}:{question_id}:judge"
        old_judge = prior.get(judge_key)
        if old_judge and old_judge["status"] in terminal_judge:
            print(f"SKIP {judge_key} {old_judge['status']}", flush=True)
        elif old_judge and old_judge["status"] == "started":
            raise RuntimeError(f"Incomplete started judge cannot be retried: {judge_key}")
        else:
            prior[judge_key] = run_judge(
                lane=args.lane, question_id=question_id, frozen=frozen,
                candidate_records=candidates, manifest=manifest,
            )
    final = manifest_state(manifest)
    answered = sum(
        record.get("kind") == "candidate" and record.get("status") == "answered"
        for record in final.values()
    )
    judged = sum(
        record.get("kind") == "judge" and record.get("status") == "complete"
        for record in final.values()
    )
    print(f"LANE_COMPLETE lane={args.lane} answered={answered}/6 judged={judged}/3", flush=True)


if __name__ == "__main__":
    main()
