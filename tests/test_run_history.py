from __future__ import annotations

import csv
import hashlib
import io
import json
from pathlib import Path

import pytest

from altbench.history import CSV_COLUMNS, RunHistoryStore


DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)


def _snapshot(run_id: str, *, question: str = "Question", changed: str | None = None) -> dict:
    value = {
        "run_id": run_id,
        "question": question,
        "model": {"provider": "fixture", "model": "weak", "effort": "minimal"},
        "prompts": {name: {"sha256": f"{name}-hash"} for name in ("core", "analyze", "research", "judge")},
        "harness": {"sha256": "harness-hash", "text": "secret harness"},
        "research": {"search_transports": [], "selection": "first_fetchable"},
        "stage_notes": {"carry": True},
        "sources": [{"kind": "url", "name": "Reg B", "origin": "https://example.test",
                     "final_url": "https://example.test/final", "sha256": "source-hash",
                     "text": "secret source text"}],
        "plugins": [{"id": "fixture", "settings": {"limit": 3}, "files": {"main.py": "plugin-hash"}}],
        "app_revision": {"git_commit": None, "worktree_dirty": None},
    }
    if changed == "model":
        value["model"]["model"] = "other"
    elif changed == "harness":
        value["harness"]["sha256"] = "other"
    elif changed == "prompt":
        value["prompts"]["core"]["sha256"] = "other"
    elif changed == "source":
        value["sources"][0]["sha256"] = "other"
    elif changed == "plugin":
        value["plugins"][0]["files"]["main.py"] = "other"
    return value


def _profile(score: float, commentary: str = "Clear rationale") -> dict:
    return {name: {"score": score, "rationale": commentary} for name in DIMENSIONS}


