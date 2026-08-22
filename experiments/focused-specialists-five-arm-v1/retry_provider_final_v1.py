"""Retry one preserved provider-error final under explicit user authorization."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RUNNER_PATH = HERE / "run_five_arm_v1.py"

spec = importlib.util.spec_from_file_location("five_arm_retry_runner", RUNNER_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load five-arm runner")
RUNNER = importlib.util.module_from_spec(spec)
spec.loader.exec_module(RUNNER)
BASE = RUNNER.BASE


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=RUNNER.LANES)
    parser.add_argument("matter")
    parser.add_argument("condition", choices=RUNNER.CONDITIONS)
    parser.add_argument("--attempt", type=int, required=True)
    args = parser.parse_args()
    if args.attempt < 2:
        raise RuntimeError("Retry attempt must be at least 2")

    frozen = RUNNER.load_frozen()
    original_manifest = RUNNER.candidate_manifest(args.lane)
    state = BASE.manifest_state(original_manifest)
    key = RUNNER.final_key(args.lane, args.matter, args.condition)
    prior = state.get(key)
    if not prior or prior.get("status") != "provider_error":
        raise RuntimeError(f"Target is not a preserved provider error: {key}")
    error = str(prior.get("error", ""))
    allowed = ("RESOURCE_EXHAUSTED", "429", "authentication", "timed out", "connection")
    if not any(marker.lower() in error.lower() for marker in allowed):
        raise RuntimeError(f"Provider error is not retry-eligible: {error}")
    prior_dir = ROOT / prior["artifact_dir"]
    if (prior_dir / "answer.md").exists():
        raise RuntimeError("Refusing to replace a usable answer")

    retry_manifest = HERE / (
        f"retry-manifest-{args.lane}-{args.matter}-{args.condition}-attempt{args.attempt}-v1.jsonl"
    )
    if retry_manifest.exists():
        raise RuntimeError("Retry attempt already exists")
    RUNNER.ARTIFACT_ROOT = HERE / "retry-v1" / f"attempt{args.attempt}"
    record = RUNNER.run_final(
        lane=args.lane,
        matter=args.matter,
        condition=args.condition,
        frozen=frozen,
        state=state,
        manifest_path=retry_manifest,
    )
    promoted = {
        **record,
        "retry_attempt": args.attempt,
        "retry_authorization": "user standing instruction for connection/provider availability failures",
        "retry_reason": error,
        "prior_terminal_status": prior.get("status"),
    }
    BASE.append_manifest(original_manifest, promoted)
    print("RETRY_DONE " + json.dumps(promoted, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
