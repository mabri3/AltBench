#!/usr/bin/env python3
from __future__ import annotations

import argparse
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor, as_completed
import importlib.util
import json
from hashlib import sha256
from pathlib import Path
import threading
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE = ROOT / "experiments/terra-evidence-first-disputed-branch-gate-v1"
PRIOR_JUDGE = ROOT / "experiments/iterative-jit-full-loop-model-effort-v1/run_judges_v1.py"

candidate_spec = importlib.util.spec_from_file_location("candidate_runner", HERE / "run_candidates_v1.py")
candidate = importlib.util.module_from_spec(candidate_spec)
assert candidate_spec.loader
candidate_spec.loader.exec_module(candidate)
judge_spec = importlib.util.spec_from_file_location("prior_judge", PRIOR_JUDGE)
prior_judge = importlib.util.module_from_spec(judge_spec)
assert judge_spec.loader
judge_spec.loader.exec_module(prior_judge)

MANIFEST = HERE / "judge-manifest-sol-v1.jsonl"
LOCK = threading.Lock()


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def read_answer(record: Mapping[str, str]) -> str:
    path = ROOT / record["path"]
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"candidate answer changed: {path}")
    return path.read_text()


def completed_rows() -> dict[str, dict[str, Any]]:
    rows = {}
    if MANIFEST.exists():
        for line in MANIFEST.read_text().splitlines():
            if line.strip():
                row = json.loads(line)
                rows[row["cell_key"]] = row
    return rows


def schema(question: Mapping[str, Any], weights: Mapping[str, float], labels: list[str]) -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "candidates": {
                "type": "object",
                "properties": {label: prior_judge.score_schema(question, weights) for label in labels},
                "required": labels,
                "additionalProperties": False,
            },
            "ranking": {
                "type": "array",
                "items": {"type": "string", "enum": labels},
                "minItems": 4,
                "maxItems": 4,
            },
            "comparison": {"type": "string"},
        },
        "required": ["candidates", "ranking", "comparison"],
        "additionalProperties": False,
    }


def run_one(freeze: Mapping[str, Any], answers: Mapping[str, Any], qid: str) -> None:
    if completed_rows().get(qid, {}).get("status") == "complete":
        return
    question = freeze["questions"][qid]
    labels = list(freeze["blind_label_maps"][qid])
    shown = "\n\n".join(
        label + "\n" + read_answer(answers[qid][arm])
        for label, arm in freeze["blind_label_maps"][qid].items()
    )
    prompt = (
        candidate.base.read(freeze["prompts"]["judge"]).rstrip()
        + "\n\nScore all four candidates independently before ranking. Candidate identities are hidden. "
        + "Do not infer process, model, arm, or experiment. Assess calibrated uncertainty as part of "
        + "accuracy, usefulness, and communication; do not reward or punish uncertainty merely because "
        + "it is present. Return every required item and guard exactly once in frozen order.\n\n"
        + candidate.base.r.question_block(question)
        + "\n\nSUPPLIED OFFICIAL AUTHORITY\n"
        + candidate.base.read(question["evaluator_authority"])
        + "\n\n"
        + prior_judge.private_material(question)
        + "\n\nCANDIDATES\n"
        + shown
    )
    client = candidate.base.r.build_client(freeze["judge"], freeze["timeout_seconds"])
    last_error = None
    for attempt in range(1, freeze["maximum_attempts"] + 1):
        try:
            value, metrics = candidate.base.r.call(
                client,
                [{"role": "user", "content": prompt}],
                schema(question, freeze["weights"], labels),
                HERE / "run-v1" / "judge" / qid / f"attempt-{attempt}",
                {},
            )
            break
        except Exception as exc:
            last_error = exc
            if attempt == freeze["maximum_attempts"] or not candidate.base.r.retryable(exc):
                raise
            time.sleep(2 ** attempt)
    else:
        raise last_error
    profiles = {}
    for label, arm in freeze["blind_label_maps"][qid].items():
        profile = value["candidates"][label]
        if [item["id"] for item in profile["required_items"]] != question["required_item_ids"]:
            raise RuntimeError("required item order")
        if [item["id"] for item in profile["critical_guards"]] != question["critical_guard_ids"]:
            raise RuntimeError("critical guard order")
        profile["aggregate"] = round(
            sum(profile["dimensions"][name]["score"] * weight for name, weight in freeze["weights"].items()),
            3,
        )
        profiles[arm] = profile
    row = {
        "cell_key": qid,
        "status": "complete",
        "question_id": qid,
        "profiles": profiles,
        "ranking": [freeze["blind_label_maps"][qid][label] for label in value["ranking"]],
        "comparison": value["comparison"],
        "label_map": freeze["blind_label_maps"][qid],
        "metrics": metrics,
    }
    with LOCK:
        with MANIFEST.open("a") as handle:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    print("JUDGE_DONE " + json.dumps({"qid": qid, "scores": {arm: profile["aggregate"] for arm, profile in profiles.items()}}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["preflight", "run"])
    args = parser.parse_args()
    candidate.base.r.load_playmaker_provider_env()
    freeze = candidate.base.load()
    candidate_freeze = json.loads((HERE / "candidate-freeze-v1.json").read_text())
    if candidate_freeze.get("status") != "frozen_before_judging":
        raise RuntimeError("candidate outputs are not frozen")
    if digest(HERE / "candidate-manifest-v1.jsonl") != candidate_freeze["candidate_manifest_sha256"]:
        raise RuntimeError("candidate manifest changed")
    for qid in freeze["questions"]:
        for arm in ("shared_start", "fork_display", "direct_revision", "gated_revision"):
            read_answer(candidate_freeze["answers"][qid][arm])
    if args.phase == "preflight":
        print("PREFLIGHT_OK 4 matters; 16 frozen answers; 4 balanced blind judgments; no model calls")
        return
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(run_one, freeze, candidate_freeze["answers"], qid) for qid in freeze["questions"]]
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
