from __future__ import annotations

import ast
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load_common():
    spec = importlib.util.spec_from_file_location("candidate_common_v1", HERE / "candidate_common_v1.py")
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def test_queries_are_frozen_and_bounded():
    data = json.loads((HERE / "queries-v1.json").read_text())
    assert data["status"] == "frozen"
    assert data["private_evaluator_material_opened_before_freeze"] is False
    for row in data["queries"]:
        assert row["review"] == "pass"
        assert len(row["q1"].split()) == row["q1_word_count"] <= 45
        assert row["q1"].strip().endswith(".") and row["q1"].count(".") == 1
        assert "§" not in row["q1"] and "C.F.R." not in row["q1"]


def test_exact_controls_and_candidate_provenance():
    pool, r0, s0 = load_common().load_controls()
    assert sum(len(cell["candidates"]) for cell in pool["cells"]) == 444
    assert [cell["input_candidates"] for cell in r0["cells"]] == [128, 128, 57, 79]
    assert sum(len(cell["candidates"]) for cell in s0["cells"]) == 444


def test_candidate_programs_have_no_evaluator_input():
    forbidden = {"qrels-v1.json", "evaluator-package", "oracle-answer", "required-items-v1.json",
                 "legal-answer", "judge-output"}
    for path in [HERE / "candidate_common_v1.py", HERE / "run_bm25_q1_v1.py",
                 HERE / "run_reranker_q1_v1.py", HERE / "run_semantic_q1_v1.py"]:
        text = path.read_text().lower()
        assert not any(term in text for term in forbidden)
        ast.parse(text)


def test_offline_only_and_no_call_contract():
    semantic = (HERE / "run_semantic_q1_v1.py").read_text()
    reranker = (HERE / "run_reranker_q1_v1.py").read_text()
    assert "local_files_only=True" in semantic
    assert "OnnxCrossEncoder()" in reranker
    for path in HERE.glob("run_*_q1_v1.py"):
        text = path.read_text().lower()
        assert "requests" not in text and "http" not in text and "provider" not in text


def test_schedule_has_all_24_cells_and_no_hybrid():
    schedule = json.loads((HERE / "schedule-v1.json").read_text())
    assert len(schedule["question_order"]) * len(schedule["arms"]) == schedule["planned_cells"] == 24
    assert schedule["hybrid_included"] is False
    assert [arm["id"] for arm in schedule["arms"]] == ["B0", "B1", "R0", "R1", "S0", "S1"]


def test_output_paths_are_frozen_after_run():
    for name in ["bm25-q1-output-v1.json", "reranker-q1-output-v1.json", "semantic-q1-output-v1.json"]:
        data = json.loads((HERE / name).read_text())
        assert data["status"] == "candidate output frozen"


def test_all_metrics_and_transitions_recompute_exactly():
    spec = importlib.util.spec_from_file_location("analyze_query_v1", HERE / "analyze_query_v1.py")
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    saved = json.loads((HERE / "analysis-v1.json").read_text())
    raw = module.read(module.RAW)
    qrels = module.read(module.QRELS)["questions"]
    full = module.full_rankings()
    recomputed = [module.metrics(cell, qrels[cell["question_id"]],
                  full[(cell["question_id"], cell["arm"])]) for cell in raw["cells"]]
    assert recomputed == saved["cells"]
    assert saved["cell_count"] == 24 and saved["qrel_cell_evaluations"] == 282
    review = json.loads((HERE / "qrel-review-v1.json").read_text())
    assert review["row_count"] == 282
    for contrast in saved["contrasts"].values():
        gains = sum((row["gained_qrels"] for row in contrast["paired"]), [])
        losses = sum((row["lost_qrels"] for row in contrast["paired"]), [])
        assert gains == contrast["gained_qrels"] and losses == contrast["lost_qrels"]
