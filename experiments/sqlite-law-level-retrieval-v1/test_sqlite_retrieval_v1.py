from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = Path(__file__).resolve().parent


def read_json(name: str) -> object:
    return json.loads((EXPERIMENT / name).read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_exact_question_copies_source_hashes_and_source_ids() -> None:
    historical = json.loads(
        (ROOT / "experiments/jit-luna-four-question-full-clean-context-v1/freeze-manifest-v1.json").read_text(encoding="utf-8")
    )
    questions = read_json("questions-v1.json")
    assert list(questions) == ["W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01"]
    assert all(questions[qid] == historical["questions"][qid] for qid in questions)

    source_record = read_json("sources-v1.json")
    sources = source_record["sources"]
    assert [source["id"] for source in sources] == [f"FULL{i:02d}" for i in range(1, 14)]
    assert [source["path"] for source in sources] == [source["path"] for source in historical["full_clean_sources"]]
    assert [source["sha256"] for source in sources] == [source["sha256"] for source in historical["full_clean_sources"]]
    assert [source["law"] for source in sources] == ["reg_b"] * 4 + ["fcra"] * 4 + ["reg_v"] * 5
    assert all(sha256(ROOT / source["path"]) == source["sha256"] for source in sources)


def test_private_qrels_are_exact_source_spans_and_fixed_plugin_chunks() -> None:
    qrels = read_json("private/qrels-v1.json")
    builder = load_module("sqlite_qrel_builder", EXPERIMENT / "build_qrels_v1.py")
    assert qrels == builder.build()
    sources = {item["id"]: item for item in read_json("sources-v1.json")["sources"]}
    seen: set[str] = set()
    for question_id, items in qrels["questions"].items():
        assert items, question_id
        for item in items:
            assert item["id"] not in seen
            seen.add(item["id"])
            text = (ROOT / sources[item["source_id"]]["path"]).read_text(encoding="utf-8")
            assert item["text"] == text[item["start"] : item["end"]]
            assert item["sha256"] == hashlib.sha256(item["text"].encode("utf-8")).hexdigest()
            expected_chunks = [
                {"start": start, "end": end}
                for start, end in builder.chunks(text)
                if max(item["start"], start) < min(item["end"], end)
            ]
            assert item["plugin_chunks"] == expected_chunks


def test_s0_and_s1_share_plugin_settings_and_differ_only_in_source_subset() -> None:
    runner = load_module("sqlite_runner", EXPERIMENT / "run_retrieval_v1.py")
    routes = read_json("routes-v1.json")
    sources = read_json("sources-v1.json")["sources"]
    assert runner.PLUGIN_SETTINGS == {"max_results": 10, "max_chunk_chars": 1800}
    assert runner.PLUGIN_REFERENCE == "plugin:sqlite-law-retrieval"
    all_ids = [source["id"] for source in sources]
    laws = {source["id"]: source["law"] for source in sources}
    for question_id, allowed_laws in routes.items():
        selected = [source_id for source_id in all_ids if laws[source_id] in set(allowed_laws)]
        assert selected
        assert set(selected).issubset(all_ids)
        if question_id != "W1C-COUNTEROFFER":
            assert selected != all_ids


def test_sqlite_scored_path_uses_real_host_contract_not_plugin_import() -> None:
    source = (EXPERIMENT / "run_retrieval_v1.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    called = {
        node.func.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    assert {"PluginCatalog", "resolve_plugins", "retrieval_candidates"}.issubset(called)
    assert "sqlite-law-retrieval/src" not in source
    assert "import plugin" not in source


def test_host_candidate_provenance_and_repeat_order_are_exact() -> None:
    from altbench.contracts import SourceRecord
    from altbench.plugins import PluginCatalog, resolve_plugins, retrieval_candidates

    text = "Adverse action notice content.\n\nSpecific principal reasons are required."
    record = SourceRecord(
        id="TEST",
        kind="local_text",
        name="test.txt",
        origin="local:test.txt",
        final_url=None,
        text=text,
        sha256=hashlib.sha256(text.encode("utf-8")).hexdigest(),
        loaded_at="2026-08-24T00:00:00Z",
    )
    resolved = resolve_plugins(
        PluginCatalog(ROOT / "plugins"),
        stage_refs=(),
        source_refs=(),
        transport_refs=(),
        retriever_refs=("plugin:sqlite-law-retrieval",),
        reranker_ref=None,
        configured_settings={"sqlite-law-retrieval": {"max_results": 10, "max_chunk_chars": 1800}},
    )
    command = resolved.retrievers[0]
    first = retrieval_candidates(command, "adverse action notice reasons", [record])
    second = retrieval_candidates(command, "adverse action notice reasons", [record])
    assert first == second
    assert first
    assert all(candidate.text == text[candidate.start : candidate.end] for candidate in first)


def test_schedule_is_exactly_four_questions_by_three_arms() -> None:
    schedule = read_json("schedule-v1.json")
    cells = [
        (question, arm)
        for question in schedule["question_order"]
        for arm in schedule["arms"]
    ]
    assert len(cells) == len(set(cells)) == schedule["expected_result_sets"] == 12


def test_plugin_and_runner_cannot_access_evaluator_material() -> None:
    for path in (
        ROOT / "plugins/sqlite-law-retrieval/src/plugin.py",
        EXPERIMENT / "run_retrieval_v1.py",
    ):
        source = path.read_text(encoding="utf-8").lower()
        for forbidden in ("private/", "qrel", "required_items", "critical_guards", "packets/oracle", "prior answer"):
            assert forbidden not in source


def test_no_model_or_network_call_exists() -> None:
    paths = [
        ROOT / "plugins/sqlite-law-retrieval/src/plugin.py",
        EXPERIMENT / "run_retrieval_v1.py",
    ]
    source = "\n".join(path.read_text(encoding="utf-8").lower() for path in paths)
    for forbidden in ("httpx", "requests", "urllib", "socket", "modelprovider", ".structured(", "chatgpt", "antigravity"):
        assert forbidden not in source


def test_frozen_plugin_version_hashes_paths_and_expected_outputs() -> None:
    freeze = read_json("freeze-manifest-v1.json")
    assert freeze["status"] == "frozen; not run"
    assert freeze["plugin"]["id"] == "sqlite-law-retrieval"
    assert freeze["plugin"]["version"] == "0.1.0"
    assert freeze["plugin"]["settings"] == {"max_results": 10, "max_chunk_chars": 1800}
    for relative, expected in freeze["frozen_files"].items():
        assert sha256(ROOT / relative) == expected
    assert freeze["expected_result_sets"] == 12
    assert freeze["expected_model_calls"] == 0
    assert freeze["expected_network_calls"] == 0
    assert freeze["outputs"] == [
        "experiments/sqlite-law-level-retrieval-v1/raw-results-v1.json",
        "experiments/sqlite-law-level-retrieval-v1/host-trace-v1.json",
        "experiments/sqlite-law-level-retrieval-v1/analysis-v1.json",
    ]
