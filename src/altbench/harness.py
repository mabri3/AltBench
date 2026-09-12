"""Concurrent, isolated Raw-versus-Staged execution for the first AltBench demo."""

from __future__ import annotations

import concurrent.futures
import hashlib
import json
import threading
import time
import tomllib
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from collections.abc import Callable
from typing import Any, Mapping, Sequence
from urllib.parse import urlsplit

from .contracts import MemoryOperation, MemoryStrategy, MemoryView, RunState, SourceRecord, StageContext
from .stages import AnswerStage, build_stages
from .trace import JsonlTrace
from .search import search_result_id
from .workspace import (
    WorkspaceState, apply_pin_operations, build_workspace_messages, parse_workspace_output,
    parse_workspace_settings, start_workspace_turn, update_draft, workspace_schema, workspace_snapshot,
)


@dataclass(frozen=True)
class HarnessConfig:
    stages: tuple[str, ...] = ("builtin:analyze", "builtin:research", "builtin:answer")
    memory_strategy: str = "lexical_tools"
    memory_settings: Mapping[str, Any] = field(default_factory=dict)
    research_settings: Mapping[str, Any] = field(default_factory=dict)
    source_settings: Mapping[str, Any] = field(default_factory=dict)
    plugin_settings: Mapping[str, Any] = field(default_factory=dict)
    carry_stage_notes: bool = True
    workspace_settings: Mapping[str, Any] = field(default_factory=dict)

    @property
    def source_loaders(self) -> tuple[str, ...]:
        return tuple(self.source_settings.get("loaders", ("builtin:url", "builtin:text")))

    @property
    def search_transports(self) -> tuple[str, ...]:
        value = self.research_settings.get(
            "transports", self.research_settings.get("search_transports", ("official_federal",))
        )
        return tuple(value)

    @property
    def research_mode(self) -> str:
        return str(self.research_settings.get("mode", "fallback"))

    @property
    def retrievers(self) -> tuple[str, ...]:
        return tuple(self.memory_settings.get("retrievers", ("builtin:lexical",)))

    @property
    def reranker(self) -> str | None:
        value = self.memory_settings.get("reranker")
        return value if isinstance(value, str) and value else None

    @property
    def assembler(self) -> str:
        return str(self.memory_settings.get("assembler", "builtin:bounded"))

    @property
    def max_queries_per_turn(self) -> int:
        return int(self.research_settings.get("max_queries_per_turn", 6))

    @property
    def max_results_per_transport(self) -> int:
        return int(self.research_settings.get("max_results_per_transport", 5))

    @property
    def max_fetches_per_query(self) -> int:
        return int(self.research_settings.get("max_fetches_per_query", 3))

    @property
    def research_selection(self) -> str:
        return str(self.research_settings.get("selection", "first_fetchable"))

    @property
    def max_no_progress_iterations(self) -> int:
        return int(self.research_settings.get("max_no_progress_iterations", 2))

    @property
    def max_iterations_per_stage(self) -> int:
        return int(self.research_settings.get("max_iterations_per_stage", 3))


def parse_harness_toml(text: str) -> HarnessConfig:
    """Parse only the small stage/memory configuration surface used by this demo."""
    try:
        config = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        raise ValueError(f"Harness TOML needs fixing: {exc}") from exc
    names = config.get("stages", ["builtin:analyze", "builtin:research", "builtin:answer"])
    if not isinstance(names, list) or not names or not all(isinstance(name, str) for name in names):
        raise ValueError("Harness TOML `stages` must be a non-empty list of stage names")
    memory = config.get("memory", {})
    research = config.get("research", {})
    sources = config.get("sources", {})
    plugins = config.get("plugins", {})
    workspace = config.get("workspace", {})
    if not all(isinstance(item, dict) for item in (memory, research, sources, plugins, workspace)):
        raise ValueError("Harness TOML memory, research, sources, plugins, and workspace settings must be tables")
    strategy = memory.get("strategy", "lexical_tools")
    if not isinstance(strategy, str) or not strategy:
        raise ValueError("Harness TOML `memory.strategy` must be a non-empty name")
    carry_stage_notes = config.get("carry_stage_notes", True)
    if not isinstance(carry_stage_notes, bool):
        raise ValueError("Harness TOML `carry_stage_notes` must be true or false")
    parsed = HarnessConfig(
        tuple(names), strategy, dict(memory), dict(research), dict(sources), dict(plugins),
        carry_stage_notes, dict(workspace),
    )
    validate_harness_config(parsed)
    return parsed


def build_memory_strategy(config: HarnessConfig) -> MemoryStrategy:
    """Create one registered Memory strategy from the frozen TOML settings."""
    from .memory import MEMORY_STRATEGIES

    try:
        strategy_type = MEMORY_STRATEGIES[config.memory_strategy]
    except KeyError as exc:
        raise ValueError(f"unknown configured memory strategy: {config.memory_strategy}") from exc
    settings = dict(config.memory_settings)
    settings.pop("strategy", None)
    # Each first-demo strategy owns only its actual constructor settings.  In
    # particular, the starter lexical slice limit must not break full_context.
    allowed = ({"slice_chars", "max_search_results"}
               if config.memory_strategy == "lexical_tools" else set())
    try:
        return strategy_type(**{key: value for key, value in settings.items() if key in allowed})
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid {config.memory_strategy} memory settings: {exc}") from exc


