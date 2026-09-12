from __future__ import annotations

import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def test_exact_metric_and_transition_recomputation():
    analyzer = load("sol_postrun_analyzer", HERE / "analyze_selection_v1.py")
    saved = json.loads((HERE / "analysis-v1.json").read_text())
    raw = json.loads((HERE / "raw-results-v1.json").read_text())
    qrels = json.loads(analyzer.QRELS.read_text())["questions"]
    by_cell = {(row["question_id"], row["arm"]): row for row in saved["cells"]}
    for raw_cell in raw["cells"]:
        key = raw_cell["question_id"], raw_cell["arm"]
        cell = by_cell[key]
        values = [analyzer.qcoverage(qrel, raw_cell["spans"]) for qrel in qrels[key[0]]]
        assert cell["recall"] == round(sum(value >= 0.8 for value in values) / len(values), 6)
        assert cell["relevant_characters"] == analyzer.relevant_characters(raw_cell["spans"], qrels[key[0]])
        assert [row["coverage"] for row in cell["qrels"]] == [round(value, 6) for value in values]
    for before_arm in ("B0", "A1", "L1"):
        actual = saved["transitions"][f"{before_arm}_to_H1"]
        expected = []
        for qid in analyzer.ORDER:
            before, after = by_cell[(qid, before_arm)], by_cell[(qid, "H1")]
            for left, right in zip(before["qrels"], after["qrels"], strict=True):
                expected.append((qid, left["qrel_id"], analyzer.transition(left["recovered"], right["recovered"])))
        assert [(row["question_id"], row["qrel_id"], row["transition"]) for row in actual] == expected


def test_complete_call_and_event_logging():
    trace = json.loads((HERE / "model-trace-v1.json").read_text())
    events = [json.loads(line) for line in (HERE / "model-events-v1.jsonl").read_text().splitlines()]
    calls = [call for attempt in trace["attempts"] for call in attempt["calls"]]
    assert len(trace["attempts"]) == len(calls) == len(events) == 4
    call_keys = sorted((row["question_id"], row["attempt"], row["raw_output_sha256"]) for row in calls)
    event_keys = sorted((row["question_id"], row["attempt"], row["raw_output_sha256"]) for row in events)
    assert call_keys == event_keys
    assert all(row["packet"]["status"] == "valid_packet" and not row["error"] for row in calls)
