from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-law-level-retrieval-v1"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_inherited_inputs_and_routes_are_exact() -> None:
    freeze = read_json(EXPERIMENT / "freeze-manifest-v1.json")
    for relative, expected in freeze["inherited_inputs"].items():
        assert sha256(ROOT / relative) == expected
    routes = read_json(PRIOR / "routes-v1.json")
    assert routes == {
        "RB-02": ["reg_b"],
        "FCRA-AN-01": ["fcra"],
        "W1C-DENIAL": ["reg_b", "fcra"],
        "W1C-COUNTEROFFER": ["reg_b", "fcra", "reg_v"],
    }


def test_schedule_is_four_questions_by_three_chunk_modes() -> None:
    schedule = read_json(EXPERIMENT / "schedule-v1.json")
    cells = [
        (question, arm)
        for question in schedule["question_order"]
        for arm in schedule["arms"]
    ]
    assert len(cells) == len(set(cells)) == schedule["expected_result_sets"] == 12
    assert set(schedule["chunk_modes"].values()) == {
        "current_1800",
        "legal_paragraph",
        "legal_subparagraph",
    }


def test_all_modes_preserve_exact_nonseparator_source_text() -> None:
    plugin = load_module(
        "sqlite_legal_chunking_plugin",
        ROOT / "plugins/sqlite-legal-chunking/src/plugin.py",
    )
    source_manifest = read_json(PRIOR / "sources-v1.json")
    for source in source_manifest["sources"]:
        text = (ROOT / source["path"]).read_text(encoding="utf-8")
        for mode in sorted(plugin.CHUNK_MODES):
            chunks = list(plugin._chunks(text, 1_800, mode))
            assert chunks
            assert chunks == sorted(chunks)
            assert all(0 <= start < end <= len(text) for start, end in chunks)
            maximum = 1_801 if mode == "current_1800" else 1_800
            assert all(end - start <= maximum for start, end in chunks)
            assert all(left_end <= right_start for (_, left_end), (right_start, _) in zip(chunks, chunks[1:]))
            covered = [False] * len(text)
            for start, end in chunks:
                for index in range(start, end):
                    assert not covered[index]
                    covered[index] = True
            omitted = "".join(char for index, char in enumerate(text) if not covered[index])
            assert not omitted.strip()


def test_runner_uses_real_host_and_cannot_read_private_qrels() -> None:
    runner = (EXPERIMENT / "run_retrieval_v1.py").read_text(encoding="utf-8")
    called = {
        node.func.id
        for node in ast.walk(ast.parse(runner))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    assert {"PluginCatalog", "resolve_plugins", "retrieval_candidates"}.issubset(called)
    for forbidden in ("private/", "qrel", "required_items", "critical_guards", "packets/oracle"):
        assert forbidden not in runner.lower()


def test_plugin_has_no_evaluator_model_or_network_access() -> None:
    paths = [
        ROOT / "plugins/sqlite-legal-chunking/src/plugin.py",
        EXPERIMENT / "run_retrieval_v1.py",
    ]
    source = "\n".join(path.read_text(encoding="utf-8").lower() for path in paths)
    for forbidden in (
        "httpx",
        "requests",
        "urllib",
        "socket",
        "modelprovider",
        ".structured(",
        "chatgpt",
        "antigravity",
        "private/qrels",
    ):
        assert forbidden not in source


def test_control_parity_artifact_passes() -> None:
    parity = read_json(EXPERIMENT / "preflight-control-parity-v2.json")
    assert parity["status"] == "pass"
    assert parity["plugin_processes"] == 4
    assert len(parity["rows"]) == 4
    assert all(row["exact_match"] for row in parity["rows"])


def test_frozen_files_and_expected_counts() -> None:
    freeze = read_json(EXPERIMENT / "freeze-manifest-v1.json")
    assert freeze["status"] == "frozen; not run"
    assert freeze["expected_result_sets"] == 12
    assert freeze["expected_plugin_processes"] == 16
    assert freeze["expected_model_calls"] == 0
    assert freeze["expected_network_calls"] == 0
    for relative, expected in freeze["frozen_files"].items():
        assert sha256(ROOT / relative) == expected
