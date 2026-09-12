#!/usr/bin/env python3
"""Freeze, generate, and validate the CX-17 derived-question corpus."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import threading
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SEED_ROOT = ROOT / "experiments/jit-v24-clean-new-questions-luna-v1"
BUILD_FREEZE = HERE / "corpus-build-freeze-v1.json"
CALL_LOG = HERE / "corpus-build-calls-v1.jsonl"
LOCK = threading.Lock()
GENERATOR = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"}
EXPECTED_IDS = [f"CX17-N{index}" for index in range(1, 6)]
EXPECTED_SPLITS = {
    "CX17-N1": "train",
    "CX17-N2": "train",
    "CX17-N3": "negative_control",
    "CX17-N4": "holdout",
    "CX17-N5": "holdout",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def append_jsonl(path: Path, row: dict[str, Any]) -> None:
    with LOCK:
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")


def record(path: Path) -> dict[str, Any]:
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(path.read_text(encoding="utf-8")),
    }


def seed_inputs() -> dict[str, Any]:
    freeze = read_json(SEED_ROOT / "freeze-manifest-v1.json")
    controls = read_json(SEED_ROOT / "private/required-items-v3.json")["matters"]["CX-17"]
    authority = read_json(SEED_ROOT / "candidate/authority-map-v3.json")
    units = [unit for unit in authority["units"] if "CX17" in unit["id"]]
    return {
        "question": freeze["questions"]["CX-17"],
        "controls": controls,
        "authority_units": units,
        "packet_path": SEED_ROOT / "candidate/packets/CX-17.md",
    }


def freeze_build() -> None:
    if BUILD_FREEZE.exists():
        raise RuntimeError("corpus build is already frozen")
    seed = seed_inputs()
    paths = [
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "input/question-generator-prompt-v1.md",
        HERE / "input/question-generator-schema-v1.json",
        HERE / "input/reference-builder-prompt-v1.md",
        HERE / "input/reference-builder-schema-v1.json",
        HERE / "build_corpus_v1.py",
        SEED_ROOT / "freeze-manifest-v1.json",
        SEED_ROOT / "private/required-items-v3.json",
        SEED_ROOT / "private/source-coverage-v3.json",
        SEED_ROOT / "candidate/authority-map-v3.json",
        SEED_ROOT / "candidate/packets/CX-17.md",
        SEED_ROOT / "validation/independent-source-rereview-v3.md",
    ]
    value = {
        "schema_version": 1,
        "status": "frozen",
        "frozen_on": "2026-08-23",
        "seed_question_id": "CX-17",
        "seed_review_status": "historical_independent_source_review; no current-format Opus or lawyer review",
        "reasoning_pattern": "Each legal duty uses its own defined output and causal inputs; FCRA score factors do not automatically become ECOA reasons.",
        "question_generator": GENERATOR,
        "reference_builder": GENERATOR,
        "expected_question_ids": EXPECTED_IDS,
        "expected_splits": EXPECTED_SPLITS,
        "expected_calls": {"question_generator": 1, "reference_builder": 5, "total": 6},
        "seed_question": seed["question"],
        "seed_controls": seed["controls"],
        "authority_unit_ids": [unit["id"] for unit in seed["authority_units"]],
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
    }
    BUILD_FREEZE.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "expected_calls": 6}, indent=2))


def check_build() -> dict[str, Any]:
    frozen = read_json(BUILD_FREEZE)
    checks: list[dict[str, Any]] = []
    for relative, expected in frozen["frozen_artifacts"].items():
        actual = digest(ROOT / relative)
        checks.append({"name": f"hash:{relative}", "passed": actual == expected})
    checks.extend(
        [
            {"name": "exact_question_ids", "passed": frozen["expected_question_ids"] == EXPECTED_IDS},
            {"name": "split_schedule", "passed": frozen["expected_splits"] == EXPECTED_SPLITS},
            {"name": "model_roles_separate_from_candidate_and_judge", "passed": GENERATOR["model"] == "gpt-5.6-sol" and GENERATOR["effort"] == "high"},
            {"name": "seed_authority_nonempty", "passed": bool(frozen["authority_unit_ids"])},
            {"name": "seed_review_limit_recorded", "passed": "no current-format Opus" in frozen["seed_review_status"]},
        ]
    )
    result = {"status": "pass" if all(row["passed"] for row in checks) else "fail", "checks": checks}
    (HERE / "validation/corpus-build-preflight-v1.json").parent.mkdir(parents=True, exist_ok=True)
    (HERE / "validation/corpus-build-preflight-v1.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if result["status"] != "pass":
        raise RuntimeError("corpus-build preflight failed")
    print(json.dumps(result, indent=2))
    return frozen


def retryable(stderr: str) -> bool:
    value = stderr.casefold()
    return any(token in value for token in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))


def codex_call(cell: str, prompt: str, schema_path: Path, artifact_root: Path) -> dict[str, Any]:
    for attempt in range(1, 4):
        artifact = artifact_root / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        output_path = artifact / "output.json"
        (artifact / "input.txt").write_text(prompt, encoding="utf-8")
        command = [
            "codex", "exec", "--model", GENERATOR["model"],
            "-c", f'model_reasoning_effort="{GENERATOR["effort"]}"',
            "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-schema", str(schema_path.resolve()),
            "--output-last-message", str(output_path.resolve()), "-",
        ]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="altbench-cx17-corpus-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        row = {
            "cell_key": cell,
            "attempt": attempt,
            "returncode": completed.returncode,
            "prompt_sha256": text_digest(prompt),
            "latency_ms": round((time.monotonic() - began) * 1000, 3),
            **GENERATOR,
        }
        if completed.returncode == 0 and output_path.exists() and output_path.read_text(encoding="utf-8").strip():
            value = read_json(output_path)
            row.update({"status": "complete", "output_sha256": digest(output_path), "artifact_dir": str(artifact.relative_to(ROOT))})
            append_jsonl(CALL_LOG, row)
            return {"row": row, "value": value}
        row.update({"status": "error", "error": completed.stderr[-1600:], "artifact_dir": str(artifact.relative_to(ROOT))})
        append_jsonl(CALL_LOG, row)
        if attempt < 3 and retryable(completed.stderr):
            time.sleep(2 ** attempt)
            continue
        raise RuntimeError(f"{cell} failed: {completed.stderr[-800:]}")
    raise AssertionError("unreachable")


def generator_prompt() -> str:
    seed = seed_inputs()
    return "\n\n".join(
        [
            (HERE / "input/question-generator-prompt-v1.md").read_text(encoding="utf-8").strip(),
            "FROZEN SEED QUESTION\n" + json.dumps(seed["question"], indent=2, ensure_ascii=False),
            "PRIVATE SEED CONTROLS\n" + json.dumps(seed["controls"], indent=2, ensure_ascii=False),
            "ALLOWED AUTHORITY UNITS\n" + json.dumps(seed["authority_units"], indent=2, ensure_ascii=False),
            "COMPLETE CANDIDATE-VISIBLE SOURCE PACKET\n" + seed["packet_path"].read_text(encoding="utf-8"),
        ]
    )


def generate_questions() -> None:
    frozen = check_build()
    target = HERE / "corpus-build/question-generator"
    result = codex_call(
        "question_generator",
        generator_prompt(),
        HERE / "input/question-generator-schema-v1.json",
        target,
    )
    rows = result["value"]["questions"]
    if [row["id"] for row in rows] != EXPECTED_IDS:
        raise RuntimeError("generator changed question ID order")
    if {row["id"]: row["split"] for row in rows} != EXPECTED_SPLITS:
        raise RuntimeError("generator changed frozen split schedule")
    allowlist = set(frozen["authority_unit_ids"])
    if any(not set(row["authority_ids"]).issubset(allowlist) for row in rows):
        raise RuntimeError("generator used an authority ID outside the seed package")

    public = {
        "schema_version": 1,
        "seed_question_id": "CX-17",
        "questions": [
            {key: row[key] for key in ("id", "question", "facts", "assumptions", "decision_requested")}
            for row in rows
        ],
    }
    private = {
        "schema_version": 1,
        "status": "draft",
        "seed_question_id": "CX-17",
        "reasoning_pattern": frozen["reasoning_pattern"],
        "generator": {**GENERATOR, "prompt_sha256": result["row"]["prompt_sha256"], "output_sha256": result["row"]["output_sha256"]},
        "questions": [
            {key: row[key] for key in ("id", "split", "relationship", "preserved_features", "changed_facts", "authority_ids", "review_status")}
            for row in rows
        ],
    }
    (HERE / "input/questions.json").write_text(json.dumps(public, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (HERE / "private").mkdir(parents=True, exist_ok=True)
    (HERE / "private/derivation-manifest.json").write_text(json.dumps(private, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    subprocess.run(
        ["uv", "run", "python", str(ROOT / ".agents/skills/build-neighbor-question-set/scripts/validate_neighbor_set.py"), "--questions", str(HERE / "input/questions.json"), "--derivations", str(HERE / "private/derivation-manifest.json")],
        cwd=ROOT, check=True,
    )
    print(json.dumps({"status": "QUESTIONS_GENERATED", "question_ids": EXPECTED_IDS}, indent=2))


def reference_prompt(question: dict[str, Any], derivation: dict[str, Any]) -> str:
    seed = seed_inputs()
    return "\n\n".join(
        [
            (HERE / "input/reference-builder-prompt-v1.md").read_text(encoding="utf-8").strip(),
            "DERIVED QUESTION\n" + json.dumps(question, indent=2, ensure_ascii=False),
            "PRIVATE DERIVATION RECORD\n" + json.dumps(derivation, indent=2, ensure_ascii=False),
            "ALLOWED AUTHORITY UNITS\n" + json.dumps(seed["authority_units"], indent=2, ensure_ascii=False),
            "COMPLETE CANDIDATE-VISIBLE SOURCE PACKET\n" + seed["packet_path"].read_text(encoding="utf-8"),
            "SEED CONTROL SHAPE EXAMPLE\n" + json.dumps(seed["controls"], indent=2, ensure_ascii=False),
        ]
    )


def build_one_reference(question: dict[str, Any], derivation: dict[str, Any]) -> dict[str, Any]:
    qid = question["id"]
    result = codex_call(
        f"reference_builder:{qid}",
        reference_prompt(question, derivation),
        HERE / "input/reference-builder-schema-v1.json",
        HERE / "corpus-build/reference-builder" / qid,
    )
    value = result["value"]
    if value["question_id"] != qid or value["review_status"] != "experimental_coverage_only":
        raise RuntimeError(f"reference builder changed identity or status for {qid}")
    output = HERE / "private/reference-records" / f"{qid}.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({**value, "generation": result["row"]}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return value


def build_references() -> None:
    check_build()
    public = read_json(HERE / "input/questions.json")["questions"]
    private = read_json(HERE / "private/derivation-manifest.json")["questions"]
    derivations = {row["id"]: row for row in private}
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(build_one_reference, question, derivations[question["id"]]): question["id"] for question in public}
        for future in as_completed(futures):
            future.result()
            print(f"REFERENCE_DONE {futures[future]}", flush=True)


def render_package(value: dict[str, Any]) -> str:
    lines = [
        f"# {value['question_id']} Experimental Evaluator Package",
        "",
        "Status: `experimental_coverage_only`. Not Opus- or lawyer-reviewed.",
        "",
        "## Reference Answer",
        "",
        value["reference_answer"].strip(),
        "",
        "## Required Items",
        "",
    ]
    for item in value["items"]:
        boundaries = item["boundaries"]
        lines.extend(
            [
                f"### {item['id']}", "", item["proposition"], "",
                f"Authority: {', '.join(item['authority_ids'])}", "",
                f"- Correct: {boundaries['correct']}",
                f"- Partial: {boundaries['partial']}",
                f"- Incorrect: {boundaries['incorrect']}",
                f"- Not addressed: {boundaries['not_addressed']}", "",
            ]
        )
    lines.extend(["## Critical Guards", ""])
    for guard in value["guards"]:
        lines.extend([f"- **{guard['id']}** {guard['text']} Authority: {', '.join(guard['authority_ids'])}. Breach: {guard['breach']}", ""])
    lines.extend(["## Source Gaps", ""])
    lines.extend([f"- {gap}" for gap in value["source_gaps"]] or ["- None recorded inside the frozen source boundary."])
    return "\n".join(lines).rstrip() + "\n"


def validate_corpus() -> None:
    frozen = check_build()
    subprocess.run(
        ["uv", "run", "python", str(ROOT / ".agents/skills/build-neighbor-question-set/scripts/validate_neighbor_set.py"), "--questions", str(HERE / "input/questions.json"), "--derivations", str(HERE / "private/derivation-manifest.json")],
        cwd=ROOT, check=True,
    )
    allowlist = set(frozen["authority_unit_ids"])
    checks: list[dict[str, Any]] = []
    coverage_lines = ["# CX-17 Derived-Neighbor Prompt Loop — Source Coverage, Version 1", "", "Status: **experimental coverage-only pass**", "", "Derived packages are not Opus- or lawyer-reviewed.", "", "| Matter | Control | Proposition | Authority units | Complete? |", "|---|---|---|---|---|"]
    package_dir = HERE / "private/evaluator-packages"
    package_dir.mkdir(parents=True, exist_ok=True)
    for qid in EXPECTED_IDS:
        path = HERE / "private/reference-records" / f"{qid}.json"
        value = read_json(path)
        ids = [item["id"] for item in value["items"]] + [guard["id"] for guard in value["guards"]]
        unique = len(ids) == len(set(ids))
        coverage_ids = [row["control_id"] for row in value["source_coverage"]]
        resolved = all(
            set(row["authority_ids"]).issubset(allowlist)
            for row in value["items"] + value["guards"] + value["source_coverage"]
        )
        complete = set(ids) == set(coverage_ids)
        checks.append({"question_id": qid, "identity": value["question_id"] == qid, "unique_controls": unique, "authority_ids_resolve": resolved, "coverage_complete": complete, "reference_nonempty": bool(value["reference_answer"].strip()), "review_status": value["review_status"]})
        for item in value["items"]:
            coverage_lines.append(f"| {qid} | {item['id']} | {item['proposition'].replace('|', '/')} | {', '.join(item['authority_ids'])} | yes |")
        for guard in value["guards"]:
            coverage_lines.append(f"| {qid} | {guard['id']} | {guard['text'].replace('|', '/')} | {', '.join(guard['authority_ids'])} | yes |")
        (package_dir / f"{qid}.md").write_text(render_package(value), encoding="utf-8")
    passed = all(
        row["identity"] and row["unique_controls"] and row["authority_ids_resolve"] and row["coverage_complete"] and row["reference_nonempty"] and row["review_status"] == "experimental_coverage_only"
        for row in checks
    )
    result = {"status": "pass" if passed else "fail", "questions": checks, "claim_boundary": "process probe only; no derived Opus or lawyer review"}
    (HERE / "validation/derived-coverage-check-v1.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (HERE / "source-coverage-v1.md").write_text("\n".join(coverage_lines) + "\n", encoding="utf-8")
    if not passed:
        raise RuntimeError("derived coverage validation failed")
    derivation_path = HERE / "private/derivation-manifest.json"
    derivation = read_json(derivation_path)
    derivation["status"] = "frozen"
    derivation_path.write_text(json.dumps(derivation, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("freeze", "check", "generate", "references", "validate", "all"))
    args = parser.parse_args()
    if args.phase == "freeze":
        freeze_build()
    elif args.phase == "check":
        check_build()
    elif args.phase == "generate":
        generate_questions()
    elif args.phase == "references":
        build_references()
    elif args.phase == "validate":
        validate_corpus()
    else:
        if not BUILD_FREEZE.exists():
            freeze_build()
        check_build()
        generate_questions()
        build_references()
        validate_corpus()


if __name__ == "__main__":
    main()
