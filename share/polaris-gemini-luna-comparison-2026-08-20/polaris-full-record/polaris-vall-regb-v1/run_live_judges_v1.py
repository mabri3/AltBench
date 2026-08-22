"""Run one Sol judgment at a time as frozen VALL revisions become ready."""

from __future__ import annotations

import importlib.util
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("polaris_vall_runner", HERE / "run_polaris_vall_v1.py")
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Cannot load frozen VALL runner")
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


def main() -> None:
    frozen = runner.load_frozen()
    finished: set[str] = set()
    while len(finished) < len(frozen["matter_order"]):
        candidates = runner.state(runner.CANDIDATES)
        judgments = runner.state(runner.JUDGMENTS)
        progressed = False
        for matter in frozen["matter_order"]:
            key = f"polaris-vall-regb-v1:{matter}:judge"
            prior = judgments.get(key)
            if prior and prior.get("status") == "complete":
                finished.add(matter)
                continue
            revision = candidates.get(f"polaris-vall-regb-v1:{matter}:revision")
            if revision and revision.get("status") == "answered":
                result = runner.judge_one(frozen, matter)
                if result.get("status") == "complete":
                    finished.add(matter)
                print({"matter": matter, "judge": result.get("status"), "raw": result.get("profiles", {}).get("Raw", {}).get("aggregate"), "vall": result.get("profiles", {}).get("VALL", {}).get("aggregate")}, flush=True)
                progressed = True
                break
        if not progressed:
            time.sleep(1)


if __name__ == "__main__":
    main()
