from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PRIOR = ROOT / "experiments/sqlite-adaptive-multi-query-v1"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_exact_stored_artifact_reuse():
    expected = {
        "candidate-inputs-v1.json": "8b3837f997c95805a05f3a436a215f5c4b57140923d62595959ba8f8a4252447",
        "model-trace-v1.json": "6a16f35202f84a7c111c3cf3ddf4884e23b9033f494a63156333ef60db088c91",
        "raw-results-v1.json": "2e2a3c9762edce508e3b143df1a3fa1179357be91b8e006adaffd55b261d368e",
        "submitted-packets-v1.json": "6cf626c35962faf2b4e54587484d54066ef342daea0f24eff9f227ecb9c905cd",
        "analysis-v1.json": "06c9d8226f5f2f65fd8a449183eddaae48102a7628f29b4617b2f458c91ef3e8",
    }
    assert all(digest(PRIOR / name) == value for name, value in expected.items())


def test_builder_has_no_private_evaluator_access():
    text = (HERE / "build_selectable_units_v1.py").read_text()
    assert "qrels-v1.json" not in text
    assert "/private/" not in text
    assert "PRIOR_ANALYSIS" not in text


def test_selectable_units_are_exact_nonoverlapping_and_qrel_blind():
    data = json.loads((HERE / "selectable-units-v1.json").read_text())
    assert digest(HERE / "selectable-units-v1.json") == "5c5e34954f77bdb2eab0f5afd4a6825082d5735d99f2bcde502b0edeaad6422b"
    builder = load_module("packet_unit_builder", HERE / "build_selectable_units_v1.py")
    sources, _ = builder.load_sources()
    for question in data["questions"]:
        seen = set()
        by_source = {}
        for unit in question["units"]:
            assert unit["unit_id"] not in seen
            seen.add(unit["unit_id"])
            exact = sources[unit["source_id"]][unit["start"]:unit["end"]]
            assert exact == unit["text"]
            assert builder.sha256_text(exact) == unit["text_sha256"]
            assert set(unit["origin_kinds"]) <= {"stored_b0_packet", "adaptive_bm25_result", "accepted_adaptive_read"}
            by_source.setdefault(unit["source_id"], []).append(unit)
        for units in by_source.values():
            units.sort(key=lambda row: row["start"])
            assert all(left["end"] <= right["start"] for left, right in zip(units, units[1:]))


def test_stored_adaptive_packet_is_reconstructable_from_units():
    units_data = json.loads((HERE / "selectable-units-v1.json").read_text())
    raw = json.loads((PRIOR / "raw-results-v1.json").read_text())
    units_by_qid = {row["question_id"]: row["units"] for row in units_data["questions"]}
    for cell in raw["cells"]:
        if cell["arm"] != "A1":
            continue
        units = units_by_qid[cell["question_id"]]
        for span in cell["spans"]:
            covered = sum(
                max(0, min(span["end"], unit["end"]) - max(span["start"], unit["start"]))
                for unit in units if unit["source_id"] == span["source_id"]
            )
            assert covered == span["end"] - span["start"]


def test_feasibility_exact_recomputation_when_output_exists():
    path = HERE / "feasibility-analysis-v1.json"
    if not path.exists():
        return
    analyzer = load_module("packet_feasibility", HERE / "analyze_feasibility_v1.py")
    saved = json.loads(path.read_text())
    units = {row["question_id"]: row["units"] for row in json.loads((HERE / "selectable-units-v1.json").read_text())["questions"]}
    qrels = json.loads(analyzer.QRELS.read_text())["questions"]
    for row in saved["questions"]:
        qid = row["question_id"]
        best = analyzer.exact_search(units[qid], qrels[qid])
        required = set(row["required_qrel_ids"])
        adequate = analyzer.exact_search(units[qid], qrels[qid], required)
        assert best == row["best_possible_packet"]
        assert adequate == row["adequate_packet"]
        assert adequate and sum(next(unit["characters"] for unit in units[qid] if unit["unit_id"] == uid) for uid in adequate["unit_ids"]) <= 8000


def test_candidate_evaluator_separation_and_no_retrieval_execution():
    for name in ("prepare_selection_inputs_v1.py", "run_selection_v1.py", "selection-prompt-v1.md"):
        text = (HERE / name).read_text()
        assert "qrels-v1.json" not in text
        assert "/private/" not in text
        assert "feasibility-analysis-v1.json" not in text
    runner = (HERE / "run_selection_v1.py").read_text()
    assert "search_sources" not in runner
    assert "read_source" not in runner
    assert "sqlite" not in runner.lower()


