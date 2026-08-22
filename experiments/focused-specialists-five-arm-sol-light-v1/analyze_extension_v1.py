"""Run the parent analyzer for the one-lane Sol Light extension."""

from __future__ import annotations

import importlib.util
import math
import statistics
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT = ROOT / "experiments" / "focused-specialists-five-arm-v1" / "analyze_five_arm_v1.py"
spec = importlib.util.spec_from_file_location("sol_light_parent_analyzer", PARENT)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load parent analyzer")
A = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)

A.HERE = HERE
A.FREEZE_PATH = HERE / "combined-freeze-v1.json"
A.ANALYSIS_PATH = HERE / "analysis-v1.json"
A.RESULTS_PATH = HERE / "results-v1.md"
A.PREFIX = "focused-specialists-five-arm-sol-light-v1"
A.LANES = ("sol_light",)


def interval_90(values: list[float]) -> dict[str, float | int | None]:
    if len(values) < 2:
        return {"n": len(values), "mean": A.mean(values), "low": None, "high": None}
    center = statistics.mean(values)
    critical = 2.353 if len(values) == 4 else 1.833
    margin = critical * statistics.stdev(values) / math.sqrt(len(values))
    return {
        "n": len(values),
        "mean": round(center, 3),
        "low": round(center - margin, 3),
        "high": round(center + margin, 3),
    }


A.interval_90 = interval_90


def main() -> None:
    A.main()
    text = A.RESULTS_PATH.read_text(encoding="utf-8")
    text = text.replace(
        "# Focused Specialists Five-Arm Experiment, Version 1",
        "# Focused Specialists Five-Arm Sol Light Extension, Version 1",
    )
    text = text.replace("`/48`", "`/16`").replace("`/60`", "`/20`").replace("`/72`", "`/24`")
    A.RESULTS_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
