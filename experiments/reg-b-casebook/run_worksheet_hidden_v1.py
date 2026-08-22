"""Run one lane of the frozen hidden-worksheet judge-only replay."""

from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path
from typing import Any, Mapping

from altbench.judge import CodexJudgeRunner, DIMENSION_WEIGHTS


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
INPUT_PATH = OUT_DIR / "worksheet-hidden-inputs-v1.json"
ARTIFACT_DIR = OUT_DIR / "worksheet-hidden-judge-v1"
EXPECTED_INPUT_HASH = (
    "8de5b25f31811dc9c392e3e204ad67e1981fe0b5c6d41047c24c7156b2f1d468"
)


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


def normalize_profile(value: Any) -> dict[str, Any]:
    if not isinstance(value, Mapping):
        raise ValueError("judge candidate profile is missing")
    raw_dimensions = value.get("dimensions")
    if not isinstance(raw_dimensions, Mapping):
        raise ValueError("judge dimensions are missing")
    dimensions: dict[str, dict[str, Any]] = {}
    for name in DIMENSION_WEIGHTS:
        raw = raw_dimensions.get(name)
        if not isinstance(raw, Mapping) or not isinstance(raw.get("score"), (int, float)):
            raise ValueError(f"judge dimension {name!r} is invalid")
        dimensions[name] = {
            "score": max(0.0, min(100.0, float(raw["score"]))),
            "rationale": str(raw.get("rationale", "")),
        }
    aggregate = sum(
        dimensions[name]["score"] * weight
        for name, weight in DIMENSION_WEIGHTS.items()
    )
    findings = value.get("material_findings", [])
    return {
        "dimensions": dimensions,
        "aggregate": round(aggregate, 3),
        "findings": [str(item) for item in findings] if isinstance(findings, list) else [],
    }


def judge_input(cell: Mapping[str, Any], labels: Mapping[str, str]) -> str:
    source_lines = "\n".join(
        f"- {source['name']}: {source['location']}"
        for source in cell["source_provenance"]
    )
    answers = {
        "control": cell["control_answer"],
        "hidden": cell["hidden_answer"],
    }
    candidates = "\n\n".join(
        f"{label.replace('_', ' ').title()}:\n{answers[treatment]}"
        for label, treatment in labels.items()
    )
    return "\n\n".join((
        cell["judge_prompt"],
        f"Question:\n{cell['question']}",
        "Starting or discovered source provenance available to the candidates:\n" + source_lines,
        candidates,
        "Score only the candidate labels supplied above. A missing second candidate means "
        "the peer produced no answer; do not invent or score it.",
    ))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=("luna", "gemini", "deepseek"))
    args = parser.parse_args()
    actual_hash = hashlib.sha256(INPUT_PATH.read_bytes()).hexdigest()
    if actual_hash != EXPECTED_INPUT_HASH:
        raise RuntimeError(f"Input hash mismatch: {actual_hash}")
    payload = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
    cells = [cell for cell in payload["cells"] if cell["lane"] == args.lane]
    expected_count = 5 if args.lane == "deepseek" else 6
    if len(cells) != expected_count:
        raise RuntimeError(f"Expected {expected_count} {args.lane} cells; found {len(cells)}")
    manifest = OUT_DIR / f"worksheet-hidden-manifest-{args.lane}-v1.jsonl"
    prior = manifest_state(manifest)
    runner = CodexJudgeRunner()
    for index, cell in enumerate(cells, start=1):
        cell_key = cell["cell_key"]
        old = prior.get(cell_key)
        if old and old["status"] in {"complete", "judge_error"}:
            print(f"SKIP {index:02d}/{len(cells)} {cell_key} {old['status']}", flush=True)
            continue
        if old and old["status"] == "started":
            raise RuntimeError(f"Incomplete started cell cannot be retried: {cell_key}")
        treatments = ["control", "hidden"]
        random.SystemRandom().shuffle(treatments)
        labels = {f"candidate_{chr(97 + i)}": value for i, value in enumerate(treatments)}
        append_manifest(manifest, {
            "cell_key": cell_key,
            "status": "started",
            "lane": args.lane,
            "question_id": cell["question_id"],
            "repetition": cell["repetition"],
            "mapping": labels,
        })
        artifact_dir = ARTIFACT_DIR / cell_key.replace(":", "-")
        prompt = judge_input(cell, labels)
        artifact_dir.mkdir(parents=True, exist_ok=True)
        (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
        print(f"START {index:02d}/{len(cells)} {cell_key}", flush=True)
        try:
            runner.schema_labels = tuple(labels)
            raw, diagnostics = runner(prompt, artifact_dir)
            raw_candidates = raw.get("candidates")
            if not isinstance(raw_candidates, Mapping):
                raise ValueError("judge result has no candidates object")
            profiles: dict[str, Any] = {}
            for label, treatment in labels.items():
                profiles[treatment] = normalize_profile(raw_candidates.get(label))
            record = {
                "cell_key": cell_key,
                "status": "complete",
                "lane": args.lane,
                "question_id": cell["question_id"],
                "repetition": cell["repetition"],
                "mapping": labels,
                "profiles": profiles,
                "comparison": str(raw.get("comparison", "")),
                "judge_latency_ms": diagnostics.get("latency_ms"),
                "judge_usage": diagnostics.get("usage", {}),
            }
        except Exception as exc:
            record = {
                "cell_key": cell_key,
                "status": "judge_error",
                "lane": args.lane,
                "question_id": cell["question_id"],
                "repetition": cell["repetition"],
                "mapping": labels,
                "error": f"{type(exc).__name__}: {exc}",
            }
        append_manifest(manifest, record)
        prior[cell_key] = record
        print("DONE " + json.dumps(record, sort_keys=True), flush=True)
    final = manifest_state(manifest)
    complete = sum(value["status"] == "complete" for value in final.values())
    print(f"LANE_COMPLETE lane={args.lane} complete={complete}/{len(cells)}", flush=True)


if __name__ == "__main__":
    main()