def test_prompt_schema_schedule_and_resolved_prompts():
    prompt = (HERE / "selection-prompt-v1.md").read_text()
    schema = json.loads((HERE / "selection-schema-v1.json").read_text())
    schedule = json.loads((HERE / "schedule-v1.json").read_text())
    resolved = json.loads((HERE / "resolved-prompts-v1.json").read_text())
    assert prompt.startswith("Create the most complete source packet")
    assert schema["required"] == ["unit_ids"] and schema["additionalProperties"] is False
    assert schedule["calls_per_primary_session"] == 1 and schedule["retrieval_calls"] == 0
    assert len(resolved["prompts"]) == 4
    for row in resolved["prompts"]:
        messages = row["messages"]
        exact = hashlib.sha256(json.dumps(messages, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        assert exact == row["resolved_prompt_sha256"]
        assert messages[0]["content"] == prompt.strip()


def test_packet_reconstruction_invalid_ids_duplicates_and_budget():
    runner = load_module("packet_selection_runner", HERE / "run_selection_v1.py")
    data = json.loads((HERE / "selection-candidate-inputs-v1.json").read_text())
    item = data["questions"][0]
    first = item["selectable_units"][0]
    packet = runner.reconstruct([first["unit_id"]], item)
    assert packet["packet_characters"] == first["characters"]
    assert packet["spans"][0]["text"] == first["text"]
    try:
        runner.reconstruct(["FABRICATED-ID"], item)
        assert False, "fabricated ID accepted"
    except runner.SelectionValidationError:
        pass
    try:
        runner.reconstruct([first["unit_id"], first["unit_id"]], item)
        assert False, "duplicate ID accepted"
    except runner.SelectionValidationError:
        pass
    ids = []
    total = 0
    for unit in item["selectable_units"]:
        ids.append(unit["unit_id"])
        total += unit["characters"]
        if total > 8000:
            break
    try:
        runner.reconstruct(ids, item)
        assert False, "over-budget packet accepted"
    except runner.SelectionValidationError:
        pass


def test_complete_model_call_logging_when_outputs_exist():
    packets_path = HERE / "selected-packets-v1.json"
    trace_path = HERE / "model-trace-v1.json"
    events_path = HERE / "model-events-v1.jsonl"
    if not any(path.exists() for path in (packets_path, trace_path, events_path)):
        return
    assert all(path.exists() for path in (packets_path, trace_path, events_path))
    packets = json.loads(packets_path.read_text())
    trace = json.loads(trace_path.read_text())
    events = [json.loads(line) for line in events_path.read_text().splitlines()]
    calls = [call for attempt in trace["attempts"] for call in attempt["calls"]]
    assert len(packets["sessions"]) == 4
    assert len(events) == len(calls) == sum(attempt["model_calls"] for attempt in trace["attempts"])
    assert all(call["provider"] == "chatgpt" and call["model"] == "gpt-5.6-luna" and call["effort"] == "medium" for call in calls)
    event_keys = sorted((event["question_id"], event["attempt"], event["raw_output_sha256"]) for event in events)
    call_keys = sorted((call["question_id"], call["attempt"], call["raw_output_sha256"]) for call in calls)
    assert event_keys == call_keys


def test_metrics_and_transitions_recompute_when_analysis_exists():
    path = HERE / "analysis-v1.json"
    if not path.exists():
        return
    analyzer = load_module("packet_selection_analyzer", HERE / "analyze_selection_v1.py")
    saved = json.loads(path.read_text())
    raw = json.loads((HERE / "raw-results-v1.json").read_text())
    qrels = json.loads(analyzer.QRELS.read_text())["questions"]
    by_cell = {(cell["question_id"], cell["arm"]): cell for cell in saved["cells"]}
    for raw_cell in raw["cells"]:
        key = (raw_cell["question_id"], raw_cell["arm"])
        cell = by_cell[key]
        values = [analyzer.qcoverage(qrel, raw_cell["spans"]) for qrel in qrels[key[0]]]
        relevant = analyzer.relevant_characters(raw_cell["spans"], qrels[key[0]])
        assert cell["recall"] == round(sum(value >= 0.8 for value in values) / len(values), 6)
        assert cell["relevant_characters"] == relevant
        for qrel, detail, value in zip(qrels[key[0]], cell["qrels"], values, strict=True):
            assert detail["qrel_id"] == qrel["id"]
            assert detail["coverage"] == round(value, 6)
            assert detail["recovered"] == (value >= 0.8)
    for before_arm, label in (("B0", "B0_to_S1"), ("A1", "A1_to_S1")):
        expected = []
        for qid in analyzer.ORDER:
            before = by_cell[(qid, before_arm)]
            after = by_cell[(qid, "S1")]
            for left, right in zip(before["qrels"], after["qrels"], strict=True):
                expected.append((qid, left["qrel_id"], analyzer.transition(left["recovered"], right["recovered"])))
        actual = [(row["question_id"], row["qrel_id"], row["transition"]) for row in saved["transitions"][label]]
        assert actual == expected and len(actual) == 47
    review = json.loads((HERE / "qrel-review-v1.json").read_text())
    assert review["row_count"] == 141 and len(review["rows"]) == 141
