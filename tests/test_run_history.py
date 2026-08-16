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


def _snapshot(
    run_id: str, *, question: str = "Question", changed: str | None = None,
    workspace: dict | None = None,
) -> dict:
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
    if workspace is not None:
        value["workspace"] = workspace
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
    workspace: dict | None = None,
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
    if workspace is not None:
        events[1]["stages"] = ["builtin:workspace"]
        events[1]["workspace"] = workspace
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


@pytest.mark.parametrize("setting", [
    "max_iterations", "max_pins", "max_pin_chars", "max_pin_slice_chars", "review_on_finish",
])
def test_workspace_settings_are_projected_into_setup_identity_and_csv(
    tmp_path: Path, setting: str,
) -> None:
    runs = tmp_path / "runs"
    first, second = "e" * 32, "f" * 32
    workspace = {
        "max_iterations": 8,
        "max_pins": 24,
        "max_pin_chars": 24000,
        "max_pin_slice_chars": 6000,
        "review_on_finish": True,
    }
    changed = dict(workspace)
    changed[setting] = False if setting == "review_on_finish" else int(changed[setting]) + 1
    _write_run(runs, first, workspace=workspace)
    _write_run(runs, second, workspace=changed)

    store = _store(tmp_path)
    observations = store.read()["observations"]
    assert observations[0]["configuration"]["workspace"] == workspace
    assert observations[0]["setup_id"] != observations[1]["setup_id"]
    rows = list(csv.DictReader(io.StringIO(store.csv_text())))
    assert rows[0][f"workspace_{setting}"] == str(workspace[setting]).lower()


def test_historical_runs_without_workspace_settings_remain_readable(tmp_path: Path) -> None:
    run_id = "9" * 32
    _write_run(tmp_path / "runs", run_id)

    observation = _store(tmp_path).read()["observations"][0]
    assert "workspace" not in observation["configuration"]
    row = _store(tmp_path)._csv_row(observation)
    assert row["workspace_max_iterations"] is None
    assert row["workspace_review_on_finish"] is None


def test_workspace_pass_instruction_changes_setup_identity(tmp_path: Path) -> None:
    runs = tmp_path / "runs"
    first, second = "a" * 32, "b" * 32
    workspace = {
        "max_iterations": 2, "min_iterations": 2, "max_pins": 24,
        "max_pin_chars": 24000, "max_pin_slice_chars": 6000,
        "review_on_finish": False, "first_pass_instruction": "",
        "second_pass_instruction": "",
    }
    changed = {**workspace, "second_pass_instruction": "Reconcile new authority."}
    _write_run(runs, first, workspace=workspace)
    _write_run(runs, second, workspace=changed)

    observations = _store(tmp_path).read()["observations"]

    assert observations[0]["setup_id"] != observations[1]["setup_id"]
    assert observations[1]["configuration"]["workspace"]["second_pass_instruction"] == "Reconcile new authority."


def test_workspace_min_iterations_is_exported_to_csv(tmp_path: Path) -> None:
    run_id = "c" * 32
    workspace = {
        "max_iterations": 2, "min_iterations": 2, "max_pins": 24,
        "max_pin_chars": 24000, "max_pin_slice_chars": 6000,
        "review_on_finish": False,
    }
    _write_run(tmp_path / "runs", run_id, workspace=workspace)

    row = next(csv.DictReader(io.StringIO(_store(tmp_path).csv_text())))

    assert "workspace_min_iterations" in CSV_COLUMNS
    assert row["workspace_min_iterations"] == "2"


def test_run_setup_error_has_a_distinct_history_status(tmp_path: Path) -> None:
    run_id = "d" * 32
    run_dir = _write_run(tmp_path / "runs", run_id)
    (run_dir / "judgment-turn-0.json").unlink()
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    events = [event for event in events if event["type"] not in {"turn_started", "answer", "arm_finished", "turn_finished", "evaluation_finished", "evaluation_resource_delta"}]
    events.append({"type": "run_setup_error", "error": "starting source failed"})
    (run_dir / "events.jsonl").write_text("\n".join(json.dumps(event) for event in events) + "\n")

    observation = _store(tmp_path).read()["observations"][0]

    assert observation["status"] == "setup_error"