def validate_harness_config(config: HarnessConfig) -> None:
    """Validate that frozen stage and memory choices can actually be built."""
    from .stages import STAGE_REGISTRY

    workspace_enabled = config.stages == ("builtin:workspace",)
    if "workspace" in config.stages:
        raise ValueError("workspace stage must be configured exactly as builtin:workspace")
    if config.workspace_settings and not workspace_enabled:
        raise ValueError("workspace settings require stages = [\"builtin:workspace\"]")
    if "builtin:workspace" in config.stages and not workspace_enabled:
        raise ValueError("builtin:workspace must be the sole configured stage")
    if workspace_enabled:
        parse_workspace_settings(config.workspace_settings)
        if config.memory_strategy not in {"lexical_tools", "full_context"}:
            raise ValueError(
                "workspace requires memory.strategy to be \"lexical_tools\" or \"full_context\""
            )
        if config.retrievers != ("builtin:lexical",):
            raise ValueError("workspace requires memory.retrievers = [\"builtin:lexical\"]")
        if config.reranker:
            raise ValueError("workspace requires no memory.reranker")
        if config.assembler != "builtin:bounded":
            raise ValueError("workspace requires memory.assembler = \"builtin:bounded\"")
    builtin_stages = {
        name.split(":", 1)[1] if name.startswith("builtin:") else name
        for name in config.stages if not name.startswith("plugin:")
    }
    unknown = [name for name in builtin_stages if name not in STAGE_REGISTRY and name != "workspace"]
    if unknown:
        raise ValueError(f"unknown configured stage: {unknown[0]}")
    build_memory_strategy(config)
    research = config.research_settings
    transports = research.get("transports", research.get("search_transports", ["official_federal"]))
    if not isinstance(transports, list) or not all(
        isinstance(item, str) and item for item in transports
    ):
        raise ValueError("Harness TOML `research.transports` must be a list of names")
    known = {"official_federal", "builtin:official_federal"}
    unknown_transports = [item for item in transports if item not in known and not item.startswith("plugin:")]
    if unknown_transports:
        raise ValueError(f"unknown configured search transport: {unknown_transports[0]}")
    if len(set(transports)) != len(transports):
        raise ValueError("Harness TOML `research.transports` must not contain duplicates")
    if config.research_mode not in {"fallback", "all"}:
        raise ValueError("Harness TOML `research.mode` must be `fallback` or `all`")
    if config.research_selection not in {"first_fetchable", "model_selected"}:
        raise ValueError(
            "Harness TOML `research.selection` must be `first_fetchable` or `model_selected`"
        )
    for name, default in (
        ("max_queries_per_turn", 6),
        ("max_results_per_transport", 5),
        ("max_fetches_per_query", 3),
        ("max_no_progress_iterations", 2),
        ("max_iterations_per_stage", 3),
    ):
        value = research.get(name, default)
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError(f"Harness TOML `research.{name}` must be a positive integer")
    if not isinstance(config.source_settings.get("loaders", ["builtin:url", "builtin:text"]), list) or not all(
        isinstance(item, str) and item for item in config.source_loaders
    ):
        raise ValueError("Harness TOML `sources.loaders` must be a list of names")
    unknown_loaders = [item for item in config.source_loaders
                       if item not in {"builtin:url", "builtin:text"} and not item.startswith("plugin:")]
    if unknown_loaders:
        raise ValueError(f"unknown configured source loader: {unknown_loaders[0]}")
    if len(set(config.source_loaders)) != len(config.source_loaders):
        raise ValueError("Harness TOML `sources.loaders` must not contain duplicates")
    retrievers = config.memory_settings.get("retrievers", ["builtin:lexical"])
    if not isinstance(retrievers, list) or not all(isinstance(item, str) and item for item in retrievers):
        raise ValueError("Harness TOML `memory.retrievers` must be a list of names")
    unknown_retrievers = [item for item in retrievers
                          if item != "builtin:lexical" and not item.startswith("plugin:")]
    if unknown_retrievers:
        raise ValueError(f"unknown configured retriever: {unknown_retrievers[0]}")
    if len(set(retrievers)) != len(retrievers):
        raise ValueError("Harness TOML `memory.retrievers` must not contain duplicates")
    if config.reranker and not config.reranker.startswith("plugin:"):
        raise ValueError(f"unknown configured reranker: {config.reranker}")
    if config.assembler != "builtin:bounded":
        raise ValueError(f"unknown configured memory assembler: {config.assembler}")
    max_context_chars = config.memory_settings.get("max_context_chars", 18_000)
    if isinstance(max_context_chars, bool) or not isinstance(max_context_chars, int) or max_context_chars < 1:
        raise ValueError("Harness TOML `memory.max_context_chars` must be a positive integer")


@dataclass
class ArmResult:
    arm: str
    state: RunState
    status: str = "idle"
    answer: str | None = None
    calls: int = 0
    latency_ms: float = 0.0
    tokens: float | None = None
    cost: float | None = None
    diagnostics: list[str] = field(default_factory=list)


@dataclass
class BenchmarkRun:
    run_id: str
    trace: JsonlTrace
    raw: ArmResult
    staged: ArmResult
    turn: int = 0

    def arm(self, name: str) -> ArmResult:
        return self.raw if name == "raw" else self.staged


class _ObservedModel:
    """Retain call evidence and optionally protect one shared mutable adapter."""

    def __init__(self, model: Any, lock: threading.Lock | None = None):
        self._model = model
        self.choice = model.choice
        self._lock = lock
        self._local = threading.local()

    def call(self, messages: Sequence[Mapping[str, str]], schema: dict[str, Any] | None = None) -> Any:
        started = time.monotonic()
        try:
            if self._lock is None:
                result = self._model.call(messages, schema)
            else:
                with self._lock:
                    result = self._model.call(messages, schema)
        except Exception as exc:
            self._local.last = {
                "messages": [dict(message) for message in messages], "schema": schema,
                "metrics": {"latency_ms": (time.monotonic() - started) * 1000},
                "diagnostics": [f"model exception: {type(exc).__name__}: {exc}"],
            }
            raise
        self._local.last = {
            "messages": [dict(message) for message in messages], "schema": schema,
            "metrics": {**dict(getattr(result, "metrics", {}) or {}),
                        "latency_ms": dict(getattr(result, "metrics", {}) or {}).get(
                            "latency_ms", (time.monotonic() - started) * 1000)},
            "diagnostics": list(getattr(result, "diagnostics", ()) or ()),
            "raw_output": result.text,
        }
        return result

    def take_last_call(self) -> dict[str, Any] | None:
        value = getattr(self._local, "last", None)
        self._local.last = None
        return value


