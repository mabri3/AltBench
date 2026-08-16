"""Read immutable run artifacts as a small, derived experiment ledger."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import threading
from datetime import UTC, datetime
from pathlib import Path
from statistics import fmean
from typing import Any, Mapping


RUN_ID = re.compile(r"^[0-9a-f]{32}$")
ARMS = ("raw", "staged")
DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)
CSV_COLUMNS = (
    "included", "exclusion_reason", "operator_note", "run_id", "turn", "status",
    "setup_id", "setup_sha256", "run_started_at_utc", "turn_started_at_utc",
    "response_completed_at_utc", "evaluated_at_utc", "app_git_commit",
    "app_worktree_dirty", "question", "provider", "model", "effort", "stages",
    "memory_strategy", "carry_stage_notes", "research_transports", "research_selection",
    "workspace_max_iterations", "workspace_min_iterations", "workspace_max_pins", "workspace_max_pin_chars",
    "workspace_max_pin_slice_chars", "workspace_review_on_finish",
    "plugin_ids", "prompt_hashes", "harness_hash", "source_names", "source_hashes",
    "raw_aggregate", "staged_aggregate", "score_difference",
    "raw_legal_accuracy", "staged_legal_accuracy", "raw_material_issue_coverage",
    "staged_material_issue_coverage", "raw_practical_usefulness_actionability",
    "staged_practical_usefulness_actionability", "raw_source_support_traceability",
    "staged_source_support_traceability", "raw_communication_quality",
    "staged_communication_quality", "raw_calls", "staged_calls", "raw_tokens",
    "staged_tokens", "raw_latency_ms", "staged_latency_ms", "raw_cost", "staged_cost",
    "raw_findings", "staged_findings", "judge_comparison", "diagnostics",
)
_ANNOTATION_FIELDS = {"excluded", "exclusion_reason", "operator_note", "updated_at"}
_FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r", "\n")


def _compact(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _string(value: Any) -> str:
    return value if isinstance(value, str) else ""


def _number(value: Any) -> float | None:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def _turn(event: Mapping[str, Any]) -> int | None:
    value = event.get("turn")
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else None


def _event_for(
    events: list[dict[str, Any]], event_type: str, *, turn: int | None = None, latest: bool = False
) -> dict[str, Any] | None:
    matches = [
        event for event in events
        if event.get("type") == event_type and (turn is None or _turn(event) == turn)
    ]
    if not matches:
        return None
    return matches[-1] if latest else matches[0]


def _timestamp(event: Mapping[str, Any] | None) -> str | None:
    value = event.get("timestamp") if event else None
    return value if isinstance(value, str) and value else None


def _source_descriptors(snapshot: Mapping[str, Any]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    sources = snapshot.get("sources", [])
    if not isinstance(sources, list):
        return result
    for source in sources:
        item = _mapping(source)
        result.append({
            "kind": item.get("kind"),
            "name": item.get("name"),
            "origin": item.get("origin"),
            "final_url": item.get("final_url"),
            "sha256": item.get("sha256"),
        })
    return result


def _prompt_hashes(snapshot: Mapping[str, Any]) -> dict[str, str]:
    prompts = _mapping(snapshot.get("prompts"))
    result: dict[str, str] = {}
    for name, value in prompts.items():
        digest = _mapping(value).get("sha256")
        if isinstance(name, str) and isinstance(digest, str):
            result[name] = digest
    return dict(sorted(result.items()))


_TRACE_DIAGNOSTIC_TYPES = {
    "plugin_error", "stage_error", "stage_iteration_bound", "memory_operation_error",
    "memory_operation_rejected", "search_error", "source_fetch_rejected",
    "research_no_progress", "search_bound_reached",
}


def _turn_trace_events(events: list[dict[str, Any]], turn: int) -> list[dict[str, Any]]:
    starts = [index for index, event in enumerate(events)
              if event.get("type") == "turn_started" and _turn(event) == turn]
    if not starts:
        return []
    start = starts[-1]
    finish = next((index for index in range(start + 1, len(events))
                   if events[index].get("type") == "turn_finished" and _turn(events[index]) == turn), len(events))
    result: list[dict[str, Any]] = []
    for index in range(start + 1, finish):
        event = events[index]
        event_turn = _turn(event)
        if event_turn is None or event_turn == turn:
            result.append(event)
    return result


def _trace_diagnostics(events: list[dict[str, Any]], turn: int) -> list[str]:
    messages: list[str] = []
    for event in _turn_trace_events(events, turn):
        event_type = _string(event.get("type"))
        response = _mapping(event.get("response"))
        if event_type == "plugin_operation":
            if response.get("ok") is False:
                detail = response.get("error") or response.get("message") or response.get("status")
                messages.append(_format_trace_message(event, "plugin_operation", detail))
            elif response.get("ok") is True:
                result = response.get("result")
                errors = _mapping(result).get("errors")
                if isinstance(errors, list):
                    for error in errors:
                        if isinstance(error, str) and error.strip():
                            messages.append(_format_trace_message(event, "plugin_operation", error))
            continue
        if event_type not in _TRACE_DIAGNOSTIC_TYPES:
            continue
        detail = event.get("error") or event.get("reason") or event.get("status")
        if isinstance(detail, Mapping):
            detail = detail.get("message") or detail.get("reason")
        messages.append(_format_trace_message(event, event_type, detail))
    if len(messages) > 50:
        return messages[:49] + ["Trace diagnostics truncated after 49 messages."]
    return messages


def _format_trace_message(event: Mapping[str, Any], event_type: str, detail: Any) -> str:
    fields = [event_type]
    for name in ("arm", "stage", "plugin", "status"):
        value = event.get(name)
        if isinstance(value, str) and value:
            fields.append(f"{name}={value}")
    if isinstance(detail, str) and detail:
        lowered = detail.casefold()
        private_marker = re.search(
            r"prompt|source|answer|query|payload|authorization|bearer|header|credential|token|https?://",
            lowered,
        )
        safe_detail = "redacted detail" if private_marker else " ".join(detail.split())[:300]
        fields.append(f"error={safe_detail}")
    for name in ("limit", "max_iterations", "max_results", "timeout_seconds"):
        value = event.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            fields.append(f"{name}={value}")
    return " ".join(fields)[:500]


class RunHistoryStore:
    """Project run directories and one annotation file into history rows and groups."""

    def __init__(
        self, runs_root: str | Path, annotations_path: str | Path, project_root: str | Path | None = None
    ) -> None:
        self.runs_root = Path(runs_root)
        self.annotations_path = Path(annotations_path)
        self.project_root = Path(project_root) if project_root is not None else None
        self._lock = threading.Lock()

    def read(self) -> dict[str, Any]:
        diagnostics: list[str] = []
        annotations = self._read_annotations(diagnostics)
        observations: list[dict[str, Any]] = []
        try:
            children = sorted(self.runs_root.iterdir()) if self.runs_root.exists() else []
        except OSError as exc:
            diagnostics.append(f"Run history could not list runs: {type(exc).__name__}: {exc}")
            children = []
        for child in children:
            if not RUN_ID.fullmatch(child.name) or child.is_symlink() or not child.is_dir():
                continue
            try:
                observations.extend(self._read_run(child, annotations, diagnostics))
            except Exception as exc:
                diagnostics.append(
                    f"Run {child.name} could not be projected: {type(exc).__name__}: {exc}"
                )
        observations.sort(key=lambda item: (item.get("run_started_at") or "", item["key"]))
        return {
            "observations": observations,
            "groups": self._groups(observations),
            "diagnostics": diagnostics,
        }

    def update(self, run_id: str, turn: int, patch: Mapping[str, Any]) -> dict[str, Any]:
        key = f"{run_id}:{turn}"
        if key not in {item["key"] for item in self.read()["observations"]}:
            raise KeyError(key)
        with self._lock:
            diagnostics: list[str] = []
            annotations = self._read_annotations(diagnostics)
            current = dict(_mapping(annotations.get(key)))
            for name in ("excluded", "exclusion_reason", "operator_note"):
                if name in patch:
                    current[name] = patch[name]
            if current.get("excluded") is False and "exclusion_reason" not in patch:
                current["exclusion_reason"] = ""
            current["updated_at"] = datetime.now(UTC).isoformat()
            annotations[key] = current
            payload = {"version": 1, "observations": annotations}
            self.annotations_path.parent.mkdir(parents=True, exist_ok=True)
            temporary = self.annotations_path.with_name(self.annotations_path.name + ".tmp")
            temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            temporary.replace(self.annotations_path)
        return self.read()

    def csv_text(self, *, include_excluded: bool = False) -> str:
        output = io.StringIO(newline="")
        writer = csv.DictWriter(output, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for observation in self.read()["observations"]:
            if not include_excluded and not observation["included"]:
                continue
            row = self._csv_row(observation)
            writer.writerow({name: self._safe_csv_cell(row.get(name)) for name in CSV_COLUMNS})
        return output.getvalue()

    def _read_json(self, path: Path, diagnostics: list[str], label: str) -> dict[str, Any]:
        if not path.exists() or path.is_symlink() or not path.is_file():
            return {}
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            diagnostics.append(f"{label} is unreadable: {type(exc).__name__}: {exc}")
            return {}
        if not isinstance(value, dict):
            diagnostics.append(f"{label} is not a JSON object.")
            return {}
        return value

    def _read_events(self, run_dir: Path, diagnostics: list[str]) -> list[dict[str, Any]]:
        path = run_dir / "events.jsonl"
        if not path.exists() or path.is_symlink() or not path.is_file():
            return []
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError as exc:
            diagnostics.append(f"Run {run_dir.name} events are unreadable: {type(exc).__name__}: {exc}")
            return []
        result: list[dict[str, Any]] = []
        for number, line in enumerate(lines, start=1):
            try:
                value = json.loads(line)
            except json.JSONDecodeError:
                diagnostics.append(f"Run {run_dir.name} event line {number} is malformed.")
                continue
            if isinstance(value, dict):
                result.append(value)
            else:
                diagnostics.append(f"Run {run_dir.name} event line {number} is not an object.")
        return result

    def _read_annotations(self, diagnostics: list[str]) -> dict[str, dict[str, Any]]:
        if not self.annotations_path.exists():
            return {}
        value = self._read_json(self.annotations_path, diagnostics, "Run history annotations")
        observations = value.get("observations", {})
        if not isinstance(observations, Mapping):
            diagnostics.append("Run history annotations have no observations object.")
            return {}
        result: dict[str, dict[str, Any]] = {}
        for key, raw in observations.items():
            if not isinstance(key, str) or not isinstance(raw, Mapping):
                diagnostics.append("Run history contains an invalid annotation entry.")
                continue
            unknown = sorted(set(raw) - _ANNOTATION_FIELDS)
            if unknown:
                diagnostics.append(f"Annotation {key} ignored unknown fields: {', '.join(unknown)}.")
            result[key] = {name: raw[name] for name in _ANNOTATION_FIELDS if name in raw}
        return result

    def _read_run(
        self,
        run_dir: Path,
        annotations: Mapping[str, Mapping[str, Any]],
        diagnostics: list[str],
    ) -> list[dict[str, Any]]:
        snapshot = self._read_json(
            run_dir / "starting-snapshot.json", diagnostics, f"Run {run_dir.name} snapshot"
        )
        events = self._read_events(run_dir, diagnostics)
        if not snapshot and not events:
            return []
        turns = sorted({_turn(event) for event in events if event.get("type") == "turn_started"}
                       - {None})
        if not turns:
            turns = [0]
        started = _event_for(events, "run_started")
        configuration = {
            "prompt_hashes": _prompt_hashes(snapshot),
            "harness_hash": _string(_mapping(snapshot.get("harness")).get("sha256")),
            "stages": list(started.get("stages", [])) if isinstance(started and started.get("stages"), list) else [],
            "memory": dict(_mapping(started.get("memory") if started else None)),
            "research": dict(_mapping(snapshot.get("research"))),
            "stage_notes": dict(_mapping(snapshot.get("stage_notes"))),
            "sources": _source_descriptors(snapshot),
            "plugins": list(snapshot.get("plugins", [])) if isinstance(snapshot.get("plugins"), list) else [],
        }
        snapshot_workspace = dict(_mapping(snapshot.get("workspace")))
        event_workspace = dict(_mapping(started.get("workspace") if started else None))
        if snapshot_workspace and event_workspace and snapshot_workspace != event_workspace:
            diagnostics.append(
                f"Run {run_dir.name} workspace settings differ between the starting snapshot and run_started; "
                "the starting snapshot was used."
            )
        workspace = snapshot_workspace or event_workspace
        if workspace:
            configuration["workspace"] = workspace
        if not started:
            diagnostics.append(f"Run {run_dir.name} has no run_started event; stages and memory are unknown.")
        setup_value = {
            "question": _string(snapshot.get("question")),
            "model": dict(_mapping(snapshot.get("model"))),
            "prompt_hashes": configuration["prompt_hashes"],
            "harness_hash": configuration["harness_hash"],
            "research": configuration["research"],
            "stage_notes": configuration["stage_notes"],
            "sources": configuration["sources"],
            "plugins": configuration["plugins"],
        }
        if "workspace" in configuration:
            setup_value["workspace"] = configuration["workspace"]
        setup_sha256 = hashlib.sha256(_compact(setup_value).encode("utf-8")).hexdigest()
        return [
            self._observation(
                run_dir, turn, snapshot, events, configuration, setup_sha256,
                _mapping(annotations.get(f"{run_dir.name}:{turn}")), diagnostics,
            )
            for turn in turns
        ]

    def _observation(
        self,
        run_dir: Path,
        turn: int,
        snapshot: Mapping[str, Any],
        events: list[dict[str, Any]],
        configuration: dict[str, Any],
        setup_sha256: str,
        annotation: Mapping[str, Any],
        diagnostics: list[str],
    ) -> dict[str, Any]:
        row_diagnostics: list[str] = []
        run_requested = _event_for(events, "run_requested")
        run_started = _event_for(events, "run_started")
        turn_started = _event_for(events, "turn_started", turn=turn)
        turn_finished = _event_for(events, "turn_finished", turn=turn, latest=True)
        latest_answer = _event_for(events, "answer", turn=turn, latest=True)
        evaluation_finished = _event_for(events, "evaluation_finished", turn=turn, latest=True)
        evaluation_error = _event_for(events, "evaluation_error", turn=turn, latest=True)
        run_setup_error = _event_for(events, "run_setup_error")
        evaluation_finished_index = next((
            index for index in range(len(events) - 1, -1, -1)
            if events[index] is evaluation_finished
        ), None)
        evaluation_error_index = next((
            index for index in range(len(events) - 1, -1, -1)
            if events[index] is evaluation_error
        ), None)
        resource_event = None
        if evaluation_finished_index is not None:
            for event in events[evaluation_finished_index + 1:]:
                if _turn(event) != turn:
                    continue
                if event.get("type") in {"evaluation_finished", "evaluation_error"}:
                    break
                if event.get("type") == "evaluation_resource_delta":
                    resource_event = event
                    break
        judgment_path = run_dir / f"judgment-turn-{turn}.json"
        judgment = self._read_json(
            judgment_path, row_diagnostics, f"Run {run_dir.name} turn {turn} judgment"
        ) if judgment_path.exists() else {}
        revealed = _mapping(judgment.get("revealed"))
        complete_judgment = revealed.get("status") == "complete"
        if judgment_path.exists() and not complete_judgment:
            row_diagnostics.append(
                f"Run {run_dir.name} turn {turn} judgment is incomplete; compatible trace values were used."
            )
        elif not judgment_path.exists() and evaluation_finished:
            row_diagnostics.append(
                f"Run {run_dir.name} turn {turn} has no judgment artifact; compatible trace values were used."
            )
        if (
            evaluation_error_index is not None
            and evaluation_finished_index is not None
            and evaluation_error_index > evaluation_finished_index
        ):
            detail = evaluation_error.get("error") or evaluation_error.get("reason") or evaluation_error.get("status")
            row_diagnostics.append(_format_trace_message(evaluation_error, "evaluation_error", detail))
        fallback = _mapping(evaluation_finished)
        profiles_value = revealed.get("profiles") if complete_judgment else fallback.get("profiles")
        aggregates_value = revealed.get("aggregates") if complete_judgment else fallback.get("aggregates")
        profiles = {
            arm: dict(_mapping(_mapping(profiles_value).get(arm)))
            for arm in ARMS if _mapping(_mapping(profiles_value).get(arm))
        }
        aggregates = {
            arm: score for arm in ARMS
            if (score := _number(_mapping(aggregates_value).get(arm))) is not None
        }
        findings_value = revealed.get("findings") if complete_judgment else {}
        findings = {
            arm: [str(item) for item in items]
            for arm in ARMS
            if isinstance((items := _mapping(findings_value).get(arm)), list)
        }
        comparison = _string(
            revealed.get("comparison") if complete_judgment else fallback.get("comparison")
        )
        resources = {
            arm: dict(_mapping(_mapping(resource_event).get("resources")).get(arm))
            for arm in ARMS
            if _mapping(_mapping(resource_event).get("resources")).get(arm)
        }
        statuses: dict[str, str] = {}
        for arm in ARMS:
            arm_event = next((
                event for event in reversed(events)
                if event.get("type") == "arm_finished" and _turn(event) == turn and event.get("arm") == arm
            ), None)
            status = arm_event.get("status") if arm_event else (
                turn_finished.get(f"{arm}_status") if turn_finished else None
            )
            statuses[arm] = _string(status) or "unknown"
        if run_setup_error:
            status = "setup_error"
        elif complete_judgment or evaluation_finished:
            status = "evaluated"
        elif evaluation_error:
            status = "evaluation_error"
        elif turn_finished and all(statuses[arm] == "no_answer" for arm in ARMS):
            status = "no_answer"
        else:
            status = "not_evaluated"
        run_started_at = _timestamp(run_requested) or _timestamp(run_started)
        turn_started_at = _timestamp(turn_started) or (run_started_at if turn == 0 else None)
        response_completed_at = _timestamp(turn_finished) or _timestamp(latest_answer)
        evaluated_at = _timestamp(evaluation_finished) or _timestamp(evaluation_error)
        app_revision = _mapping(snapshot.get("app_revision"))
        revision = {
            "git_commit": app_revision.get("git_commit") if isinstance(app_revision.get("git_commit"), str) else None,
            "worktree_dirty": app_revision.get("worktree_dirty") if isinstance(app_revision.get("worktree_dirty"), bool) else None,
        }
        included = annotation.get("excluded") is not True
        score_difference = (
            aggregates["staged"] - aggregates["raw"]
            if "raw" in aggregates and "staged" in aggregates else None
        )
        diagnostics.extend(row_diagnostics)
        row_diagnostics.extend(_trace_diagnostics(events, turn))
        return {
            "key": f"{run_dir.name}:{turn}",
            "run_id": run_dir.name,
            "turn": turn,
            "status": status,
            "included": included,
            "exclusion_reason": _string(annotation.get("exclusion_reason")),
            "operator_note": _string(annotation.get("operator_note")),
            "setup_id": setup_sha256[:12],
            "setup_sha256": setup_sha256,
            "run_started_at": run_started_at,
            "turn_started_at": turn_started_at,
            "response_completed_at": response_completed_at,
            "evaluated_at": evaluated_at,
            "app_revision": revision,
            "question": _string(snapshot.get("question")),
            "model": dict(_mapping(snapshot.get("model"))),
            "configuration": configuration,
            "raw_status": statuses["raw"],
            "staged_status": statuses["staged"],
            "profiles": profiles,
            "aggregates": aggregates,
            "score_difference": score_difference,
            "findings": findings,
            "comparison": comparison,
            "resources": resources,
            "diagnostics": row_diagnostics,
        }

    @staticmethod
    def _groups(observations: list[dict[str, Any]]) -> list[dict[str, Any]]:
        grouped: dict[str, list[dict[str, Any]]] = {}
        for observation in observations:
            if observation["included"]:
                grouped.setdefault(observation["setup_sha256"], []).append(observation)
        result: list[dict[str, Any]] = []
        for setup_sha256, items in grouped.items():
            raw_scores = [item["aggregates"]["raw"] for item in items if "raw" in item["aggregates"]]
            staged_scores = [item["aggregates"]["staged"] for item in items if "staged" in item["aggregates"]]
            raw_average = fmean(raw_scores) if raw_scores else None
            staged_average = fmean(staged_scores) if staged_scores else None
            times = [item["run_started_at"] for item in items if item.get("run_started_at")]
            result.append({
                "setup_id": setup_sha256[:12],
                "setup_sha256": setup_sha256,
                "included_trials": len(items),
                "first_run_at": min(times) if times else None,
                "latest_run_at": max(times) if times else None,
                "question": items[0]["question"],
                "model": items[0]["model"],
                "configuration": items[0]["configuration"],
                "raw_average": round(raw_average, 2) if raw_average is not None else None,
                "staged_average": round(staged_average, 2) if staged_average is not None else None,
                "score_difference": (
                    round(staged_average - raw_average, 2)
                    if raw_average is not None and staged_average is not None else None
                ),
                "observation_keys": [item["key"] for item in items],
            })
        return sorted(result, key=lambda item: item["setup_id"])

    @staticmethod
    def _safe_csv_cell(value: Any) -> Any:
        if value is None:
            return ""
        if isinstance(value, bool):
            return "true" if value else "false"
        if isinstance(value, str) and value.startswith(_FORMULA_PREFIXES):
            return "'" + value
        return value

    @staticmethod
    def _csv_row(item: Mapping[str, Any]) -> dict[str, Any]:
        configuration = _mapping(item.get("configuration"))
        memory = _mapping(configuration.get("memory"))
        research = _mapping(configuration.get("research"))
        stage_notes = _mapping(configuration.get("stage_notes"))
        workspace = _mapping(configuration.get("workspace"))
        model = _mapping(item.get("model"))
        revision = _mapping(item.get("app_revision"))
        profiles = _mapping(item.get("profiles"))
        resources = _mapping(item.get("resources"))
        findings = _mapping(item.get("findings"))
        sources = configuration.get("sources", [])
        plugins = configuration.get("plugins", [])
        row: dict[str, Any] = {
            "included": item.get("included"),
            "exclusion_reason": item.get("exclusion_reason"),
            "operator_note": item.get("operator_note"),
            "run_id": item.get("run_id"),
            "turn": item.get("turn"),
            "status": item.get("status"),
            "setup_id": item.get("setup_id"),
            "setup_sha256": item.get("setup_sha256"),
            "run_started_at_utc": item.get("run_started_at"),
            "turn_started_at_utc": item.get("turn_started_at"),
            "response_completed_at_utc": item.get("response_completed_at"),
            "evaluated_at_utc": item.get("evaluated_at"),
            "app_git_commit": revision.get("git_commit"),
            "app_worktree_dirty": revision.get("worktree_dirty"),
            "question": item.get("question"),
            "provider": model.get("provider"),
            "model": model.get("model"),
            "effort": model.get("effort"),
            "stages": _compact(configuration.get("stages", [])),
            "memory_strategy": memory.get("strategy"),
            "carry_stage_notes": stage_notes.get("carry"),
            "research_transports": _compact(research.get("search_transports", [])),
            "research_selection": research.get("selection"),
            "workspace_max_iterations": workspace.get("max_iterations"),
            "workspace_min_iterations": workspace.get("min_iterations"),
            "workspace_max_pins": workspace.get("max_pins"),
            "workspace_max_pin_chars": workspace.get("max_pin_chars"),
            "workspace_max_pin_slice_chars": workspace.get("max_pin_slice_chars"),
            "workspace_review_on_finish": workspace.get("review_on_finish"),
            "plugin_ids": _compact([_mapping(plugin).get("id") for plugin in plugins]),
            "prompt_hashes": _compact(configuration.get("prompt_hashes", {})),
            "harness_hash": configuration.get("harness_hash"),
            "source_names": _compact([_mapping(source).get("name") for source in sources]),
            "source_hashes": _compact([_mapping(source).get("sha256") for source in sources]),
            "raw_aggregate": _mapping(item.get("aggregates")).get("raw"),
            "staged_aggregate": _mapping(item.get("aggregates")).get("staged"),
            "score_difference": item.get("score_difference"),
            "raw_findings": _compact(findings.get("raw", [])),
            "staged_findings": _compact(findings.get("staged", [])),
            "judge_comparison": item.get("comparison"),
            "diagnostics": _compact(item.get("diagnostics", [])),
        }
        for dimension in DIMENSIONS:
            for arm in ARMS:
                row[f"{arm}_{dimension}"] = _mapping(
                    _mapping(_mapping(profiles.get(arm)).get(dimension))
                ).get("score")
        for metric in ("calls", "tokens", "latency_ms", "cost"):
            for arm in ARMS:
                row[f"{arm}_{metric}"] = _mapping(resources.get(arm)).get(metric)
        return row
