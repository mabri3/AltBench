#!/usr/bin/env python3
from __future__ import annotations

import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

HERE = Path(__file__).resolve().parent
MODEL = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
WEIGHTS = {"legal_accuracy": .30, "material_issue_coverage": .25, "practical_usefulness_actionability": .20, "source_support_traceability": .15, "communication_quality": .10}


def judge_input(cell: dict, condition: str) -> str:
    candidates = "\n\n".join(f"{label}:\n{cell['labels'][label]['answer']}" for label in ("Candidate A", "Candidate B"))
    memo = ""
    if condition == "luna_memo":
        memo = f"""\n\nSUPPLEMENTAL LUNA REVIEW MEMO — NOT AUTHORITY
A separate reviewer selected {cell['luna_selected_label']} and gave this reasoning:
{cell['luna_reasoning']}

The memo is an experimental input, not legal authority or a score. Independently verify it against the authority, fixed facts, required items, and critical guard. Do not defer to it."""
    return f"{cell['judge_prefix']}\nCANDIDATES\n{candidates}{memo}\n\nReturn the requested JSON object only."


def run_one(cell: dict, condition: str, schema: dict) -> dict:
    path = HERE / "run-v1" / cell["cell_id"].replace(":", "__") / condition / "attempt-1"
    path.mkdir(parents=True, exist_ok=False)
    user = judge_input(cell, condition)
    messages = [{"role": "system", "content": "Follow the supplied isolated legal-work judge instructions exactly."}, {"role": "user", "content": user}]
    (path / "messages.json").write_text(json.dumps(messages, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    started = time.monotonic(); response = build_model_client(ModelChoice(**MODEL)).call(messages, schema=schema)
    raw = response.text or ""; (path / "raw-output.txt").write_text(raw, encoding="utf-8")
    value = json.loads(raw)
    if value.get("preference") not in ("Candidate A", "Candidate B", "tie") or set(value.get("ranking", [])) != {"Candidate A", "Candidate B"}:
        raise RuntimeError(f"invalid judgment output for {cell['cell_id']}:{condition}")
    profiles = {}
    for label in ("Candidate A", "Candidate B"):
        profile = value["candidates"][label]
        issues = profile.get("required_issues", [])
        if [item.get("index") for item in issues] != list(range(1, 9)):
            raise RuntimeError(f"invalid required items for {cell['cell_id']}:{condition}:{label}")
        dimensions = {name: float(profile["dimensions"][name]["score"]) for name in WEIGHTS}
        profiles[label] = {"aggregate": round(sum(dimensions[name] * weight for name, weight in WEIGHTS.items()), 3), "dimensions": dimensions, "required_issues": issues, "material_findings": profile["material_findings"]}
    return {"cell_id": cell["cell_id"], "group": cell["group"], "condition": condition, "status": "complete", "preference": value["preference"], "ranking": value["ranking"], "profiles": profiles, "comparison": value["comparison"], "luna_selected_label": cell["luna_selected_label"], "luna_agreement": value["preference"] == cell["luna_selected_label"], "latency_ms": round((time.monotonic() - started) * 1000, 3), "metrics": dict(response.metrics), "diagnostics": list(response.diagnostics)}


def main() -> None:
    cells = json.loads((HERE / "schedule-v1.json").read_text(encoding="utf-8"))["cells"]
    root = HERE / "run-v1"
    if (HERE / "judge-results-v1.json").exists() or (root.exists() and any(root.iterdir())): raise RuntimeError("run output already exists")
    schema = json.loads((HERE / "judge-schema-v1.json").read_text(encoding="utf-8")); load_playmaker_provider_env()
    work = [(cell, condition) for cell in cells for condition in cell["condition_order"]]
    results, errors = [], []
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(run_one, cell, condition, schema): (cell["cell_id"], condition) for cell, condition in work}
        for future in as_completed(futures):
            cell_id, condition = futures[future]
            try: results.append(future.result())
            except Exception as exc: errors.append({"cell_id": cell_id, "condition": condition, "error": repr(exc)})
    results.sort(key=lambda row: (row["cell_id"], row["condition"]))
    (HERE / "judge-results-v1.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HERE / "run-errors-v1.json").write_text(json.dumps(errors, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"complete": len(results), "errors": errors}, indent=2))
    if errors or len(results) != len(work): raise SystemExit(1)


if __name__ == "__main__": main()
