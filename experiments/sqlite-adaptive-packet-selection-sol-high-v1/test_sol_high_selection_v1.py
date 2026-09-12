from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PRIOR = ROOT / "experiments/sqlite-adaptive-packet-selection-v1"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_exact_frozen_inputs_and_prompt_reused():
    expected = {"selection-candidate-inputs-v1.json": "8ed79b69f4ce6457995491cef7b7e5eca211214add78e123f4a29902a33a7129", "resolved-prompts-v1.json": "6517478ebf72cea4f65e68201e335a4e3748c120501155a7508e38df699e562c", "selectable-units-v1.json": "5c5e34954f77bdb2eab0f5afd4a6825082d5735d99f2bcde502b0edeaad6422b", "selection-prompt-v1.md": "8d48707df2ee940355c6c3595acf1412c6608ec9d0a093bda21c8a2ae286e1cf", "selection-schema-v1.json": "d5e17983e503ceeaebbb271af312422cf6024da8cdf15cd710b979ddd12c28e7"}
    assert all(digest(PRIOR / name) == value for name, value in expected.items())
    resolved = json.loads((PRIOR / "resolved-prompts-v1.json").read_text())
    for row in resolved["prompts"]:
        value = hashlib.sha256(json.dumps(row["messages"], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        assert value == row["resolved_prompt_sha256"]


def test_model_identity_separation_and_no_luna_selection_exposure():
    runner = (HERE / "run_selection_v1.py").read_text()
    assert 'ModelChoice("chatgpt", "gpt-5.6-sol", "high")' in runner
    for forbidden in ("qrels-v1.json", "feasibility-analysis-v1.json", "analysis-v1.json"):
        assert forbidden not in runner
    assert 'PRIOR / "selected-packets-v1.json"' not in runner


def test_reconstruction_and_validation():
    runner = load("sol_runner", HERE / "run_selection_v1.py")
    item = json.loads((PRIOR / "selection-candidate-inputs-v1.json").read_text())["questions"][0]
    first = item["selectable_units"][0]
    packet = runner.reconstruct([first["unit_id"]], item)
    assert packet["spans"][0]["text"] == first["text"]
    for ids in (["BAD-ID"], [first["unit_id"], first["unit_id"]]):
        try:
            runner.reconstruct(ids, item)
            assert False
        except runner.SelectionValidationError:
            pass
    ids, total = [], 0
    for unit in item["selectable_units"]:
        ids.append(unit["unit_id"]); total += unit["characters"]
        if total > 8000: break
    try:
        runner.reconstruct(ids, item); assert False
    except runner.SelectionValidationError:
        pass


def test_complete_calls_and_metrics_when_outputs_exist():
    paths = [HERE / name for name in ("selected-packets-v1.json", "model-trace-v1.json", "model-events-v1.jsonl")]
    if not any(path.exists() for path in paths): return
    assert all(path.exists() for path in paths)
    trace = json.loads(paths[1].read_text())
    calls = [call for attempt in trace["attempts"] for call in attempt["calls"]]
    events = [json.loads(line) for line in paths[2].read_text().splitlines()]
    assert len(calls) == len(events) >= 4
    assert all((c["provider"], c["model"], c["effort"]) == ("chatgpt", "gpt-5.6-sol", "high") for c in calls)
    if not (HERE / "analysis-v1.json").exists(): return
    analysis = json.loads((HERE / "analysis-v1.json").read_text())
    assert analysis["cell_count"] == 16 and analysis["qrel_cell_evaluations"] == 188
    assert all(len(rows) == 47 for rows in analysis["transitions"].values())
    assert json.loads((HERE / "qrel-review-v1.json").read_text())["row_count"] == 188
