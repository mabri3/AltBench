#!/usr/bin/env python3
from __future__ import annotations

import argparse
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import threading
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
candidate_spec = importlib.util.spec_from_file_location("candidate", HERE / "run_candidates_v1.py")
candidate = importlib.util.module_from_spec(candidate_spec)
assert candidate_spec.loader
candidate_spec.loader.exec_module(candidate)
JUDGE_BASE = ROOT / "experiments/iterative-jit-full-loop-model-effort-v1/run_judges_v1.py"
judge_spec = importlib.util.spec_from_file_location("prior_judge", JUDGE_BASE)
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
        raise RuntimeError(f"frozen answer changed: {path}")
    return path.read_text()


def completed() -> set[str]:
    if not MANIFEST.exists():
        return set()
    return {row["cell_key"] for row in map(json.loads, MANIFEST.read_text().splitlines()) if row.get("status") == "complete"}


def schema(question: Mapping[str, Any], weights: Mapping[str, float], labels: list[str]) -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "candidates": {"type": "object", "properties": {label: prior_judge.score_schema(question, weights) for label in labels}, "required": labels, "additionalProperties": False},
            "ranking": {"type": "array", "items": {"type": "string", "enum": labels}, "minItems": 6, "maxItems": 6},
            "comparison": {"type": "string"},
        },
        "required": ["candidates", "ranking", "comparison"],
        "additionalProperties": False,
    }


def run_one(freeze: Mapping[str, Any], frozen: Mapping[str, Any], lane_id: str, qid: str) -> None:
    key = f"{lane_id}:{qid}"
    if key in completed():
        return
    question = freeze["questions"][qid]
    label_map = freeze["blind_label_maps"][lane_id][qid]
    labels = list(label_map)
    shown = "\n\n".join(label + "\n" + read_answer(frozen["answers"][lane_id][qid][arm]) for label, arm in label_map.items())
    prompt = (
        candidate.read(freeze["prompts"]["sol_judge"]).rstrip()
        + "\n\nScore all six candidates independently before ranking. Candidate identities are hidden. "
        + "Do not infer model, arm, process, experiment, runtime, or cost. Do not reward length. "
        + "Treat an unresolved branch as calibrated only when both positions are legally supportable. "
        + "Answers with identical text must receive identical independent profiles. "
        + "Return every required item and guard exactly once in frozen order.\n\n"
        + candidate.prior.prior.question_block(question)
        + "\n\nSUPPLIED OFFICIAL AUTHORITY\n" + candidate.read(question["evaluator_authority"])
        + "\n\n" + prior_judge.private_material(question) + "\n\nCANDIDATES\n" + shown
    )
    client = candidate.prior.prior.build_client(freeze["judge"], freeze["timeout_seconds"])
    for attempt in range(1, freeze["maximum_attempts"] + 1):
        try:
            value, metrics = candidate.prior.prior.call(client, [{"role": "user", "content": prompt}], schema(question, freeze["weights"], labels), HERE / "run-v1" / "judge" / lane_id / qid / f"attempt-{attempt}", {})
            break
        except Exception as exc:
            if attempt == freeze["maximum_attempts"] or not candidate.prior.prior.retryable(exc):
                raise
            time.sleep(2 ** attempt)
    profiles = {}
    hash_profiles: dict[str, dict[str, Any]] = {}
    for label, arm in label_map.items():
        profile = value["candidates"][label]
        if [item["id"] for item in profile["required_items"]] != question["required_item_ids"]:
            raise RuntimeError("required item order")
        if [item["id"] for item in profile["critical_guards"]] != question["critical_guard_ids"]:
            raise RuntimeError("guard order")
        profile["aggregate"] = round(sum(profile["dimensions"][name]["score"] * weight for name, weight in freeze["weights"].items()), 3)
        answer_hash = frozen["answers"][lane_id][qid][arm]["sha256"]
        if answer_hash in hash_profiles and profile != hash_profiles[answer_hash]:
            raise RuntimeError(f"identical answer received different score: {lane_id}:{qid}:{arm}")
        hash_profiles[answer_hash] = profile
        profiles[arm] = profile
    row = {
        "cell_key": key, "status": "complete", "lane": lane_id, "question_id": qid,
        "profiles": profiles, "ranking": [label_map[label] for label in value["ranking"]],
        "comparison": value["comparison"], "label_map": label_map, "metrics": metrics,
    }
    with LOCK:
        with MANIFEST.open("a") as handle:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    print("JUDGE_DONE " + json.dumps({"lane": lane_id, "qid": qid, "scores": {arm: profile["aggregate"] for arm, profile in profiles.items()}}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["preflight", "run"])
    args = parser.parse_args()
    candidate.prior.prior.load_playmaker_provider_env()
    freeze = candidate.load()
    frozen = json.loads((HERE / "candidate-freeze-v1.json").read_text())
    if frozen.get("status") != "frozen_before_judging":
        raise RuntimeError("candidate outputs not frozen")
    if digest(HERE / "candidate-manifest-v1.jsonl") != frozen["candidate_manifest_sha256"]:
        raise RuntimeError("candidate manifest changed")
    count = 0
    for lane_id in freeze["lanes"]:
        for qid in freeze["questions"]:
            for item in frozen["answers"][lane_id][qid].values():
                assert read_answer(item).strip()
                count += 1
    assert count == 48
    if args.phase == "preflight":
        print("PREFLIGHT_OK 8 cells; 48 frozen answers; 8 balanced blind six-way judgments; no model calls")
        return
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(run_one, freeze, frozen, lane_id, qid) for lane_id in freeze["lanes"] for qid in freeze["questions"]]
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