class ExperimentHarness:
    """Executes paired turns without sharing mutable arm history or discoveries."""

    def __init__(
        self,
        *,
        prompts: Mapping[str, str],
        model: Any | None = None,
        memory: MemoryStrategy | None = None,
        config: HarnessConfig | None = None,
        trace_root: str | Path = ".altbench/runs",
        search_transport: Any | None = None,
        search_transports: Sequence[Any] | None = None,
        source_loader: Any | None = None,
        model_factory: Callable[[], Any] | None = None,
        raw_model: Any | None = None,
        staged_model: Any | None = None,
        plugin_prompts: Mapping[str, str] | None = None,
        on_arm_complete: Callable[[ArmResult], None] | None = None,
        cancel_check: Callable[[], bool] | None = None,
        reasoning_skill: Mapping[str, Any] | None = None,
    ):
        self.config = config or HarnessConfig(memory_strategy=getattr(memory, "name", "lexical_tools"))
        self.memory = memory or build_memory_strategy(self.config)
        if model_factory is not None:
            self.raw_model = _ObservedModel(model_factory())
            self.staged_model = _ObservedModel(model_factory())
            self._shared_model_serialized = False
        elif raw_model is not None or staged_model is not None:
            if raw_model is None or staged_model is None:
                raise ValueError("provide both raw_model and staged_model")
            self.raw_model = _ObservedModel(raw_model)
            self.staged_model = _ObservedModel(staged_model)
            self._shared_model_serialized = False
        else:
            if model is None:
                raise ValueError("provide a model, model_factory, or both arm models")
            # Compatibility path for a single fake/provider.  It protects
            # mutable scripted fakes but is explicitly observable; live callers
            # should provide a factory for genuinely concurrent provider calls.
            shared_lock = threading.Lock()
            self.raw_model = _ObservedModel(model, shared_lock)
            self.staged_model = _ObservedModel(model, shared_lock)
            self._shared_model_serialized = True
        self.prompts = dict(prompts)
        # Resolve once per conversation. Both arms and all follow-ups retain the
        # same copied content even if an operator later activates another version.
        self.reasoning_skill = dict(reasoning_skill) if reasoning_skill else None
        if self.reasoning_skill:
            self.prompts["core"] = self.prompts.get("core", "") + "\n\n" + str(self.reasoning_skill["text"])
        self.plugin_prompts = dict(plugin_prompts or {})
        self.on_arm_complete = on_arm_complete
        self.cancel_check = cancel_check
        self.trace_root = Path(trace_root)
        if search_transports is not None and search_transport is not None:
            raise ValueError("provide search_transports or search_transport, not both")
        self.search_transports = tuple(
            search_transports if search_transports is not None
            else (() if search_transport is None else (search_transport,))
        )
        self.source_loader = source_loader

    def start(self, question: str, sources: Mapping[str, SourceRecord] | Sequence[SourceRecord]) -> BenchmarkRun:
        if not question or not question.strip():
            raise ValueError("question must be non-empty")
        source_map = dict(sources) if isinstance(sources, Mapping) else {source.id: source for source in sources}
        run_id = uuid.uuid4().hex
        trace = JsonlTrace(self.trace_root / run_id)
        raw_state = RunState(run_id=run_id, arm="raw", question=question.strip(), sources=dict(source_map))
        staged_state = RunState(run_id=run_id, arm="staged", question=question.strip(), sources=dict(source_map))
        run = BenchmarkRun(run_id, trace, ArmResult("raw", raw_state), ArmResult("staged", staged_state))
        trace.append({
            "type": "run_started", "run_id": run_id, "question": question.strip(),
            "model": {"provider": self.raw_model.choice.provider, "model": self.raw_model.choice.model,
                      "effort": self.raw_model.choice.effort},
            "memory": {"strategy": self.config.memory_strategy, **dict(self.config.memory_settings)},
            "research": dict(self.config.research_settings),
            "stage_notes": {"carry": self.config.carry_stage_notes},
            "stages": list(self.config.stages), "source_ids": sorted(source_map),
            "workspace": (asdict(parse_workspace_settings(self.config.workspace_settings))
                          if self.config.stages == ("builtin:workspace",) else None),
        })
        if self._shared_model_serialized:
            trace.append({"type": "provider_concurrency_diagnostic", "message":
                          "Raw and Staged share one model client; provider calls are serialized. "
                          "Pass model_factory or distinct arm clients for overlapping calls."})
        self._run_pair(run, message=question.strip(), initial=True)
        return run

    def follow_up(self, run: BenchmarkRun, message: str) -> BenchmarkRun:
        if not message or not message.strip():
            raise ValueError("follow-up message must be non-empty")
        run.turn += 1
        for arm in (run.raw, run.staged):
            # Cancellation applies to one in-flight turn, not the conversation.
            arm.state.metadata.pop("cancel_requested", None)
        self._run_pair(run, message=message.strip(), initial=False)
        return run

    # A descriptive alias for API callers and the demo language.
    broadcast_follow_up = follow_up

    def _run_pair(self, run: BenchmarkRun, *, message: str, initial: bool) -> None:
        shared_id = uuid.uuid4().hex
        for arm in (run.raw, run.staged):
            arm.state.history.append({"role": "user", "content": message})
            arm.status = "running"
            arm.answer = None
            arm.diagnostics.clear()
        run.staged.state.metadata["search_turn"] = {
            "turn": run.turn,
            "seen": set(),
            "seen_hit_ids": set(),
            "seen_hit_urls": set(),
            "hits": {},
            "fetch_counts": {},
            "bound_noted": False,
        }
        run.staged.state.metadata["memory_result_turn"] = {"turn": run.turn, "stages": {}}
        run.staged.state.metadata.pop("pending_answer", None)
        run.trace.append({"type": "turn_started", "turn": run.turn, "initial": initial,
                          "broadcast_id": shared_id, "message": message})
        with concurrent.futures.ThreadPoolExecutor(max_workers=2, thread_name_prefix="altbench-arm") as pool:
            futures = {
                pool.submit(self._run_raw, run.raw, run.trace, run.turn): run.raw,
                pool.submit(self._run_staged, run.staged, run.trace, run.turn): run.staged,
            }
            for future, arm in futures.items():
                try:
                    future.result()
                except Exception as exc:  # arm details have already been recorded where possible
                    arm.diagnostics.append(f"unexpected arm error: {type(exc).__name__}: {exc}")
                    arm.status = "no_answer" if not arm.answer else "answered"
                    run.trace.append({"type": "arm_error", "arm": arm.arm, "turn": run.turn,
                                      "error": arm.diagnostics[-1]})
                if self.on_arm_complete is not None:
                    self.on_arm_complete(arm)
        run.trace.append({"type": "turn_finished", "turn": run.turn, "broadcast_id": shared_id,
                          "raw_status": run.raw.status, "staged_status": run.staged.status})

    def _run_raw(self, arm: ArmResult, trace: JsonlTrace, turn: int) -> None:
        started = time.monotonic()
        memory = self._raw_memory(arm.state)
        try:
            result = AnswerStage(self.raw_model).run(StageContext(
                name="answer", prompt=self.prompts.get("core", ""), run_state=arm.state, memory=memory,
                search_enabled=False, fetch_selection_enabled=False,
            ))
            self._record_model_call(arm, trace, turn, "answer", self.raw_model)
            self._finish_stage(arm, result.final_answer, result.raw_output, trace, turn, "answer")
        except Exception as exc:
            self._record_model_call(arm, trace, turn, "answer", self.raw_model)
            arm.diagnostics.append(f"raw answer failed: {type(exc).__name__}: {exc}")
            trace.append({"type": "stage_error", "arm": "raw", "turn": turn, "stage": "answer",
                          "error": arm.diagnostics[-1]})
        arm.latency_ms += (time.monotonic() - started) * 1000
        self._complete_arm(arm, trace, turn)

    def _emergency_timeout_seconds(self) -> float:
        value = self.config.research_settings.get("emergency_timeout_seconds", 600)
        try:
            seconds = float(value)
        except (TypeError, ValueError):
            return 600.0
        return seconds if seconds > 0 else 600.0

    def _best_effort_answer(self, arm: ArmResult, trace: JsonlTrace, turn: int) -> None:
        """Make the one post-timeout Answer attempt without honoring more tool work."""
        try:
            view = self.memory.prepare("answer", arm.state)
        except Exception as exc:
            arm.diagnostics.append(f"memory for timeout answer failed: {type(exc).__name__}: {exc}")
            trace.append({"type": "memory_error", "arm": "staged", "turn": turn, "stage": "answer",
                          "iteration": "timeout_answer", "error": arm.diagnostics[-1]})
            view = MemoryView(content="")
        try:
            result = AnswerStage(self.staged_model).run(StageContext(
                "answer", self.prompts.get("core", ""), arm.state, view,
                search_enabled=False, fetch_selection_enabled=False,
            ))
            self._record_model_call(arm, trace, turn, "answer", self.staged_model)
            trace.append({"type": "stage_output", "arm": "staged", "turn": turn, "stage": "answer",
                          "iteration": "timeout_answer", "raw_output": result.raw_output,
                          "notes": list(result.notes), "ignored_requested_work": bool(
                              result.memory_operations or result.operation_errors
                              or result.search_queries or result.fetch_result_ids)})
            self._finish_stage(arm, result.final_answer, result.raw_output, trace, turn, "answer")
        except Exception as exc:
            self._record_model_call(arm, trace, turn, "answer", self.staged_model)
            arm.diagnostics.append(f"timeout answer failed: {type(exc).__name__}: {exc}")
            trace.append({"type": "stage_error", "arm": "staged", "turn": turn, "stage": "answer",
                          "iteration": "timeout_answer", "error": arm.diagnostics[-1]})

    def _run_staged(self, arm: ArmResult, trace: JsonlTrace, turn: int) -> None:
        if self.config.stages == ("builtin:workspace",):
            self._run_workspace(arm, trace, turn)
            return
        started = time.monotonic()
        timeout_seconds = self._emergency_timeout_seconds()
        deadline = started + timeout_seconds
        timed_out = False
        cancelled = False
        try:
            stages = build_stages(self.config.stages, self.staged_model, self.plugin_prompts)
        except Exception as exc:
            arm.diagnostics.append(f"configured stages unavailable: {type(exc).__name__}: {exc}")
            stages = []
        # A valid final response must still be attempted even if TOML configured
        # a broken/missing intermediate stage.  This is a fallback to execution,
        # not a different model or a repaired answer.
        if not any(stage.name == "answer" for stage in stages):
            stages.append(AnswerStage(self.staged_model))
        for stage in stages:
            if self._cancel_requested(arm.state) and stage.name != "answer":
                cancelled = True
                trace.append({"type": "research_cancelled", "arm": "staged", "turn": turn,
                              "stage": stage.name, "action": "answer_now"})
                break
            iteration = 0
            no_progress_iterations = 0
            pending_answer: str | None = None
            latest_answer_raw_output: str | None = None
            while True:
                if self._cancel_requested(arm.state) and stage.name != "answer":
                    cancelled = True
                    break
                if iteration >= self.config.max_iterations_per_stage:
                    message = (
                        f"{stage.name} stopped after {self.config.max_iterations_per_stage} "
                        "model calls; continue with the available evidence."
                    )
                    arm.state.observations.append(message)
                    trace.append({"type": "stage_iteration_bound", "arm": "staged",
                                  "turn": turn, "stage": stage.name,
                                  "max_iterations_per_stage": self.config.max_iterations_per_stage})
                    if stage.name == "answer" and (pending_answer or latest_answer_raw_output):
                        self._finish_stage(arm, pending_answer, latest_answer_raw_output, trace, turn, stage.name)
                    break
                if time.monotonic() >= deadline:
                    timed_out = True
                    trace.append({"type": "emergency_timeout", "arm": "staged", "turn": turn,
                                  "stage": stage.name, "timeout_seconds": timeout_seconds})
                    break
                iteration += 1
                try:
                    view = self.memory.prepare(stage.name, arm.state)
                    trace.append({"type": "memory_prepared", "arm": "staged", "turn": turn,
                                  "stage": stage.name, "iteration": iteration, "content": view.content,
                                  "available_operations": list(view.available_operations),
                                  "included_source_ids": list(view.included_source_ids)})
                except Exception as exc:
                    arm.diagnostics.append(f"memory for {stage.name} failed: {type(exc).__name__}: {exc}")
                    trace.append({"type": "memory_error", "arm": "staged", "turn": turn,
                                  "stage": stage.name, "iteration": iteration, "error": arm.diagnostics[-1]})
                    view = MemoryView(content="")
                prompt = self.plugin_prompts.get(
                    stage.name, self.prompts.get(stage.name, self.prompts.get("core", ""))
                )
                if stage.name == "answer":
                    prompt = self.prompts.get("core", prompt)
                backends = [str(getattr(item, "backend", "unknown")) for item in self.search_transports]
                search_enabled = stage.name == "research" and bool(self.search_transports)
                fetch_selection_enabled = (
                    search_enabled and self.config.research_selection == "model_selected"
                )
                if stage.name != "research":
                    search_capability = (
                        "External discovery is reserved for the Research stage. Record any evidence "
                        "gap in notes; this stage cannot request searches or select search results."
                    )
                elif not self.search_transports:
                    search_capability = (
                        "Automated discovery is disabled for this run. Use only the supplied sources."
                    )
                elif fetch_selection_enabled:
                    search_capability = (
                        "Automated discovery is available through these configured transports: "
                        f"{', '.join(backends)}. Use `search_queries` only for a material evidence "
                        "gap. Search only lists results; on a later call, select an exact displayed "
                        "current-turn result ID in `fetch_result_ids` to fetch it."
                    )
                else:
                    search_capability = (
                        "Automated discovery is available through these configured transports: "
                        f"{', '.join(backends)}. Use `search_queries` only for a material evidence "
                        "gap. The host automatically fetches the first mechanically fetchable result; "
                        "this stage cannot select result IDs."
                    )
                prompt = f"{prompt.rstrip()}\n\n{search_capability}"
                try:
                    stage_result = stage.run(StageContext(
                        stage.name, prompt, arm.state, view,
                        search_enabled=search_enabled,
                        fetch_selection_enabled=fetch_selection_enabled,
                    ))
                    self._record_model_call(arm, trace, turn, stage.name, self.staged_model)
                    trace.append({"type": "stage_output", "arm": "staged", "turn": turn,
                                  "stage": stage.name, "iteration": iteration,
                                  "raw_output": stage_result.raw_output, "notes": list(stage_result.notes),
                                  "operation_errors": list(stage_result.operation_errors),
                                  "fetch_result_ids": list(stage_result.fetch_result_ids)})
                    if stage.name != "answer" and self.config.carry_stage_notes:
                        arm.state.stage_notes[stage.name] = stage_result.notes
                    for error in stage_result.operation_errors:
                        message = f"Rejected memory operation: {error}"
                        arm.state.observations.append(message)
                        arm.diagnostics.append(message)
                        trace.append({"type": "memory_operation_rejected", "arm": "staged",
                                      "turn": turn, "stage": stage.name, "iteration": iteration,
                                      "error": error})
                    memory_progress = self._execute_memory_operations(
                        arm, stage_result.memory_operations, trace, turn, stage.name, iteration
                    )
                    fetch_progress = self._execute_fetches(
                        arm, stage_result.fetch_result_ids, trace, turn, stage.name, iteration
                    )
                    search_progress = self._execute_searches(
                        arm, stage_result.search_queries, trace, turn, stage.name, iteration
                    )
                    requested_work = bool(
                        stage_result.memory_operations or stage_result.operation_errors
                        or stage_result.fetch_result_ids or stage_result.search_queries
                    )
                    progress = memory_progress or fetch_progress or search_progress
                    if stage.name == "answer" and stage_result.final_answer:
                        pending_answer = stage_result.final_answer
                        arm.state.metadata["pending_answer"] = pending_answer
                    if stage.name == "answer" and isinstance(stage_result.raw_output, str) and stage_result.raw_output.strip():
                        latest_answer_raw_output = stage_result.raw_output
                    if self._cancel_requested(arm.state):
                        cancelled = True
                        # If the in-flight Answer call already produced usable
                        # text, keep it and ignore its newly requested work.
                        if stage.name == "answer":
                            self._finish_stage(arm, stage_result.final_answer, stage_result.raw_output,
                                               trace, turn, stage.name)
                        break
                    # A direct answer accompanying a tool request is deliberately
                    # not accepted yet: the same Answer stage must see the tool
                    # observation on its next model call.
                    if requested_work and not progress:
                        no_progress_iterations += 1
                    elif progress:
                        no_progress_iterations = 0
                    if requested_work and no_progress_iterations >= self.config.max_no_progress_iterations:
                        message = (
                            f"Research stopped after {no_progress_iterations} consecutive "
                            f"no-progress iterations in {stage.name}; continue with available evidence."
                        )
                        arm.state.observations.append(message)
                        trace.append({"type": "research_no_progress", "arm": "staged", "turn": turn,
                                      "stage": stage.name, "iteration": iteration,
                                      "max_no_progress_iterations": self.config.max_no_progress_iterations})
                        if stage.name == "answer" and (pending_answer or latest_answer_raw_output):
                            self._finish_stage(arm, pending_answer, latest_answer_raw_output,
                                               trace, turn, stage.name)
                        break
                    if not requested_work:
                        if stage.name == "answer":
                            self._finish_stage(arm, stage_result.final_answer or pending_answer,
                                               stage_result.raw_output, trace, turn, stage.name)
                        break
                except Exception as exc:
                    self._record_model_call(arm, trace, turn, stage.name, self.staged_model)
                    arm.diagnostics.append(f"{stage.name} failed: {type(exc).__name__}: {exc}")
                    trace.append({"type": "stage_error", "arm": "staged", "turn": turn,
                                  "stage": stage.name, "iteration": iteration, "error": arm.diagnostics[-1]})
                    break
            if timed_out:
                break
            if cancelled:
                break
        if (timed_out or cancelled) and not arm.answer:
            # Preserve the degraded path: one final core-answer attempt after
            # the coarse timeout, with all observations gathered so far.
            self._best_effort_answer(arm, trace, turn)
            if not arm.answer:
                pending = arm.state.metadata.get("pending_answer")
                if isinstance(pending, str) and pending.strip():
                    self._finish_stage(arm, pending, None, trace, turn, "answer")
        arm.latency_ms += (time.monotonic() - started) * 1000
        self._complete_arm(arm, trace, turn)

    def _run_workspace(self, arm: ArmResult, trace: JsonlTrace, turn: int) -> None:
        """Run the deliberately narrow persistent-draft candidate route."""
        started = time.monotonic()
        settings = parse_workspace_settings(self.config.workspace_settings)
        state = arm.state.metadata.get("workspace_state")
        if not isinstance(state, WorkspaceState):
            state = WorkspaceState()
            arm.state.metadata["workspace_state"] = state
        start_workspace_turn(state)
        arm.state.metadata["workspace_no_progress"] = 0
        timeout_seconds = self._emergency_timeout_seconds()
        deadline = started + timeout_seconds
        publication_reason = "no_draft"
        errors: list[str] = []
        trace.append({"type": "workspace_started", "arm": "staged", "turn": turn,
                      "settings": workspace_snapshot(state, settings, turn=turn)["settings"]})
        for iteration in range(1, settings.max_iterations + 1):
            if self._cancel_requested(arm.state):
                publication_reason = "cancelled"
                errors.append("workspace cancelled")
                trace.append({"type": "workspace_cancelled", "arm": "staged", "turn": turn,
                              "iteration": iteration})
                break
            if time.monotonic() >= deadline:
                publication_reason = "timeout"
                errors.append("workspace emergency timeout")
                trace.append({"type": "emergency_timeout", "arm": "staged", "turn": turn,
                              "stage": "workspace", "timeout_seconds": timeout_seconds})
                break
            try:
                view = self.memory.prepare("workspace", arm.state)
                trace.append({"type": "memory_prepared", "arm": "staged", "turn": turn,
                              "stage": "workspace", "iteration": iteration, "content": view.content,
                              "available_operations": list(view.available_operations),
                              "included_source_ids": list(view.included_source_ids)})
            except Exception as exc:
                view = MemoryView(content="")
                error = f"workspace memory failed: {type(exc).__name__}: {exc}"
                errors.append(error); arm.diagnostics.append(error)
                trace.append({"type": "memory_error", "arm": "staged", "turn": turn,
                              "stage": "workspace", "iteration": iteration, "error": error})
            memory_enabled = bool(view.available_operations)
            search_enabled = bool(self.search_transports)
            fetch_enabled = search_enabled and self.config.research_selection == "model_selected"
            messages = build_workspace_messages(
                core_prompt=self.prompts.get("core", ""), run_state=arm.state,
                memory_view=view, state=state, iteration=iteration,
                min_iterations=settings.min_iterations,
                first_pass_instruction=settings.first_pass_instruction,
                second_pass_instruction=settings.second_pass_instruction,
            )
            try:
                result = self.staged_model.call(messages, workspace_schema(
                    memory_enabled=memory_enabled, search_enabled=search_enabled,
                    fetch_enabled=fetch_enabled,
                ))
                self._record_model_call(arm, trace, turn, "workspace", self.staged_model)
                step = parse_workspace_output(result.text, memory_enabled=memory_enabled,
                                              search_enabled=search_enabled,
                                              fetch_enabled=fetch_enabled)
            except Exception as exc:
                self._record_model_call(arm, trace, turn, "workspace", self.staged_model)
                error = f"workspace call failed: {type(exc).__name__}: {exc}"
                errors.append(error); arm.diagnostics.append(error)
                trace.append({"type": "workspace_step", "arm": "staged", "turn": turn,
                              "iteration": iteration, "status": "error", "error": error})
                publication_reason = "call_failure"
                break
            trace.append({"type": "workspace_step", "arm": "staged", "turn": turn,
                          "iteration": iteration, "raw_output": result.text,
                          "parse_error": step.parse_error, "errors": list(step.errors),
                          "finish": step.finish})
            step_errors = ([step.parse_error] if step.parse_error else []) + list(step.errors)
            errors.extend(step_errors)
            for error in step_errors:
                if error not in arm.diagnostics:
                    arm.diagnostics.append(error)
            draft_changed = update_draft(state, step.draft)
            if draft_changed:
                trace.append({"type": "workspace_draft_updated", "arm": "staged", "turn": turn,
                              "iteration": iteration, "revision": state.revision, "draft": state.draft})
            prior_pins = dict(state.pins)
            mutation = apply_pin_operations(state, step.pin_operations, arm.state, settings)
            for pin_id in mutation.added:
                trace.append({"type": "workspace_pin_added", "arm": "staged", "turn": turn,
                              "iteration": iteration, "pin": asdict(state.pins[pin_id])})
            for pin_id in mutation.removed:
                trace.append({"type": "workspace_pin_removed", "arm": "staged", "turn": turn,
                              "iteration": iteration, "pin": asdict(prior_pins[pin_id])})
            errors.extend(mutation.errors)
            for error in mutation.errors:
                trace.append({"type": "workspace_pin_rejected", "arm": "staged", "turn": turn,
                              "iteration": iteration, "error": error})
            observation_count, diagnostic_count = len(arm.state.observations), len(arm.diagnostics)
            memory_progress = self._execute_memory_operations(
                arm, step.memory_operations, trace, turn, "workspace", iteration
            )
            fetch_progress = self._execute_fetches(
                arm, step.fetch_result_ids, trace, turn, "workspace", iteration
            )
            search_progress = self._execute_searches(
                arm, step.search_queries, trace, turn, "workspace", iteration
            )
            state.latest_results = (
                step_errors + list(mutation.errors) + arm.state.observations[observation_count:]
                + arm.diagnostics[diagnostic_count:]
            )
            errors.extend(arm.diagnostics[diagnostic_count:])
            requested_work = bool(
                step.memory_operations or step.search_queries or step.fetch_result_ids
            )
            if step.finish and requested_work:
                state.latest_results.append(
                    "Finish was deferred because this call requested tool work. "
                    "Inspect these results on the next workspace call before finishing."
                )
                trace.append({"type": "workspace_finish_deferred", "arm": "staged",
                              "turn": turn, "iteration": iteration,
                              "memory_operations": len(step.memory_operations),
                              "search_queries": len(step.search_queries),
                              "fetch_result_ids": len(step.fetch_result_ids)})
            elif step.finish and iteration < settings.min_iterations:
                state.latest_results.append(
                    f"Finish was deferred because this condition requires at least "
                    f"{settings.min_iterations} normal workspace calls. Use the next pass to "
                    "re-read the complete evidence and user request, then revise the draft."
                )
                trace.append({"type": "workspace_finish_deferred_min_iterations", "arm": "staged",
                              "turn": turn, "iteration": iteration,
                              "min_iterations": settings.min_iterations})
            elif step.finish:
                state.finish_requested = True
                trace.append({"type": "workspace_finish_requested", "arm": "staged", "turn": turn,
                              "iteration": iteration, "has_draft": bool(state.draft.strip())})
                if not state.draft.strip():
                    errors.append("workspace finish requested without a draft")
                    publication_reason = "finish_without_draft"
                    break
                else:
                    publication_reason = "finished"
                skip_review = False
                if state.draft.strip() and settings.review_on_finish and self._cancel_requested(arm.state):
                    publication_reason = "cancelled"
                    errors.append("workspace cancelled before review")
                    trace.append({"type": "workspace_cancelled", "arm": "staged", "turn": turn,
                                  "iteration": iteration, "action": "publish_draft_before_review"})
                    skip_review = True
                elif state.draft.strip() and settings.review_on_finish and time.monotonic() >= deadline:
                    publication_reason = "timeout"
                    errors.append("workspace emergency timeout before review")
                    trace.append({"type": "emergency_timeout", "arm": "staged", "turn": turn,
                                  "stage": "workspace_review", "iteration": iteration,
                                  "timeout_seconds": timeout_seconds,
                                  "action": "publish_draft_before_review"})
                    skip_review = True
                if state.draft.strip() and settings.review_on_finish and not skip_review:
                    try:
                        trace.append({"type": "workspace_review_started", "arm": "staged", "turn": turn,
                                      "iteration": iteration, "revision": state.revision})
                        review_messages = build_workspace_messages(
                            core_prompt=self.prompts.get("core", ""), run_state=arm.state,
                            memory_view=MemoryView(content=""), state=state, review=True,
                        )
                        review_result = self.staged_model.call(review_messages, workspace_schema(
                            memory_enabled=False, search_enabled=False, fetch_enabled=False, review=True,
                        ))
                        self._record_model_call(arm, trace, turn, "workspace_review", self.staged_model)
                        review_step = parse_workspace_output(review_result.text, memory_enabled=False,
                                                             search_enabled=False, fetch_enabled=False, review=True)
                        review_errors = ([review_step.parse_error] if review_step.parse_error else []) + list(review_step.errors)
                        errors.extend(review_errors)
                        if update_draft(state, review_step.draft):
                            trace.append({"type": "workspace_draft_updated", "arm": "staged", "turn": turn,
                                          "iteration": iteration, "revision": state.revision, "draft": state.draft,
                                          "review": True})
                        state.review_completed = True
                        trace.append({"type": "workspace_review_finished", "arm": "staged", "turn": turn,
                                      "iteration": iteration, "parse_error": review_step.parse_error,
                                      "errors": list(review_step.errors), "revision": state.revision})
                        publication_reason = "reviewed_finish"
                    except Exception as exc:
                        self._record_model_call(arm, trace, turn, "workspace_review", self.staged_model)
                        error = f"workspace review failed: {type(exc).__name__}: {exc}"
                        errors.append(error); arm.diagnostics.append(error)
                        trace.append({"type": "workspace_review_error", "arm": "staged", "turn": turn,
                                      "iteration": iteration, "error": error})
                        publication_reason = "review_failure"
                if state.draft.strip():
                    break
            progress = (draft_changed or bool(mutation.added) or bool(mutation.removed)
                        or memory_progress or fetch_progress or search_progress)
            if not progress:
                state.latest_results.append("No new work was requested or returned.")
                no_progress = arm.state.metadata.get("workspace_no_progress", 0) + 1
                arm.state.metadata["workspace_no_progress"] = no_progress
                if no_progress >= self.config.max_no_progress_iterations:
                    publication_reason = "no_progress"
                    trace.append({"type": "workspace_no_progress", "arm": "staged", "turn": turn,
                                  "iteration": iteration,
                                  "max_no_progress_iterations": self.config.max_no_progress_iterations})
                    break
            else:
                arm.state.metadata["workspace_no_progress"] = 0
        else:
            publication_reason = "iteration_bound"
            trace.append({"type": "workspace_iteration_bound", "arm": "staged", "turn": turn,
                          "max_iterations": settings.max_iterations})
        if state.draft.strip():
            self._finish_stage(arm, state.draft, None, trace, turn, "workspace")
            trace.append({"type": "workspace_published", "arm": "staged", "turn": turn,
                          "reason": publication_reason, "revision": state.revision, "draft": state.draft})
        else:
            trace.append({"type": "workspace_published", "arm": "staged", "turn": turn,
                          "reason": publication_reason, "draft": None})
            trace.append({"type": "workspace_fallback", "arm": "staged", "turn": turn,
                          "reason": publication_reason})
            self._best_effort_answer(arm, trace, turn)
        state_value = workspace_snapshot(state, settings, turn=turn)
        state_value.update({"errors": errors, "publication_reason": publication_reason})
        trace.write_artifact(f"workspace-state-staged-turn-{turn}.json", json.dumps(state_value, indent=2))
        arm.latency_ms += (time.monotonic() - started) * 1000
        self._complete_arm(arm, trace, turn)

    def _execute_memory_operations(self, arm: ArmResult, operations: Sequence[MemoryOperation], trace: JsonlTrace,
                                   turn: int, stage: str, iteration: int) -> bool:
        progress = False
        memory_state = arm.state.metadata.setdefault(
            "memory_result_turn", {"turn": turn, "stages": {}}
        )
        if memory_state.get("turn") != turn:
            memory_state = {"turn": turn, "stages": {}}
            arm.state.metadata["memory_result_turn"] = memory_state
        seen_results = memory_state.setdefault("stages", {}).setdefault(stage, set())
        for operation in operations:
            if self._cancel_requested(arm.state):
                break
            try:
                result = self.memory.execute(operation, arm.state)
                slice_chars = self.config.memory_settings.get("slice_chars", 6000)
                try:
                    limit = max(1, int(slice_chars))
                except (TypeError, ValueError):
                    limit = 6000
                duplicate_result = False
                if result.content:
                    fingerprint = (
                        operation.action, operation.source_id, operation.query,
                        operation.start, operation.length, tuple(result.source_ids),
                        hashlib.sha256(result.content.encode("utf-8")).hexdigest(),
                    )
                    duplicate_result = fingerprint in seen_results
                    if not duplicate_result:
                        seen_results.add(fingerprint)
                        progress = True
                        source_ids = ", ".join(result.source_ids) or "no source id"
                        arm.state.observations.append(
                            f"Memory {operation.action} ({source_ids}): {result.content[:limit]}"
                        )
                trace.append({"type": "memory_operation", "arm": "staged", "turn": turn, "stage": stage, "iteration": iteration,
                              "operation": operation, "content": result.content,
                              "source_ids": list(result.source_ids), "elapsed_ms": result.elapsed_ms,
                              "duplicate_result": duplicate_result})
            except Exception as exc:
                arm.diagnostics.append(f"memory operation failed: {type(exc).__name__}: {exc}")
                trace.append({"type": "memory_operation_error", "arm": "staged", "turn": turn, "iteration": iteration,
                              "stage": stage, "operation": operation, "error": arm.diagnostics[-1]})
        return progress

    def _execute_searches(self, arm: ArmResult, queries: Sequence[str], trace: JsonlTrace, turn: int, stage: str,
                          iteration: int) -> bool:
        if not queries:
            return False
        if not self.search_transports or self.source_loader is None:
            message = "Search unavailable: no configured transport or source loader; continue with existing sources."
            arm.diagnostics.append(message)
            arm.state.observations.append(message)
            trace.append({"type": "research_unavailable", "arm": "staged", "turn": turn, "stage": stage, "iteration": iteration,
                          "queries": list(queries)})
            return False
        search_state = arm.state.metadata.setdefault(
            "search_turn", {"turn": turn, "seen": set(), "seen_hit_ids": set(),
                            "seen_hit_urls": set(), "hits": {}, "fetch_counts": {},
                            "bound_noted": False}
        )
        if search_state.get("turn") != turn:
            search_state = {"turn": turn, "seen": set(), "seen_hit_ids": set(),
                            "seen_hit_urls": set(), "hits": {}, "fetch_counts": {},
                            "bound_noted": False}
            arm.state.metadata["search_turn"] = search_state
        search_state.setdefault("seen_hit_ids", set())
        search_state.setdefault("seen_hit_urls", set())
        search_state.setdefault("hits", {})
        search_state.setdefault("fetch_counts", {})
        seen = search_state["seen"]
        progress = False
        for query in queries:
            if self._cancel_requested(arm.state):
                break
            normalized = query.strip()
            if not normalized:
                continue
            if normalized in seen:
                trace.append({"type": "search_duplicate", "arm": "staged", "turn": turn,
                              "stage": stage, "iteration": iteration, "query": normalized})
                continue
            if len(seen) >= self.config.max_queries_per_turn:
                if not search_state["bound_noted"]:
                    message = (
                        f"Search stopped after {self.config.max_queries_per_turn} distinct queries; "
                        "continue to Answer with available evidence."
                    )
                    arm.state.observations.append(message)
                    trace.append({"type": "search_bound_reached", "arm": "staged", "turn": turn,
                                  "stage": stage, "iteration": iteration,
                                  "max_queries_per_turn": self.config.max_queries_per_turn})
                    search_state["bound_noted"] = True
                continue
            seen.add(normalized)
            query_new_hits = 0
            outcomes: list[str] = []
            fetches_used = 0
            query_catalog: list[dict[str, Any]] = []
            for transport in self.search_transports:
                if self._cancel_requested(arm.state):
                    break
                if hasattr(transport, "set_cancel_check"):
                    transport.set_cancel_check(lambda: self._cancel_requested(arm.state))
                backend = getattr(transport, "backend", "unknown")
                transport_version = getattr(
                    transport, "transport_version", getattr(transport, "package_version", "unknown")
                )
                started = time.monotonic()
                hits: list[Any] = []
                try:
                    hits = list(transport.search(normalized))[: self.config.max_results_per_transport]
                except Exception as exc:
                    error = f"{type(exc).__name__}: {exc}"
                    outcomes.append(f"{backend} failed ({error})")
                    arm.diagnostics.append(f"search {backend} failed: {error}")
                    trace.append({
                        "type": "search_attempt", "arm": "staged", "turn": turn, "stage": stage,
                        "iteration": iteration, "query": normalized, "transport_id": backend,
                        "transport_version": str(transport_version),
                        "latency_ms": round((time.monotonic() - started) * 1000, 3),
                        "result_count": 0, "external_calls": int(
                            getattr(transport, "last_external_calls", 1)
                        ), "status": "error", "error": error,
                        "diagnostics": list(getattr(transport, "last_errors", [])), "hits": [],
                    })
                    continue
                catalog = []
                for hit in hits:
                    result_id = search_result_id(str(backend), hit.url)
                    catalog.append({"result_id": result_id, "title": hit.title, "url": hit.url,
                                    "snippet": hit.snippet, "source": getattr(hit, "source", ""),
                                    "archived": "/archive/" in urlsplit(hit.url).path})
                    search_state["hits"][result_id] = {
                        "result_id": result_id, "hit": hit, "transport_id": str(backend),
                        "query": normalized,
                    }
                    if result_id not in search_state["seen_hit_ids"]:
                        search_state["seen_hit_ids"].add(result_id)
                    if hit.url not in search_state["seen_hit_urls"]:
                        search_state["seen_hit_urls"].add(hit.url)
                        query_new_hits += 1
                query_catalog.extend(catalog)
                status = "results" if hits else "empty"
                outcomes.append(f"{backend}: {status}")
                for detail in getattr(transport, "last_errors", []):
                    if isinstance(detail, str) and detail.strip():
                        diagnostic = f"search {backend}: {detail}"
                        if diagnostic not in arm.diagnostics:
                            arm.diagnostics.append(diagnostic)
                trace.append({
                    "type": "search_attempt", "arm": "staged", "turn": turn, "stage": stage,
                    "iteration": iteration, "query": normalized, "transport_id": backend,
                    "transport_version": str(transport_version),
                    "latency_ms": round((time.monotonic() - started) * 1000, 3),
                    "result_count": len(hits), "external_calls": int(
                        getattr(transport, "last_external_calls", 1)
                    ), "status": status,
                    "diagnostics": list(getattr(transport, "last_errors", [])),
                    "hits": catalog,
                })
                if hits and self.config.research_selection == "first_fetchable":
                    for item in catalog:
                        if fetches_used >= self.config.max_fetches_per_query:
                            break
                        fetches_used += 1
                        if self._fetch_result(arm, item["result_id"], trace, turn, stage, iteration,
                                              selector="first_fetchable"):
                            progress = True
                            break
                if self.config.research_mode == "fallback" and hits:
                    break
            if query_new_hits:
                catalog_text = json.dumps(query_catalog, ensure_ascii=False, sort_keys=True)
                if self.config.research_selection == "model_selected":
                    progress = True
                    arm.state.observations.append(
                        f"Search results for {normalized!r}: {catalog_text}. "
                        "Select only a listed current-turn result_id to fetch."
                    )
                else:
                    arm.state.observations.append(
                        f"Search results for {normalized!r}: {catalog_text}."
                    )
            elif outcomes:
                arm.state.observations.append(
                    f"Search produced no new results for {normalized!r} ({'; '.join(outcomes)})."
                )
        return progress

    def _execute_fetches(self, arm: ArmResult, result_ids: Sequence[str], trace: JsonlTrace,
                         turn: int, stage: str, iteration: int) -> bool:
        progress = False
        for result_id in result_ids:
            if self._cancel_requested(arm.state):
                break
            if self._fetch_result(arm, result_id, trace, turn, stage, iteration,
                                  selector="model_selected"):
                progress = True
        return progress

    def _fetch_result(self, arm: ArmResult, result_id: str, trace: JsonlTrace, turn: int,
                      stage: str, iteration: int, *, selector: str) -> bool:
        from .contracts import SourceInput

        search_state = arm.state.metadata.get("search_turn", {})
        entry = search_state.get("hits", {}).get(result_id)
        if selector != self.config.research_selection:
            message = (
                f"Rejected search result ID {result_id}: selection policy {selector!r} is not "
                f"enabled for this run."
            )
            arm.state.observations.append(message)
            arm.diagnostics.append(message)
            trace.append({"type": "source_fetch_rejected", "arm": "staged", "turn": turn,
                          "stage": stage, "iteration": iteration, "result_id": result_id,
                          "selector": selector, "reason": "selection_not_enabled"})
            return False
        if not isinstance(entry, dict):
            message = f"Rejected unknown or stale search result ID: {result_id}"
            arm.state.observations.append(message)
            arm.diagnostics.append(message)
            trace.append({"type": "source_fetch_rejected", "arm": "staged", "turn": turn,
                          "stage": stage, "iteration": iteration, "result_id": result_id,
                          "selector": selector, "reason": "unknown_or_stale"})
            return False
        hit = entry["hit"]
        backend = entry["transport_id"]
        query = entry["query"]
        fetch_counts = search_state.setdefault("fetch_counts", {})
        used = int(fetch_counts.get(query, 0))
        if used >= self.config.max_fetches_per_query:
            message = (
                f"Rejected search result ID {result_id}: fetch bound reached for query {query!r}."
            )
            arm.state.observations.append(message)
            arm.diagnostics.append(message)
            trace.append({"type": "source_fetch_rejected", "arm": "staged", "turn": turn,
                          "stage": stage, "iteration": iteration, "result_id": result_id,
                          "selector": selector, "query": query, "reason": "fetch_bound",
                          "max_fetches_per_query": self.config.max_fetches_per_query})
            return False
        existing = self._duplicate_source(arm.state.sources.values(), result_url=hit.url)
        if existing is not None:
            self._record_duplicate(trace, arm, turn, stage, iteration, result_id, hit.url,
                                   existing, "result_url")
            return False
        fetch_counts[query] = used + 1
        trace.append({"type": "source_fetch_selected", "arm": "staged", "turn": turn,
                      "stage": stage, "iteration": iteration, "result_id": result_id,
                      "selector": selector, "transport_id": backend, "url": hit.url})
        try:
            source = self.source_loader.load(SourceInput("discovered_url", hit.url, hit.title))
            if not source.text.strip():
                raise ValueError("loaded source had empty text")
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            arm.diagnostics.append(f"discovered source failed: {error}")
            arm.state.observations.append(f"Fetch failed for {result_id}: {error}")
            trace.append({"type": "discovered_source_error", "arm": "staged", "turn": turn,
                          "iteration": iteration, "stage": stage, "query": entry["query"],
                          "result_id": result_id, "transport_id": backend, "url": hit.url,
                          "error": error})
            return False
        duplicate = self._duplicate_source(
            arm.state.sources.values(), final_url=source.final_url, content_hash=source.sha256
        )
        if duplicate is not None:
            reason = "final_url" if source.final_url and (
                duplicate.final_url == source.final_url or duplicate.origin == source.final_url
            ) else "content_sha256"
            self._record_duplicate(trace, arm, turn, stage, iteration, result_id, hit.url,
                                   duplicate, reason, source=source)
            return False
        arm.state.sources[source.id] = source
        if source.id not in arm.state.discoveries:
            arm.state.discoveries.append(source.id)
        arm.state.observations.append(
            f"Fetched search result {result_id}: {source.name} ({source.final_url or source.origin})."
        )
        trace.append({"type": "discovered_source_loaded", "arm": "staged", "turn": turn,
                      "iteration": iteration, "stage": stage, "query": entry["query"],
                      "result_id": result_id, "transport_id": backend, "source_id": source.id,
                      "url": hit.url, "final_url": source.final_url, "origin": source.origin,
                      "sha256": source.sha256})
        return True

    @staticmethod
    def _duplicate_source(sources: Sequence[SourceRecord] | Any, *, result_url: str | None = None,
                          final_url: str | None = None, content_hash: str | None = None) -> SourceRecord | None:
        for source in sources:
            if result_url and result_url in {source.origin, source.final_url}:
                return source
            if final_url and final_url in {source.origin, source.final_url}:
                return source
            if content_hash and source.sha256 == content_hash:
                return source
        return None

    @staticmethod
    def _record_duplicate(trace: JsonlTrace, arm: ArmResult, turn: int, stage: str,
                          iteration: int, result_id: str, url: str, existing: SourceRecord,
                          reason: str, source: SourceRecord | None = None) -> None:
        message = f"Fetch duplicate for {result_id}: matched existing source {existing.id} by {reason}."
        arm.state.observations.append(message)
        trace.append({"type": "discovered_source_duplicate", "arm": "staged", "turn": turn,
                      "stage": stage, "iteration": iteration, "result_id": result_id,
                      "url": url, "final_url": source.final_url if source else None,
                      "sha256": source.sha256 if source else existing.sha256,
                      "existing_source_id": existing.id, "reason": reason})

    @staticmethod
    def _raw_memory(state: RunState) -> MemoryView:
        sections = [
            f"Source: {source.name}\n{source.text}" for source in state.sources.values() if source.text
        ]
        history = "\n\n".join(
            f"[{message.get('role', 'unknown')}]\n{message.get('content', '')}"
            for message in state.history
        )
        if history:
            sections.append(f"Stored conversation:\n{history}")
        return MemoryView(content="\n\n".join(sections), included_source_ids=tuple(state.sources))

    def _cancel_requested(self, state: RunState) -> bool:
        return bool(self.cancel_check and self.cancel_check()) or state.metadata.get("cancel_requested") is True

    def _record_model_call(self, arm: ArmResult, trace: JsonlTrace, turn: int, stage: str,
                           model: _ObservedModel) -> bool:
        """Preserve per-call resources for later turn deltas and diagnostics."""
        call = model.take_last_call()
        if call is None:
            return False
        metrics = dict(call.get("metrics", {}) or {})
        arm.calls += 1
        total_tokens = metrics.get("total_tokens", metrics.get("tokens"))
        if isinstance(total_tokens, (int, float)):
            arm.tokens = (arm.tokens or 0.0) + float(total_tokens)
        elif any(isinstance(metrics.get(key), (int, float)) for key in ("input_tokens", "output_tokens")):
            arm.tokens = (arm.tokens or 0.0) + sum(
                float(metrics[key]) for key in ("input_tokens", "output_tokens")
                if isinstance(metrics.get(key), (int, float))
            )
        for key in ("cost", "estimated_cost", "cost_usd"):
            if isinstance(metrics.get(key), (int, float)):
                arm.cost = (arm.cost or 0.0) + float(metrics[key])
                break
        trace.append({
            "type": "model_call", "arm": arm.arm, "turn": turn, "stage": stage,
            "provider": {"provider": model.choice.provider, "model": model.choice.model,
                         "effort": model.choice.effort},
            "messages": call.get("messages", []), "schema": call.get("schema"),
            "raw_output": call.get("raw_output"),
            "metrics": metrics, "diagnostics": call.get("diagnostics", []),
        })
        return True

    @staticmethod
    def _finish_stage(arm: ArmResult, answer: str | None, raw_output: str | None, trace: JsonlTrace,
                      turn: int, stage: str) -> None:
        candidate = answer if isinstance(answer, str) else raw_output
        if candidate and candidate.strip():
            arm.answer = candidate
            arm.state.final_answer = candidate
            arm.state.history.append({"role": "assistant", "content": candidate})
            trace.append({"type": "answer", "arm": arm.arm, "turn": turn, "stage": stage, "text": candidate})

    @staticmethod
    def _complete_arm(arm: ArmResult, trace: JsonlTrace, turn: int) -> None:
        arm.status = "answered" if arm.answer and arm.answer.strip() else "no_answer"
        trace.append({"type": "arm_finished", "arm": arm.arm, "turn": turn, "status": arm.status,
                      "calls": arm.calls, "latency_ms": round(arm.latency_ms, 3),
                      "tokens": arm.tokens, "cost": arm.cost,
                      "diagnostics": arm.diagnostics})
