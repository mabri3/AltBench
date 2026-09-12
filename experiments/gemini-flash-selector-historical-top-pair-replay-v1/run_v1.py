#!/usr/bin/env python3
from __future__ import annotations

import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
UPSTREAM = ROOT / "experiments/luna-selector-historical-top-pair-replay-v1"
MODEL = {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"}


def run_one(row: dict[str, Any], system: str, schema: dict[str, Any]) -> dict[str, Any]:
    attempt = HERE / "run-v1" / row["cell_id"].replace(":", "__") / "attempt-1"
    attempt.mkdir(parents=True, exist_ok=False)
    candidates = []
    for label in ("Candidate A", "Candidate B"):
        text = (ROOT / row["labels"][label]["answer_path"]).read_text(encoding="utf-8").strip()
        candidates.append(f"{label}\n{text}")
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": f"{row['authority_and_question']}\n\n" + "\n\n".join(candidates)},
    ]
    (attempt / "messages.json").write_text(json.dumps(messages, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    started = time.monotonic()
    response = build_model_client(ModelChoice(**MODEL)).call(messages, schema=schema)
    raw = response.text or ""
    (attempt / "raw-output.txt").write_text(raw, encoding="utf-8")
    value = json.loads(raw)
    label = value.get("selected_label")
    if label not in row["labels"] or not isinstance(value.get("reasoning"), str) or len(value["reasoning"].strip()) < 20:
        raise RuntimeError(f"invalid selector output for {row['cell_id']}: {value}")
    selected = row["labels"][label]["configuration"]
    return {
        "cell_id": row["cell_id"], "status": "complete", "selected_label": label,
        "selected_configuration": selected, "historical_winner": row["historical_winner"],
        "historical_challenger": row["historical_challenger"], "correct": selected == row["historical_winner"],
        "reasoning": value["reasoning"].strip(), "latency_ms": round((time.monotonic() - started) * 1000, 3),
        "metrics": dict(response.metrics), "diagnostics": list(response.diagnostics),
    }


def main() -> None:
    schedule = json.loads((UPSTREAM / "schedule-v1.json").read_text(encoding="utf-8"))["cells"]
    output_root = HERE / "run-v1"
    if (HERE / "selector-results-v1.json").exists() or (output_root.exists() and any(output_root.iterdir())):
        raise RuntimeError("output path already contains a run")
    system = (HERE / "selector-prompt-v1.md").read_text(encoding="utf-8").strip()
    schema = json.loads((HERE / "selector-schema-v1.json").read_text(encoding="utf-8"))
    load_playmaker_provider_env()
    results: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(run_one, row, system, schema): row["cell_id"] for row in schedule}
        for future in as_completed(futures):
            cell_id = futures[future]
            try:
                results.append(future.result())
            except Exception as exc:
                errors.append({"cell_id": cell_id, "error": repr(exc)})
    results.sort(key=lambda row: row["cell_id"])
    (HERE / "selector-results-v1.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HERE / "run-errors-v1.json").write_text(json.dumps(errors, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"complete": len(results), "errors": errors, "correct": sum(row["correct"] for row in results)}, indent=2))
    if errors or len(results) != len(schedule):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
