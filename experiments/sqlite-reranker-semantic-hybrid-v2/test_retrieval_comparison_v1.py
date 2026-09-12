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


def test_candidate_runners_are_evaluator_blind() -> None:
    forbidden = ("qrels", "evaluator", "required_items", "answer_key", "analysis-v1")
    for name in ("run_reranker_v1.py", "run_semantic_v1.py", "build_hybrid_v1.py"):
        text = (HERE / name).read_text(encoding="utf-8").lower()
        assert not any(term in text for term in forbidden)


def test_shared_pool_is_complete_and_unique() -> None:
    common = load("comparison_common_v1.py")
    pool = common.load_pool()
    assert sum(len(cell["candidates"]) for cell in pool["cells"]) == 444
    for cell in pool["cells"]:
        keys = [(item["source_id"], item["start"], item["end"]) for item in cell["candidates"]]
        assert len(keys) == len(set(keys)) == cell["chunks_indexed"]


def test_semantic_runner_forces_local_files_only() -> None:
    text = (HERE / "run_semantic_v1.py").read_text(encoding="utf-8")
    assert "local_files_only=True" in text
    assert "def preflight()" in text


def test_rrf_prefers_agreement_and_has_stable_ties() -> None:
    hybrid = load("build_hybrid_v1.py")
    lexical = [
        {"source_id": "A", "start": 0, "end": 1, "text": "a", "text_sha256": "x"},
        {"source_id": "B", "start": 0, "end": 1, "text": "b", "text_sha256": "y"},
    ]
    semantic = [lexical[1], lexical[0]]
    ranked = hybrid.fuse(lexical, semantic, 60)
    assert [item["source_id"] for item in ranked] == ["A", "B"]
    assert ranked[0]["fusion_score"] == ranked[1]["fusion_score"]


def test_budget_truncates_only_boundary_candidate() -> None:
    analyzer = load("analyze_comparison_v1.py")
    candidates = [
        {"source_id": "A", "start": 0, "end": 6, "text": "abcdef"},
        {"source_id": "A", "start": 6, "end": 12, "text": "ghijkl"},
    ]
    selected = analyzer.budgeted_candidates(candidates, 8)
    assert [(item["start"], item["end"], item["text"]) for item in selected] == [
        (0, 6, "abcdef"), (6, 8, "gh")
    ]


def test_decision_rule_requires_broad_material_gain() -> None:
    analyzer = load("analyze_comparison_v1.py")
    assert analyzer.advances(0.1, [0.1, 0.1, 0.1, 0.0], 1)
    assert not analyzer.advances(0.09, [0.2, 0.2, 0.2, 0.2], 2)
    assert not analyzer.advances(0.2, [0.2, 0.2, -0.1, 0.5], 3)


def test_outputs_when_complete() -> None:
    analyzer = load("analyze_comparison_v1.py")
    path = HERE / "analysis-v1.json"
    if path.exists() and json.loads(path.read_text()).get("status") == "complete":
        assert analyzer.validate_analysis(path) == 16
