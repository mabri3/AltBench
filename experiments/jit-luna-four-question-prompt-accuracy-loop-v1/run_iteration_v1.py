"""Freeze, preflight, and run one four-question Luna JIT prompt iteration."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from typing import Any, Mapping

from altbench.jit_branch_map import MAP_VERSION, branch_map_schema, render_branch_map_handoff, render_branch_map_input
from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE_DIR = ROOT / "experiments/jit-v6-v17-answerable-rest-replication-v1"
BASE_PATH = ROOT / "experiments/jit-revision-v16-answerable-rest-v1/run_experiment_v1.py"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
LANE = "luna"
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


base = load_module("jit_luna_four_loop_base", BASE_PATH)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def record(path: Path) -> dict[str, str]:
    path = path.resolve()
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def read_record(value: Mapping[str, Any]) -> str:
    path = ROOT / str(value["path"])
    if digest(path) != value["sha256"]:
        raise RuntimeError(f"stored artifact changed: {path}")
    return path.read_text()


def iteration_dir(number: int) -> Path:
    return HERE / "iterations" / f"{number:03d}"


def append_jsonl(path: Path, value: Mapping[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(value), sort_keys=True, ensure_ascii=False) + "\n")


def parallel(calls: list[tuple[Any, ...]], fn: Any, workers: int = 4) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(fn, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


def prepare(number: int, map_prompt: Path, revision_prompt: Path) -> None:
    target = iteration_dir(number)
    if target.exists() or not 1 <= number <= 100:
        raise RuntimeError("invalid or existing iteration")
    source = json.loads((SOURCE_DIR / "freeze-manifest-v1.json").read_text())
    prompts = {
        "map": record(map_prompt), "revision": record(revision_prompt),
        "core": source["prompts"]["core"], "answer_schema": source["prompts"]["answer_schema"],
    }
    previous = None
    if number > 1:
        prior = json.loads((iteration_dir(number - 1) / "freeze-manifest-v1.json").read_text())
        previous = {name: prior["prompts"][name]["sha256"] for name in ("map", "revision")}
    frozen = {
        "schema_version": 1, "experiment_id": HERE.name, "iteration": number,
        "status": "frozen", "frozen_at": "2026-08-22",
        "candidates": {LANE: source["candidates"][LANE]}, "judge": source["judge"],
        "questions": source["questions"], "packets": source["packets"],
        "drafts": source["drafts"], "prompts": prompts,
        "component": source["component"], "resolved_inputs": source["resolved_inputs"],
        "required_items": source["required_items"], "critical_guards": source["critical_guards"],
        "previous_prompt_hashes": previous,
        "expected_calls": {"map_successes": 4, "revision_successes": 4, "judge_successes": 4, "total_successes": 12},
        "stop_rule": {"all_legal_accuracy_at_least": 95, "maximum_completed_iterations": 100},
        "execution": {"fresh_context_per_logical_call": True, "parallel_waves": [4, 4, 4]},
    }
    stable = [
        map_prompt.resolve(), revision_prompt.resolve(), ROOT / prompts["core"]["path"],
        ROOT / prompts["answer_schema"]["path"], ROOT / source["component"]["path"],
        BASE_PATH, HERE / "run_iteration_v1.py", HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        *[ROOT / source["packets"][qid]["path"] for qid in QUESTIONS],
        *[ROOT / source["drafts"][qid]["path"] for qid in QUESTIONS],
    ]
    frozen["frozen_artifacts"] = {str(path.relative_to(ROOT)): digest(path) for path in stable}
    target.mkdir(parents=True)
    (target / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "FROZEN", "iteration": number, "prompts": prompts, "planned_calls": 12}, indent=2))


def load_frozen(number: int) -> dict[str, Any]:
    return json.loads((iteration_dir(number) / "freeze-manifest-v1.json").read_text())


def check(number: int) -> None:
    target, frozen = iteration_dir(number), load_frozen(number)
    if frozen["status"] != "frozen" or frozen["iteration"] != number:
        raise RuntimeError("invalid iteration freeze")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if any((target / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "judge-manifest-sol-v1.jsonl")):
        raise RuntimeError("output already exists")
    if frozen["candidates"][LANE] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate identity changed")
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge identity changed")
    if set(frozen["questions"]) != set(QUESTIONS) or frozen["expected_calls"]["total_successes"] != 12:
        raise RuntimeError("question or call schedule changed")
    if MAP_VERSION != "jit_branch_map.v3":
        raise RuntimeError("component version changed")
    json.dumps(branch_map_schema())
    changed = []
    if number == 1:
        expected = {
            "map": digest(ROOT / "prompts/jit-branch-map-v6.md"),
            "revision": digest(ROOT / "prompts/jit-branch-map-revision-v17.md"),
        }
        if any(frozen["prompts"][name]["sha256"] != expected[name] for name in expected):
            raise RuntimeError("iteration 1 is not the v6/v17 baseline")
    else:
        changed = [name for name in ("map", "revision") if frozen["prompts"][name]["sha256"] != frozen["previous_prompt_hashes"][name]]
        if len(changed) != 1:
            raise RuntimeError("exactly one prompt file must change per iteration")
        current = read_record(frozen["prompts"][changed[0]])
        prior = read_record(load_frozen(number - 1)["prompts"][changed[0]])
        added = "\n".join(line for line in current.splitlines() if line not in prior.splitlines())
        forbidden = ("W1C", "RB-02", "FCRA-AN", "Regulation B", "Regulation V", "FCRA", "1681", "1022", "counteroffer", "overdraft", "Experian")
        if not added.strip() or any(value.casefold() in added.casefold() for value in forbidden):
            raise RuntimeError("prompt change is absent or question-specific")
    for qid in QUESTIONS:
        request = base.request_for(frozen, qid)
        map_text = "\n".join((read_record(frozen["prompts"]["map"]), render_branch_map_input(request)))
        revision_text = "\n".join((read_record(frozen["prompts"]["revision"]), read_record(frozen["prompts"]["core"]), read_record(frozen["packets"][qid]), read_record(frozen["drafts"][qid])))
        if any(value in map_text + revision_text for value in frozen["required_items"][qid] + frozen["critical_guards"][qid]):
            raise RuntimeError(f"private controls leaked: {qid}")
    print(json.dumps({"status": "PASS", "iteration": number, "changed_prompt": changed or ["baseline"], "planned_calls": 12, "parallel_waves": [4, 4, 4], "private_controls_hidden": True}, indent=2))


def candidates(number: int) -> None:
    target, frozen = iteration_dir(number), load_frozen(number)
    base.HERE = target
    load_playmaker_provider_env()
    maps = parallel([(frozen, LANE, qid) for qid in QUESTIONS], base.run_map)
    by_qid = {row["question"]: row for row in maps}
    if any(row["status"] not in {"compiled", "invalid_map"} for row in maps):
        raise RuntimeError("map wave incomplete")
    revisions = parallel([(frozen, LANE, qid, by_qid[qid]) for qid in QUESTIONS], base.run_revision)
    if any(row["status"] != "answered" for row in revisions):
        raise RuntimeError("revision wave incomplete")


def score_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    item = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"], "additionalProperties": False}
    guard = {"type": "object", "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["index", "status", "explanation", "exact_answer_text"], "additionalProperties": False}
    profile = {"type": "object", "properties": {
        "dimensions": {"type": "object", "properties": {name: score for name in WEIGHTS}, "required": list(WEIGHTS), "additionalProperties": False},
        "required_items": {"type": "array", "items": item, "minItems": len(frozen["required_items"][qid]), "maxItems": len(frozen["required_items"][qid])},
        "critical_guards": {"type": "array", "items": guard, "minItems": len(frozen["critical_guards"][qid]), "maxItems": len(frozen["critical_guards"][qid])},
        "material_legal_errors": {"type": "array", "items": {"type": "string"}}, "material_omissions": {"type": "array", "items": {"type": "string"}},
        "citation_findings": {"type": "array", "items": {"type": "string"}}, "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}}, "overall_rationale": {"type": "string"}},
        "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"], "additionalProperties": False}
    return {"type": "object", "properties": {"question_id": {"type": "string", "enum": [qid]}, "candidate": profile}, "required": ["question_id", "candidate"], "additionalProperties": False}


def judge_prompt(frozen: Mapping[str, Any], qid: str, answer: str) -> str:
    required = "\n".join(f"{i}. {value}" for i, value in enumerate(frozen["required_items"][qid], 1))
    guards = "\n".join(f"{i}. {value}" for i, value in enumerate(frozen["critical_guards"][qid], 1))
    return f"""You are an isolated legal-work judge. Score neutral Candidate A independently. Do not infer model, provider, prompt, treatment, experiment, runtime, or token identity. Use only the fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

