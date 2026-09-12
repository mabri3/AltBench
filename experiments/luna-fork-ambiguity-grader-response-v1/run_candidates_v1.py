#!/usr/bin/env python3
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE = ROOT / "experiments/terra-evidence-first-disputed-branch-gate-v1"

spec = importlib.util.spec_from_file_location("base_candidate_runner", BASE / "run_candidates_v1.py")
base = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(base)

base.HERE = HERE
base.FREEZE = HERE / "freeze-manifest-v1.json"
base.RUN = HERE / "run-v1"
base.MANIFEST = HERE / "candidate-manifest-v1.jsonl"


def fork_text(shared: str, objection: dict[str, object]) -> str:
    return (
        shared.rstrip()
        + "\n\n## Disputed branch for counsel review\n\n"
        + "The automated review raised a material interpretive fork. It has not changed the recommendation above.\n\n"
        + f"- **Current answer under review:** {objection['disputed_claim']}\n"
        + f"- **Alternative reading raised by the critic:** {objection['claimed_contradiction']}\n"
        + f"- **Authority cited by the critic:** “{objection['exact_quote']}” ({objection['locator']})\n"
        + f"- **Correction proposed by the critic:** {objection['proposed_correction']}\n"
        + "- **Why this remains open:** The same model raised the objection and did not supply an independent basis to resolve the competing reading.\n\n"
        + "**Interim product direction:** Keep the recommendation above controlling. Do not implement the proposed correction unless counsel expressly resolves this branch.\n"
    )


def add_fork(qid: str) -> None:
    question_dir = HERE / "run-v1" / qid
    shared = (question_dir / "shared-start.md").read_text()
    record = json.loads((question_dir / "objection.json").read_text())
    answer = fork_text(shared, record["objection"]) if record["admitted"] else shared
    (question_dir / "fork-final.md").write_text(answer)


def run_question(freeze: dict[str, object], qid: str) -> None:
    base.run_question(freeze, qid)
    add_fork(qid)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["preflight", "run"])
    args = parser.parse_args()
    base.r.load_playmaker_provider_env()
    freeze = base.load()
    for question in freeze["questions"].values():
        request = base.request(question)
        state = json.loads(base.read(question["shared_state"]))
        assert not base.validate_branch_map(state["branch_map"], request)
    if args.phase == "preflight":
        print("PREFLIGHT_OK 4 Luna shared states; 4 critics; 4 deterministic fork cells; direct and gated arms; 4 judges; no model calls")
        return
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(run_question, freeze, qid) for qid in freeze["questions"]]
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
