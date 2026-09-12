from __future__ import annotations

import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str):
    path = HERE / name
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_runner_is_candidate_only() -> None:
    text = (HERE / "run_rank_depth_v1.py").read_text(encoding="utf-8").lower()
    forbidden = ("qrels", "evaluator", "required_items", "answer_key", "analysis-v1")
    assert not any(term in text for term in forbidden)


def test_query_and_chunking_match_frozen_plugin() -> None:
    runner = load("run_rank_depth_v1.py")
    assert runner.query_expression("The score, score and enquiries") == (
        '"score" OR "enquiries"'
    )
    text = "a" * 1801
    assert list(runner.chunks(text, 1800)) == [(0, 1800), (1800, 1801)]


def test_interval_coverage_merges_overlap() -> None:
    analyzer = load("analyze_rank_depth_v1.py")
    assert analyzer.interval_coverage([(0, 6), (4, 9)], 2, 10) == 7


def test_miss_classification_is_exhaustive() -> None:
    analyzer = load("analyze_rank_depth_v1.py")
    assert analyzer.miss_class(12, 12, True) == "rankable_late"
    assert analyzer.miss_class(51, None, False) == "beyond_50"
    assert analyzer.miss_class(None, 25, True) == "partial_only"
    assert analyzer.miss_class(None, None, False) == "absent_from_pool"


def test_decision_rule() -> None:
    analyzer = load("analyze_rank_depth_v1.py")
    assert analyzer.decide(10, {"rankable_late": 6}, 3)["recommendation"] == "reranking"
    assert analyzer.decide(
        10, {"absent_from_pool": 4, "partial_only": 2}, 0
    )["recommendation"] == "query_construction"
    assert analyzer.decide(10, {"rankable_late": 4, "beyond_50": 6}, 2)[
        "recommendation"
    ] == "mixed"


def test_frozen_outputs_when_present() -> None:
    runner = load("run_rank_depth_v1.py")
    parity = load("verify_top10_parity_v1.py")
    analyzer = load("analyze_rank_depth_v1.py")
    raw_path = HERE / "raw-results-v1.json"
    parity_path = HERE / "top10-parity-v1.json"
    analysis_path = HERE / "analysis-v1.json"
    if raw_path.exists():
        assert runner.validate_raw(raw_path) == 4
    if parity_path.exists():
        assert parity.validate_parity(parity_path) == 4
    if analysis_path.exists() and json.loads(analysis_path.read_text()).get("status") == "complete":
        assert analyzer.validate_analysis(analysis_path) == 47