Return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts.

{base.question_block(frozen, qid)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{read_record(frozen['packets'][qid]).rstrip()}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATE A
{answer}"""


def run_judge(number: int, qid: str) -> dict[str, Any]:
    target, frozen = iteration_dir(number), load_frozen(number)
    base.HERE = target
    revision = base.latest(target / "candidate-manifest-luna-v1.jsonl").get(f"{LANE}:{qid}:revision")
    if not revision or revision.get("status") != "answered":
        raise RuntimeError(f"answer absent: {qid}")
    answer_path = ROOT / revision["artifact_dir"] / "answer.md"
    answer, prompt = answer_path.read_text(), judge_prompt(frozen, qid, answer_path.read_text())
    manifest = target / "judge-manifest-sol-v1.jsonl"
    for attempt in range(1, 4):
        artifact = target / "run-v1" / "judge" / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path, output_path = artifact / "schema.json", artifact / "output.json"
        schema_path.write_text(json.dumps(score_schema(frozen, qid), indent=2) + "\n")
        (artifact / "input.txt").write_text(prompt)
        started = {"cell_key": f"sol:{qid}:iteration:{number:03d}", "status": "started", "iteration": number, "question": qid, "attempt": attempt, "answer_sha256": text_digest(answer), "prompt_sha256": text_digest(prompt)}
        append_jsonl(manifest, started)
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f"altbench-luna-four-{number:03d}-{qid.lower()}-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        if completed.returncode == 0 and output_path.exists():
            profile = json.loads(output_path.read_text())["candidate"]
            if [x["index"] for x in profile["required_items"]] != list(range(1, len(frozen["required_items"][qid]) + 1)) or [x["index"] for x in profile["critical_guards"]] != list(range(1, len(frozen["critical_guards"][qid]) + 1)):
                raise RuntimeError("judge indexes invalid")
            aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
            result = {**started, "status": "complete", "aggregate": aggregate, "profile": profile, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
            append_jsonl(manifest, result)
            print("SCORE_DONE " + json.dumps(result, sort_keys=True), flush=True)
            return result
        failure = {**started, "status": "judge_error", "returncode": completed.returncode, "error": completed.stderr[-1000:], "latency_ms": round((time.monotonic() - began) * 1000, 3)}
        append_jsonl(manifest, failure)
        if attempt < 3:
            time.sleep(2 ** attempt)
            continue
        raise RuntimeError(f"judge failed: {qid}")
    raise AssertionError("unreachable")


def score(number: int) -> None:
    results = parallel([(number, qid) for qid in QUESTIONS], run_judge)
    by_qid = {row["question"]: row for row in results}
    analysis = {
        "iteration": number, "status": "complete",
        "prompts": load_frozen(number)["prompts"],
        "questions": {qid: {"aggregate": by_qid[qid]["aggregate"], "dimensions": {name: float(by_qid[qid]["profile"]["dimensions"][name]["score"]) for name in WEIGHTS}, "required_items": by_qid[qid]["profile"]["required_items"], "critical_guards": by_qid[qid]["profile"]["critical_guards"], "material_legal_errors": by_qid[qid]["profile"]["material_legal_errors"], "material_omissions": by_qid[qid]["profile"]["material_omissions"], "citation_findings": by_qid[qid]["profile"]["citation_findings"], "invented_or_changed_facts": by_qid[qid]["profile"]["invented_or_changed_facts"], "overall_rationale": by_qid[qid]["profile"]["overall_rationale"]} for qid in QUESTIONS},
    }
    analysis["all_accuracy_at_least_95"] = all(analysis["questions"][qid]["dimensions"]["legal_accuracy"] >= 95 for qid in QUESTIONS)
    (iteration_dir(number) / "analysis-v1.json").write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + "\n")
    append_jsonl(HERE / "iteration-summary-v1.jsonl", {"iteration": number, "all_accuracy_at_least_95": analysis["all_accuracy_at_least_95"], "questions": {qid: {"aggregate": analysis["questions"][qid]["aggregate"], **analysis["questions"][qid]["dimensions"]} for qid in QUESTIONS}, "prompt_hashes": {name: analysis["prompts"][name]["sha256"] for name in ("map", "revision")}})
    print("ITERATION_DONE " + json.dumps(analysis, sort_keys=True), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "check", "candidates", "score"))
    parser.add_argument("--iteration", type=int, required=True)
    parser.add_argument("--map-prompt", type=Path)
    parser.add_argument("--revision-prompt", type=Path)
    args = parser.parse_args()
    if args.phase == "prepare":
        if args.map_prompt is None or args.revision_prompt is None:
            raise RuntimeError("both prompt paths are required")
        prepare(args.iteration, args.map_prompt, args.revision_prompt)
    else:
        {"check": check, "candidates": candidates, "score": score}[args.phase](args.iteration)


if __name__ == "__main__":
    main()
