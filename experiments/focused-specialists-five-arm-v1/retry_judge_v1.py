"""Retry one interrupted judge call without replacing its preserved artifacts."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RUNNER_PATH = HERE / "run_five_arm_v1.py"

spec = importlib.util.spec_from_file_location("five_arm_judge_retry_runner", RUNNER_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load five-arm runner")
RUNNER = importlib.util.module_from_spec(spec)
spec.loader.exec_module(RUNNER)
BASE = RUNNER.BASE


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=RUNNER.LANES)
    parser.add_argument("matter")
    parser.add_argument("contrast")
    parser.add_argument("--attempt", type=int, required=True)
    args = parser.parse_args()
    if args.attempt < 2:
        raise RuntimeError("Retry attempt must be at least 2")

    frozen = RUNNER.load_frozen()
    original_manifest = RUNNER.judge_manifest(args.lane)
    state = BASE.manifest_state(original_manifest)
    key = RUNNER.judge_key(args.lane, args.matter, args.contrast)
    prior = state.get(key)
    if not prior or prior.get("status") != "started":
        raise RuntimeError(f"Target is not a preserved interrupted judge: {key}")

    contrasts = {item["id"]: item for item in frozen["contrasts"]}
    if args.contrast not in contrasts:
        raise RuntimeError(f"Unknown contrast: {args.contrast}")
    retry_manifest = HERE / (
        f"retry-manifest-judge-{args.lane}-{args.matter}-{args.contrast}"
        f"-attempt{args.attempt}-v1.jsonl"
    )
    if retry_manifest.exists():
        raise RuntimeError("Retry attempt already exists")

    RUNNER.ARTIFACT_ROOT = (
        HERE / "retry-v1" / f"judge-attempt{args.attempt}"
    )
    candidates = BASE.manifest_state(RUNNER.candidate_manifest(args.lane))
    record = RUNNER.run_judge(
        lane=args.lane,
        matter=args.matter,
        contrast=contrasts[args.contrast],
        frozen=frozen,
        candidate_state=candidates,
        manifest_path=retry_manifest,
    )
    promoted = {
        **record,
        "retry_attempt": args.attempt,
        "retry_authorization": (
            "user standing instruction for connection/provider availability failures"
        ),
        "retry_reason": "judge subprocess made no progress for about seven minutes",
        "prior_terminal_status": prior.get("status"),
    }
    BASE.append_manifest(original_manifest, promoted)
    print("RETRY_JUDGE_DONE " + json.dumps(promoted, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