def test_workspace_snapshot_is_authoritative_with_event_fallback_and_mismatch_diagnostic(
    tmp_path: Path,
) -> None:
    runs = tmp_path / "runs"
    snapshot_workspace = {
        "max_iterations": 8, "max_pins": 24, "max_pin_chars": 24000,
        "max_pin_slice_chars": 6000, "review_on_finish": True,
    }
    event_workspace = {**snapshot_workspace, "max_pins": 12}
    snapshot_only, event_only, conflicting = "6" * 32, "7" * 32, "8" * 32
    _write_run(runs, snapshot_only, snapshot=_snapshot(snapshot_only, workspace=snapshot_workspace))
    _write_run(runs, event_only, workspace=snapshot_workspace)
    _write_run(
        runs, conflicting, snapshot=_snapshot(conflicting, workspace=snapshot_workspace),
        workspace=event_workspace,
    )

    store = _store(tmp_path)
    history = store.read()
    observations = {item["run_id"]: item for item in history["observations"]}
    assert observations[snapshot_only]["configuration"]["workspace"] == snapshot_workspace
    assert observations[event_only]["configuration"]["workspace"] == snapshot_workspace
    assert observations[conflicting]["configuration"]["workspace"] == snapshot_workspace
    assert observations[snapshot_only]["setup_id"] == observations[event_only]["setup_id"]
    rows = {row["run_id"]: row for row in csv.DictReader(io.StringIO(store.csv_text()))}
    assert rows[conflicting]["workspace_max_pins"] == "24"
    assert any("workspace settings differ" in item for item in history["diagnostics"])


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


def test_failed_plugin_operation_is_a_row_local_trace_diagnostic(tmp_path: Path) -> None:
    run_id = "e" * 32
    run_dir = _write_run(tmp_path / "runs", run_id)
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    insert_at = next(index for index, event in enumerate(events) if event.get("type") == "turn_finished")
    events.insert(insert_at, {
        "type": "plugin_operation", "turn": 0, "arm": "staged", "plugin": "fixture",
        "response": {"ok": False, "error": "fixture command failed"},
    })
    (run_dir / "events.jsonl").write_text("\n".join(json.dumps(event) for event in events) + "\n")

    observation = _store(tmp_path).read()["observations"][0]

    assert any(
        item.startswith("plugin_operation") and "fixture command failed" in item
        for item in observation["diagnostics"]
    )


def test_failed_reevaluation_keeps_successful_scores_and_matching_resources(tmp_path: Path) -> None:
    run_id = "f" * 32
    run_dir = _write_run(tmp_path / "runs", run_id, raw=90, staged=95)
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    successful_resources = next(
        event for event in events if event.get("type") == "evaluation_resource_delta"
    )
    successful_resources["resources"]["raw"]["calls"] = 1
    successful_resources["resources"]["staged"]["calls"] = 2
    events.extend([
        {"type": "evaluation_error", "turn": 0, "error": "Judge failed: unavailable",
         "timestamp": "2026-08-14T10:00:09+00:00"},
        {"type": "evaluation_resource_delta", "turn": 0,
         "resources": {
             "raw": {"calls": 0, "latency_ms": 0, "tokens": 0, "cost": 0},
             "staged": {"calls": 0, "latency_ms": 0, "tokens": 0, "cost": 0},
         }, "timestamp": "2026-08-14T10:00:10+00:00"},
    ])
    (run_dir / "events.jsonl").write_text("\n".join(json.dumps(event) for event in events) + "\n")

    store = _store(tmp_path)
    observation = store.read()["observations"][0]
    csv_row = next(csv.DictReader(io.StringIO(store.csv_text())))

    assert (
        observation["aggregates"],
        observation["resources"]["raw"]["calls"],
        observation["resources"]["staged"]["calls"],
        any(item.startswith("evaluation_error") for item in observation["diagnostics"]),
        csv_row["raw_aggregate"],
        csv_row["staged_aggregate"],
        csv_row["raw_calls"],
        csv_row["staged_calls"],
    ) == ({"raw": 90.0, "staged": 95.0}, 1, 2, True, "90.0", "95.0", "1", "2")
