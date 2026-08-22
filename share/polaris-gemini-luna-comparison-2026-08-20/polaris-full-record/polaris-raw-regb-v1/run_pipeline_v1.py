"""Resume the frozen test with two Polaris workers and one judge worker."""

from __future__ import annotations

import importlib.util
import json
from concurrent.futures import Future, ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = HERE / "run_polaris_raw_v1.py"

spec = importlib.util.spec_from_file_location("polaris_raw_base", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load frozen Polaris runner")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def candidate_key(matter: str) -> str:
    return f"polaris-raw-regb-v1:{matter}:P0"


def judge_key(matter: str) -> str:
    return f"polaris-raw-regb-v1:{matter}:judge:P0"


def run() -> None:
    frozen = base.load_frozen()
    candidates = base.state(base.CANDIDATES)
    judgments = base.state(base.JUDGMENTS)

    pending: dict[Future[dict[str, Any]], str] = {}
    with ThreadPoolExecutor(max_workers=2, thread_name_prefix="polaris") as pool:
        for matter in frozen["matter_order"]:
            prior = candidates.get(candidate_key(matter))
            if prior and prior.get("status") == "answered":
                continue
            if prior and prior.get("status") == "started":
                base.append(base.CANDIDATES, {
                    **prior,
                    "status": "interrupted",
                    "error": "User-authorized scheduling switch interrupted the in-flight call before provider text returned.",
                })
            pending[pool.submit(base.candidate_call, frozen, matter)] = matter

        # Score already completed answers first when they lack a judgment.
        for matter in frozen["matter_order"]:
            candidate = candidates.get(candidate_key(matter))
            judgment = judgments.get(judge_key(matter))
            if candidate and candidate.get("status") == "answered" and not (judgment and judgment.get("status") == "complete"):
                judgments[judge_key(matter)] = base.judge_call(frozen, matter, candidate)

        # Candidate workers continue while this single thread scores each
        # completed answer. At most two Polaris calls and one judge call run.
        for future in as_completed(pending):
            matter = pending[future]
            candidate = future.result()
            candidates[candidate_key(matter)] = candidate
            if candidate.get("status") != "answered":
                print(json.dumps({"matter": matter, "candidate": candidate.get("status"), "judge": "not_run"}), flush=True)
                continue
            judgment = base.judge_call(frozen, matter, candidate)
            judgments[judge_key(matter)] = judgment
            print(json.dumps({"matter": matter, "candidate": candidate.get("status"), "judge": judgment.get("status"), "score": judgment.get("profile", {}).get("aggregate")}), flush=True)


if __name__ == "__main__":
    run()

