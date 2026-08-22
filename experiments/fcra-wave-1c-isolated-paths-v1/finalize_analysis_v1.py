"""Add pooled and resource results after the frozen run is complete."""

from __future__ import annotations

from collections import defaultdict
import json
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
LANES = ("luna", "gemini")
CONDITIONS = ("combined_vall", "isolated_paths")


def latest(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        item = json.loads(line)
        result[item["cell_key"]] = item
    return result


def main() -> None:
    path = HERE / "analysis-v1.json"
    result = json.loads(path.read_text(encoding="utf-8"))
    resources: dict[str, Any] = {}
    for lane in LANES:
        groups: dict[str, dict[str, Any]] = defaultdict(
            lambda: {"calls": 0, "latency_ms": 0.0, "input_tokens": 0, "output_tokens": 0, "total_tokens": 0, "answer_words": 0, "wrapper_shapes": defaultdict(int)}
        )
        for record in latest(HERE / f"candidate-manifest-{lane}-v1.jsonl").values():
            if record.get("status") != "answered":
                continue
            key = record["cell_key"]
            group = "shared" if key.endswith(":draft") else "control" if ":control:" in key else "treatment"
            item = groups[group]
            item["calls"] += 1
            item["latency_ms"] += float(record.get("latency_ms", 0))
            item["answer_words"] += int(record.get("words", 0))
            item["wrapper_shapes"][record.get("wrapper_shape", "unknown")] += 1
            metrics = record.get("metrics", {})
            for name in ("input_tokens", "output_tokens", "total_tokens"):
                item[name] += int(metrics.get(name, 0) or 0)
        judges = [value for value in latest(HERE / f"judge-manifest-{lane}-v1.jsonl").values() if value.get("status") == "complete"]
        resources[lane] = {
            "candidate": {name: {**value, "latency_ms": round(value["latency_ms"], 3), "wrapper_shapes": dict(value["wrapper_shapes"])} for name, value in groups.items()},
            "judge": {"calls": len(judges), "latency_ms": round(sum(float(value.get("latency_ms", 0)) for value in judges), 3)},
        }
    pooled = {condition: round(sum(cell[condition] for cell in result["cells"]) / len(result["cells"]), 3) for condition in CONDITIONS}
    pooled["isolated_minus_combined"] = round(pooled["isolated_paths"] - pooled["combined_vall"], 3)
    result["pooled"] = pooled
    result["resources"] = resources
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"pooled": pooled, "resources": resources}, indent=2))


if __name__ == "__main__":
    main()