def _write_run(
    runs: Path,
    run_id: str,
    *,
    raw: float = 80,
    staged: float = 90,
    turns: tuple[int, ...] = (0,),
    snapshot: dict | None = None,
    malformed_line: bool = False,
) -> Path:
    run_dir = runs / run_id
    run_dir.mkdir(parents=True)
    (run_dir / "starting-snapshot.json").write_text(
        json.dumps(snapshot or _snapshot(run_id)), encoding="utf-8"
    )
    events = [
        {"type": "run_requested", "timestamp": "2026-08-14T10:00:00+00:00"},
        {"type": "run_started", "timestamp": "2026-08-14T10:00:01+00:00",
         "stages": ["analyze", "research", "answer"],
         "memory": {"strategy": "lexical_tools"}},
    ]
    for turn in turns:
        events.extend([
            {"type": "turn_started", "turn": turn, "timestamp": f"2026-08-14T10:0{turn}:02+00:00"},
            {"type": "answer", "turn": turn, "arm": "raw", "text": "secret answer",
             "timestamp": f"2026-08-14T10:0{turn}:03+00:00"},
            {"type": "arm_finished", "turn": turn, "arm": "raw", "status": "answered",
             "timestamp": f"2026-08-14T10:0{turn}:04+00:00"},
            {"type": "arm_finished", "turn": turn, "arm": "staged", "status": "answered",
             "timestamp": f"2026-08-14T10:0{turn}:05+00:00"},
            {"type": "turn_finished", "turn": turn, "raw_status": "answered",
             "staged_status": "answered", "timestamp": f"2026-08-14T10:0{turn}:06+00:00"},
            {"type": "evaluation_finished", "turn": turn, "aggregates": {"raw": raw, "staged": staged},
             "profiles": {"raw": _profile(raw), "staged": _profile(staged)},
             "comparison": "event fallback", "timestamp": f"2026-08-14T10:0{turn}:07+00:00"},
            {"type": "evaluation_resource_delta", "turn": turn,
             "resources": {"raw": {"calls": 1, "latency_ms": 10, "tokens": 20, "cost": 0.1},
                           "staged": {"calls": 3, "latency_ms": 30, "tokens": 60, "cost": 0.3}},
             "timestamp": f"2026-08-14T10:0{turn}:08+00:00"},
        ])
        revealed = {
            "status": "complete", "profiles": {"raw": _profile(raw), "staged": _profile(staged)},
            "aggregates": {"raw": raw, "staged": staged},
            "findings": {"raw": ["raw finding"], "staged": ["staged finding"]},
            "comparison": "Candidate B, with a newline\nis stronger.",
            "mapping": {"candidate_a": "raw", "candidate_b": "staged"},
        }
        (run_dir / f"judgment-turn-{turn}.json").write_text(
            json.dumps({"judge": {"secret": "judge input"}, "revealed": revealed}), encoding="utf-8"
        )
    lines = [json.dumps(event) for event in events]
    if malformed_line:
        lines.insert(2, "not json")
    (run_dir / "events.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return run_dir


def _store(tmp_path: Path) -> RunHistoryStore:
    return RunHistoryStore(tmp_path / "runs", tmp_path / "run-history.json", tmp_path)


def test_turns_grouping_averages_and_exact_timestamp_precedence(tmp_path: Path) -> None:
    runs = tmp_path / "runs"
    ids = [f"{number:032x}" for number in (1, 2, 3)]
    _write_run(runs, ids[0], raw=90.95, staged=93.15, turns=(0, 1))
    _write_run(runs, ids[1], raw=91.4, staged=92.8)
    _write_run(runs, ids[2], raw=91.9, staged=92.65)

    history = _store(tmp_path).read()
    assert len(history["observations"]) == 4
    assert {item["turn"] for item in history["observations"] if item["run_id"] == ids[0]} == {0, 1}
    group = history["groups"][0]
    assert group["included_trials"] == 4
    assert group["raw_average"] == 91.3
    assert group["staged_average"] == 92.94
    assert group["score_difference"] == 1.64
    assert group["question"] == "Question"
    assert group["model"] == {"provider": "fixture", "model": "weak", "effort": "minimal"}
    turn = next(item for item in history["observations"] if item["key"] == f"{ids[0]}:0")
    assert turn["run_started_at"] == "2026-08-14T10:00:00+00:00"
    assert turn["turn_started_at"] == "2026-08-14T10:00:02+00:00"
    assert turn["response_completed_at"] == "2026-08-14T10:00:06+00:00"
    assert turn["evaluated_at"] == "2026-08-14T10:00:07+00:00"


@pytest.mark.parametrize("changed", ["model", "harness", "prompt", "source", "plugin"])
def test_setup_id_changes_for_each_configured_condition(tmp_path: Path, changed: str) -> None:
    runs = tmp_path / "runs"
    first = "1" * 32
    second = "2" * 32
    _write_run(runs, first)
    _write_run(runs, second, snapshot=_snapshot(second, changed=changed))
    observations = _store(tmp_path).read()["observations"]
    assert observations[0]["setup_id"] != observations[1]["setup_id"]


def test_annotations_change_groups_csv_and_never_change_run_artifacts(tmp_path: Path) -> None:
    runs = tmp_path / "runs"
    first, second = "1" * 32, "2" * 32
    first_dir = _write_run(runs, first, raw=10, staged=20)
    _write_run(runs, second, raw=30, staged=50)
    before = {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in first_dir.iterdir()}
    store = _store(tmp_path)

    store.update(first, 0, {"excluded": True, "exclusion_reason": "Contaminated setup",
                            "operator_note": "Keep, for context"})
    history = store.read()
    assert history["groups"][0]["included_trials"] == 1
    assert history["groups"][0]["raw_average"] == 30
    assert first not in store.csv_text()
    store.update(first, 0, {"excluded": False})
    restored = next(item for item in store.read()["observations"] if item["run_id"] == first)
    assert restored["included"] is True
    assert restored["operator_note"] == "Keep, for context"
    assert first in store.csv_text()
    after = {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in first_dir.iterdir()}
    assert after == before


def test_csv_quotes_commentary_and_protects_formula_text(tmp_path: Path) -> None:
    runs = tmp_path / "runs"
    run_id = "a" * 32
    _write_run(runs, run_id, snapshot=_snapshot(run_id, question="=HYPERLINK(\"x\",\"y\")"))
    store = _store(tmp_path)
    store.update(run_id, 0, {"operator_note": "A note, with a newline\nand comma"})
    observation = store.read()["observations"][0]
    assert observation["question"].startswith("=HYPERLINK")
    rows = list(csv.DictReader(io.StringIO(store.csv_text())))
    assert tuple(rows[0]) == CSV_COLUMNS
    assert rows[0]["question"].startswith("'=HYPERLINK")
    assert rows[0]["operator_note"] == "A note, with a newline\nand comma"


def test_malformed_historical_data_unknown_annotations_and_missing_git_are_nonfatal(tmp_path: Path) -> None:
    runs = tmp_path / "runs"
    good = "b" * 32
    broken = "c" * 32
    _write_run(runs, good)
    (runs / good / "judgment-turn-0.json").unlink()
    broken_dir = _write_run(runs, broken, malformed_line=True)
    (broken_dir / "judgment-turn-0.json").write_text("{bad", encoding="utf-8")
    (broken_dir / "starting-snapshot.json").write_text(json.dumps({"question": "partial"}), encoding="utf-8")
    (tmp_path / "run-history.json").write_text(json.dumps({
        "version": 1,
        "observations": {f"{good}:0": {"unknown": "ignored", "operator_note": "safe"}},
    }), encoding="utf-8")
    (runs / "not-a-run").mkdir()
    (runs / ("d" * 32)).write_text("not a directory", encoding="utf-8")
    outside = tmp_path / "outside"
    outside.mkdir()
    try:
        (runs / ("e" * 32)).symlink_to(outside, target_is_directory=True)
    except OSError:
        pass

    history = _store(tmp_path).read()
    assert {item["run_id"] for item in history["observations"]} == {good, broken}
    assert next(item for item in history["observations"] if item["run_id"] == good)["operator_note"] == "safe"
    broken_group = next(
        item for item in history["groups"]
        if any(key.startswith(f"{broken}:") for key in item["observation_keys"])
    )
    assert broken_group["question"] == "partial"
    assert broken_group["model"] == {}
    assert history["diagnostics"]
    serialized = json.dumps(history)
    for forbidden in ("secret source text", "secret answer", "secret harness", "judge input"):
        assert forbidden not in serialized


def test_trace_diagnostics_are_safe_turn_scoped_and_bounded(tmp_path: Path) -> None:
    run_id = "d" * 32
    run_dir = _write_run(tmp_path / "runs", run_id, turns=(0, 1))
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    additions = [
        {"type": "plugin_error", "turn": 0, "arm": "staged", "plugin": "semantic", "error": "provider failed", "query": "secret query", "limit": 32},
        {"type": "stage_error", "turn": 0, "arm": "staged", "stage": "research", "error": "stage failed"},
        {"type": "stage_iteration_bound", "turn": 0, "arm": "staged", "stage": "research", "limit": 4},
        {"type": "memory_operation_error", "turn": 0, "arm": "staged", "stage": "answer", "error": "memory failed"},
        {"type": "memory_operation_rejected", "turn": 0, "arm": "staged", "stage": "answer", "reason": "bad operation"},
        {"type": "search_error", "turn": 0, "arm": "staged", "error": "search failed"},
        {"type": "source_fetch_rejected", "turn": 0, "arm": "staged", "reason": "private host"},
        {"type": "research_no_progress", "turn": 0, "arm": "staged", "reason": "no new source"},
        {"type": "search_bound_reached", "turn": 0, "arm": "staged", "limit": 2},
        {"type": "plugin_operation", "turn": 0, "arm": "staged", "plugin": "browser-search",
         "response": {"ok": True, "result": {"errors": ["browser search returned no usable results"], "query": "secret payload"}}},
    ]
    insert_at = next(index for index, event in enumerate(events) if event.get("type") == "turn_finished" and event.get("turn") == 0)
    events[insert_at:insert_at] = additions
    turn_one_start = next(index for index, event in enumerate(events) if event.get("type") == "turn_started" and event.get("turn") == 1)
    events.insert(turn_one_start + 1, {"type": "stage_error", "turn": 1, "arm": "staged", "stage": "answer", "error": "turn one only"})
    (run_dir / "events.jsonl").write_text("\n".join(json.dumps(event) for event in events) + "\n")

    history = _store(tmp_path).read()
    first = next(item for item in history["observations"] if item["key"] == f"{run_id}:0")
    second = next(item for item in history["observations"] if item["key"] == f"{run_id}:1")
    assert any(item.startswith("plugin_operation") for item in first["diagnostics"])
    assert all(len(item) <= 500 for item in first["diagnostics"])
    assert any(item.startswith("stage_error") for item in second["diagnostics"])
    assert not any("turn one only" in item for item in first["diagnostics"])
    serialized = json.dumps(history)
    for forbidden in ("secret query", "secret payload"):
        assert forbidden not in serialized

    for index in range(60):
        events.insert(insert_at, {"type": "search_error", "turn": 0, "arm": "staged", "error": f"error {index}"})
    (run_dir / "events.jsonl").write_text("\n".join(json.dumps(event) for event in events) + "\n")
    diagnostics = next(item for item in _store(tmp_path).read()["observations"] if item["key"] == f"{run_id}:0")["diagnostics"]
    assert len(diagnostics) == 50
    assert diagnostics[-1] == "Trace diagnostics truncated after 49 messages."
