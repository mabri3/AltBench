"""Run candidates and blinded reviews for Context Dose Experiment v1."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import time
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from altbench.contracts import ModelChoice
from altbench.judge import DIMENSION_WEIGHTS
from altbench.providers import build_model_client, load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RUN_ROOT = HERE / "run-v1"
PRIOR = ROOT / "experiments/reg-b-casebook"
RUNS = ROOT / ".altbench/runs"
PREFIX = "context-precision-v1"
LANES = ("luna", "gemini", "deepseek")
NEW_DOSES = ("oracle", "inflated")
ALL_DOSES = ("oracle", "original", "inflated")
ARMS = ("A_rules", "B_rules_playbook")
ANSWER_SCHEMA = ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json"


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def append(path: Path, record: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True) + "\n")


def state(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                result[item["cell_key"]] = item
    return result


def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen.get("version") != PREFIX:
        raise RuntimeError("Wrong experiment version")
    for relative, expected in frozen["artifacts"].items():
        path = ROOT / relative
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"Frozen artifact changed: {relative}")
    for dose in NEW_DOSES:
        for item in frozen["doses"][dose]:
            if hashlib.sha256((ROOT / item["path"]).read_bytes()).hexdigest() != item["sha256"]:
                raise RuntimeError(f"Frozen source changed: {item['path']}")
    return frozen


def old_request(question: str, sources: Sequence[tuple[str, str]]) -> str:
    active = "\n\n".join(f"Source: {name}\n{text}" for name, text in sources).rstrip("\n")
    return (
        f"Starting question:\n{question}\n\nCurrent user turn:\n{question}\n\n"
        f"Active context:\n{active}\n\n\nStored conversation:\n[user]\n{question}\n\n"
        "For a final answer, put the response in `answer`."
    )


def control_answer(frozen: Mapping[str, Any], lane: str, question: str, arm: str) -> str:
    control = frozen["controls"][f"{lane}:{question}:{arm}"]
    path = RUNS / control["run_id"] / "answer-raw-turn-0.md"
    value = path.read_text(encoding="utf-8")
    if sha256_text(value) != control["answer_sha256"]:
        raise RuntimeError(f"Control answer changed: {lane}:{question}:{arm}")
    return value


def prior_messages(frozen: Mapping[str, Any], lane: str, question: str, arm: str) -> list[dict[str, str]]:
    control = frozen["controls"][f"{lane}:{question}:{arm}"]
    events = [json.loads(line) for line in (RUNS / control["run_id"] / "events.jsonl").read_text().splitlines()]
    return next(event["messages"] for event in events if event.get("type") == "model_call" and event.get("arm") == "raw")


def sources_for(frozen: Mapping[str, Any], dose: str, arm: str) -> list[tuple[str, str]]:
    sources = [
        (item["name"], (ROOT / item["path"]).read_text(encoding="utf-8").rstrip("\n"))
        for item in frozen["doses"][dose]
    ]
    rules = (PRIOR / "matched-rule-summary-v2.md").read_text(encoding="utf-8")
    sources.append(("matched-rule-summary-v2.md", rules))
    if arm == "B_rules_playbook":
        playbook = (PRIOR / "adverse-action-playbook-v1.md").read_text(encoding="utf-8")
        sources.append(("adverse-action-playbook-v1.md", playbook))
    return sources


def messages_for(frozen: Mapping[str, Any], dose: str, question: str, arm: str) -> list[dict[str, str]]:
    prompt = (ROOT / "prompts/core.md").read_text(encoding="utf-8")
    q = frozen["questions"][question]
    return [{"role": "system", "content": prompt}, {"role": "user", "content": old_request(q, sources_for(frozen, dose, arm))}]


def parse_answer(raw: str) -> tuple[str | None, bool, list[str]]:
    errors: list[str] = []
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        value = None
        errors.append(f"invalid JSON: {exc}")
    answer = value.get("answer") if isinstance(value, Mapping) else None
    if not isinstance(answer, str) or not answer.strip():
        answer = raw.strip() or None
        errors.append("missing non-empty answer")
    return answer.strip() if answer else None, not errors, errors


def retryable(exc: Exception) -> bool:
    value = f"{type(exc).__name__}: {exc}".casefold()
    return any(token in value for token in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit"))


def candidate_manifest(lane: str) -> Path:
    return HERE / f"candidate-manifest-{lane}-v1.jsonl"


def judge_manifest(lane: str) -> Path:
    return HERE / f"judge-manifest-{lane}-v1.jsonl"


def independent_manifest(lane: str) -> Path:
    return HERE / f"independent-manifest-{lane}-v1.jsonl"


def candidate_output(record: Mapping[str, Any]) -> str:
    if record.get("status") != "answered":
        raise RuntimeError(f"Candidate unavailable: {record.get('cell_key')}")
    path = ROOT / record["artifact_dir"] / "answer.md"
    value = path.read_text(encoding="utf-8")
    if sha256_text(value) != record["answer_sha256"]:
        raise RuntimeError(f"Candidate answer changed: {record.get('cell_key')}")
    return value


def run_candidates(lane: str, frozen: Mapping[str, Any]) -> None:
    manifest = candidate_manifest(lane)
    prior = state(manifest)
    schema = json.loads(ANSWER_SCHEMA.read_text(encoding="utf-8"))
    choice = ModelChoice(**frozen["models"][lane])
    model = build_model_client(choice)
    for dose in NEW_DOSES:
        for question in frozen["questions"]:
            order = frozen["schedule"][f"{dose}:{lane}:{question}"]["candidate_order"]
            for arm in order:
                key = f"{PREFIX}:{lane}:{dose}:{question}:{arm}"
                old = prior.get(key)
                if old and old.get("status") in {"answered", "no_answer"}:
                    print(f"SKIP {key}", flush=True)
                    continue
                attempt = int(old.get("attempt", 0) + 1) if old else 1
                while True:
                    artifact_dir = RUN_ROOT / lane / dose / question / arm / f"attempt-{attempt}"
                    artifact_dir.mkdir(parents=True, exist_ok=True)
                    messages = messages_for(frozen, dose, question, arm)
                    started = {"cell_key": key, "status": "started", "lane": lane, "dose": dose, "question": question, "arm": arm, "attempt": attempt, "message_sha256": sha256_text(json.dumps(messages, sort_keys=True)), "source_sha256": [sha256_text(text) for _, text in sources_for(frozen, dose, arm)]}
                    append(manifest, started)
                    (artifact_dir / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n")
                    began = time.monotonic()
                    try:
                        result = model.call(messages, schema=schema)
                        raw = result.text or ""
                        answer, valid, errors = parse_answer(raw)
                        (artifact_dir / "raw-output.txt").write_text(raw)
                        if answer:
                            (artifact_dir / "answer.md").write_text(answer)
                        record = {**started, "status": "answered" if answer else "no_answer", "answer_sha256": sha256_text(answer) if answer else None, "answer_words": len(answer.split()) if answer else 0, "schema_valid": valid, "parse_errors": errors, "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
                    except Exception as exc:
                        can_retry = retryable(exc)
                        record = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable_connection_failure": can_retry, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
                    append(manifest, record)
                    prior[key] = record
                    print("CANDIDATE_DONE " + json.dumps(record, sort_keys=True), flush=True)
                    if record["status"] == "provider_error" and record["retryable_connection_failure"] and attempt <= frozen["connection_retry_limit"]:
                        attempt += 1
                        continue
                    break


def profile_schema(labels: tuple[str, str], check_count: int) -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    profile = {"type": "object", "properties": {
        "dimensions": {"type": "object", "properties": {name: score for name in DIMENSION_WEIGHTS}, "required": list(DIMENSION_WEIGHTS), "additionalProperties": False},
        "required_issues": {"type": "array", "items": {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "incorrect", "missing", "not_applicable"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}, "minItems": check_count, "maxItems": check_count},
        "material_findings": {"type": "array", "items": {"type": "string"}},
    }, "required": ["dimensions", "required_issues", "material_findings"], "additionalProperties": False}
    return {"type": "object", "properties": {"candidates": {"type": "object", "properties": {label: profile for label in labels}, "required": list(labels), "additionalProperties": False}, "preference": {"type": "string", "enum": [labels[0], labels[1], "tie"]}, "comparison": {"type": "string"}}, "required": ["candidates", "preference", "comparison"], "additionalProperties": False}


def authority_text(frozen: Mapping[str, Any], dose: str) -> str:
    if dose == "original":
        control = frozen["controls"]["luna:H1:A_rules"]
        run_dir = RUNS / control["run_id"]
        return "\n\n".join((run_dir / f"starting-source-{index}.txt").read_text() for index in (0, 1))
    return "\n\n".join((ROOT / item["path"]).read_text() for item in frozen["doses"][dose])


def answers_for(frozen: Mapping[str, Any], lane: str, dose: str, question: str) -> dict[str, str]:
    if dose == "original":
        return {arm: control_answer(frozen, lane, question, arm) for arm in ARMS}
    candidates = state(candidate_manifest(lane))
    result = {}
    for arm in ARMS:
        key = f"{PREFIX}:{lane}:{dose}:{question}:{arm}"
        result[arm] = candidate_output(candidates[key])
    return result


def review_prompt(frozen: Mapping[str, Any], dose: str, question: str, mapping: Mapping[str, str], answers: Mapping[str, str], *, independent: bool) -> str:
    checks = "\n".join(f"{index}. {item}" for index, item in enumerate(frozen["checklists"][question], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[arm]}" for label, arm in mapping.items())
    role = "independent legal-work reviewer" if independent else "isolated primary legal-work judge"
    return f"""You are an {role}. Score each candidate independently, then compare them. Do not infer model, treatment, or experiment identity. Both candidates answered the same matter with the same supplied material. Judge only the visible work and the supplied-authority boundary.\n\nWeights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale.\n\nFor every required issue, return exactly one indexed status: correct, incorrect, missing, or not_applicable. Prefer the better legal work overall or tie.\n\nMATTER\n{frozen['questions'][question]}\n\nSUPPLIED AUTHORITY\n{authority_text(frozen, dose)}\n\nMATCHED RULE SUMMARY\n{(PRIOR / 'matched-rule-summary-v2.md').read_text()}\n\nREQUIRED ISSUE CHECKS\n{checks}\n\nCANDIDATES\n{candidates}\n"""


def normalized(value: Mapping[str, Any], mapping: Mapping[str, str]) -> dict[str, Any]:
    profiles = {}
    for label, arm in mapping.items():
        item = value["candidates"][label]
        dimensions = {name: {"score": float(item["dimensions"][name]["score"]), "rationale": str(item["dimensions"][name]["rationale"])} for name in DIMENSION_WEIGHTS}
        profiles[arm] = {"dimensions": dimensions, "aggregate": round(sum(dimensions[name]["score"] * weight for name, weight in DIMENSION_WEIGHTS.items()), 3), "required_issues": item["required_issues"], "material_findings": item["material_findings"]}
    reverse = {label: arm for label, arm in mapping.items()}
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {"profiles": profiles, "preference": preference, "comparison": value["comparison"]}


def build_blind_package(frozen: Mapping[str, Any]) -> None:
    package = HERE / "blind-independent-package-v1"
    package.mkdir(exist_ok=True)
    pairs = []
    withheld = {}
    for dose in ALL_DOSES:
        for lane in LANES:
            for question in frozen["questions"]:
                pair_id = f"pair-{len(pairs) + 1:02d}"
                schedule = frozen["schedule"][f"{dose}:{lane}:{question}"]
                mapping = {"Candidate A": schedule["candidate_a"], "Candidate B": schedule["candidate_b"]}
                answers = answers_for(frozen, lane, dose, question)
                payload = {"pair_id": pair_id, "matter": frozen["questions"][question], "supplied_authority": authority_text(frozen, dose), "matched_rule_summary": (PRIOR / "matched-rule-summary-v2.md").read_text(), "required_issue_checks": frozen["checklists"][question], "candidates": {label: answers[arm] for label, arm in mapping.items()}, "answer_sha256": {label: sha256_text(answers[arm]) for label, arm in mapping.items()}}
                path = package / f"{pair_id}.json"
                path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
                pairs.append({"pair_id": pair_id, "path": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "authority_sha256": sha256_text(payload["supplied_authority"])})
                withheld[pair_id] = {"dose": dose, "lane": lane, "question": question, "mapping": mapping}
    manifest = {"version": PREFIX, "pair_count": len(pairs), "pairs": pairs}
    manifest_path = package / "blind-package-manifest-v1.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    (HERE / "withheld-arm-map-v1.json").write_text(json.dumps(withheld, indent=2) + "\n")


def run_reviews(lane: str, frozen: Mapping[str, Any], *, independent: bool) -> None:
    manifest = independent_manifest(lane) if independent else judge_manifest(lane)
    existing = state(manifest)
    independent_model = None
    if independent:
        independent_model = build_model_client(ModelChoice(**frozen["independent_reviewer"]))
    for dose in ALL_DOSES:
        for question in frozen["questions"]:
            kind = "independent" if independent else "judge"
            key = f"{PREFIX}:{lane}:{dose}:{question}:{kind}"
            if existing.get(key, {}).get("status") == "complete":
                print(f"SKIP {key}", flush=True)
                continue
            schedule = frozen["schedule"][f"{dose}:{lane}:{question}"]
            mapping = {"candidate_a": schedule["candidate_a"], "candidate_b": schedule["candidate_b"]}
            answers = answers_for(frozen, lane, dose, question)
            hashes = {arm: sha256_text(value) for arm, value in answers.items()}
            artifact_dir = RUN_ROOT / lane / dose / question / kind
            artifact_dir.mkdir(parents=True, exist_ok=True)
            prompt = review_prompt(frozen, dose, question, mapping, answers, independent=independent)
            schema = profile_schema(tuple(mapping), len(frozen["checklists"][question]))
            (artifact_dir / "review-input.txt").write_text(prompt)
            (artifact_dir / "review-schema.json").write_text(json.dumps(schema, indent=2) + "\n")
            started = {"cell_key": key, "status": "started", "kind": kind, "lane": lane, "dose": dose, "question": question, "mapping": mapping, "answer_sha256": hashes, "prompt_sha256": sha256_text(prompt)}
            append(manifest, started)
            began = time.monotonic()
            if independent:
                try:
                    assert independent_model is not None
                    result = independent_model.call([{"role": "user", "content": prompt}], schema=schema)
                    raw = result.text or ""
                    (artifact_dir / "review-raw.txt").write_text(raw)
                    value = json.loads(raw)
                    output = normalized(value, mapping)
                    (artifact_dir / "review-output.json").write_text(json.dumps(output, indent=2) + "\n")
                    record = {**started, "status": "complete", **output, "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
                except Exception as exc:
                    record = {**started, "status": "review_error", "error": f"{type(exc).__name__}: {exc}", "retryable_connection_failure": retryable(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
            else:
                output_path = artifact_dir / "review-output.json"
                command = ["codex", "--search", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--sandbox", "read-only", "--output-schema", str(artifact_dir / "review-schema.json"), "--output-last-message", str(output_path), "-"]
                completed = subprocess.run(command, input=prompt, text=True, capture_output=True)
                (artifact_dir / "review-stdout.txt").write_text(completed.stdout)
                (artifact_dir / "review-stderr.txt").write_text(completed.stderr)
                if completed.returncode == 0 and output_path.exists():
                    output = normalized(json.loads(output_path.read_text()), mapping)
                    record = {**started, "status": "complete", **output, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
                else:
                    record = {**started, "status": "judge_error", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
            append(manifest, record)
            existing[key] = record
            print(f"{kind.upper()}_DONE " + json.dumps(record, sort_keys=True), flush=True)


def check(lane: str, frozen: Mapping[str, Any]) -> None:
    for question in frozen["questions"]:
        for arm in ARMS:
            got = prior_messages(frozen, lane, question, arm)
            control = frozen["controls"][f"{lane}:{question}:{arm}"]
            if sha256_text(json.dumps(got, sort_keys=True)) != control["message_sha256"]:
                raise RuntimeError(f"Stored control message changed: {lane}:{question}:{arm}")
            run_dir = RUNS / control["run_id"]
            snapshot = json.loads((run_dir / "starting-snapshot.json").read_text())
            old_sources = [
                (source["name"], (run_dir / f"starting-source-{index}.txt").read_text())
                for index, source in enumerate(snapshot["sources"])
            ]
            rebuilt = [
                {"role": "system", "content": (run_dir / "prompt-core.md").read_text()},
                {"role": "user", "content": old_request(frozen["questions"][question], old_sources)},
            ]
            if rebuilt != got:
                raise RuntimeError(f"Control message cannot be reproduced exactly: {lane}:{question}:{arm}")
    labels = []
    for dose in ALL_DOSES:
        for question in frozen["questions"]:
            labels.append(frozen["schedule"][f"{dose}:{lane}:{question}"]["candidate_a"])
    if abs(labels.count(ARMS[0]) - labels.count(ARMS[1])) > 1:
        raise RuntimeError(f"Unbalanced labels for {lane}: {labels}")
    print(json.dumps({"status": "PASS", "lane": lane, "controls": 10, "new_candidates": 20, "judgments": 15, "independent_reviews": 15, "labels": {arm: labels.count(arm) for arm in ARMS}}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--phase", choices=("check", "candidates", "package", "judge", "independent", "all"), default="all")
    args = parser.parse_args()
    load_playmaker_provider_env()
    frozen = load_frozen()
    if args.phase == "check":
        check(args.lane, frozen)
    if args.phase in ("candidates", "all"):
        run_candidates(args.lane, frozen)
    if args.phase in ("package", "all"):
        build_blind_package(frozen)
    if args.phase in ("judge", "all"):
        run_reviews(args.lane, frozen, independent=False)
    if args.phase in ("independent", "all"):
        run_reviews(args.lane, frozen, independent=True)


if __name__ == "__main__":
    main()
