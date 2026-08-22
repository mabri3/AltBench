"""Rerun one connection-failed final while preserving the failed attempt."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RUNNER_PATH = HERE / "run_matched_deprivation_v2.py"


def load_runner():
    spec = importlib.util.spec_from_file_location("matched_deprivation_v2_retry", RUNNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load version 2 runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.RUNNER


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=("luna", "gemini", "deepseek"))
    parser.add_argument("matter", choices=("JR-01", "JR-02", "JR-03", "JR-04"))
    parser.add_argument("attempt", type=int)
    args = parser.parse_args()
    runner = load_runner()
    frozen = runner.load_frozen()
    main_manifest = runner.candidate_manifest(args.lane)
    state = runner.BASE.manifest_state(main_manifest)
    final_key = runner.final_key(args.lane, args.matter)
    prior = state.get(final_key)
    if not prior or prior.get("status") != "provider_error":
        raise RuntimeError("The latest final record is not a provider error")
    specialist = state[runner.specialist_key(args.lane, args.matter)]
    retry_manifest = HERE / f"retry-manifest-{args.lane}-{args.matter}-attempt{args.attempt}-v2.jsonl"
    runner.ARTIFACT_ROOT = HERE / "run-v2-retries" / f"attempt-{args.attempt}"
    record = runner.run_final(args.lane, args.matter, frozen, specialist, retry_manifest)
    accepted = {
        **record,
        "cell_key": final_key,
        "attempt": args.attempt,
        "retry_authorized_by_user": True,
        "retried_status": prior.get("status"),
        "retried_error": prior.get("error"),
    }
    runner.BASE.append_manifest(main_manifest, accepted)
    print("RETRY_ACCEPTED " + json.dumps(accepted, sort_keys=True), flush=True)
    if accepted.get("status") != "answered":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
