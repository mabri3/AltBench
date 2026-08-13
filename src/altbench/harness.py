"""Concurrent, isolated Raw-versus-Staged execution for the first AltBench demo."""

from __future__ import annotations

import concurrent.futures
import threading
import time
import tomllib
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from collections.abc import Callable
from typing import Any, Mapping, Sequence

from .contracts import MemoryOperation, MemoryStrategy, MemoryView, RunState, SourceRecord, StageContext
from .stages import AnswerStage, build_stages
from .trace import JsonlTrace


@dataclass(frozen=True)
class HarnessConfig:
    stages: tuple[str, ...] = ("analyze", "research", "answer")
    memory_strategy: str = "lexical_tools"
    memory_settings: Mapping[str, Any] = field(default_factory=dict)
    research_settings: Mapping[str, Any] = field(default_factory=dict)


def parse_harness_toml(text: str) -> HarnessConfig:
    """Parse only the small stage/memory configuration surface used by this demo."""
    try:
        config = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        raise ValueError(f"Harness TOML needs fixing: {exc}") from exc
    names = config.get("stages", ["analyze", "research", "answer"])
    if not isinstance(names, list) or not names or not all(isinstance(name, str) for name in names):
        raise ValueError("Harness TOML `stages` must be a non-empty list of stage names")
    memory = config.get("memory", {})
    research = config.get("research", {})
    if not isinstance(memory, dict) or not isinstance(research, dict):
        raise ValueError("Harness TOML `[memory]` and `[research]` settings must be tables")
    strategy = memory.get("strategy", "lexical_tools")
    if not isinstance(strategy, str) or not strategy:
        raise ValueError("Harness TOML `memory.strategy` must be a non-empty name")
    parsed = HarnessConfig(tuple(names), strategy, dict(memory), dict(research))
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

    unknown = [name for name in config.stages if name not in STAGE_REGISTRY]
    if unknown:
        raise ValueError(f"unknown configured stage: {unknown[0]}")
    build_memory_strategy(config)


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
        source_loader: Any | None = None,
        model_factory: Callable[[], Any] | None = None,
        raw_model: Any | None = None,
        staged_model: Any | None = None,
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
        self.trace_root = Path(trace_root)
        self.search_transport = search_transport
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
            "stages": list(self.config.stages), "source_ids": sorted(source_map),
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
        run.trace.append({"type": "turn_finished", "turn": run.turn, "broadcast_id": shared_id,
                          "raw_status": run.raw.status, "staged_status": run.staged.status})

    def _run_raw(self, arm: ArmResult, trace: JsonlTrace, turn: int) -> None:
        started = time.monotonic()
        memory = self._raw_memory(arm.state)
        try:
            result = AnswerStage(self.raw_model).run(StageContext(
                name="answer", prompt=self.prompts.get("core", ""), run_state=arm.state, memory=memory,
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
            ))
            self._record_model_call(arm, trace, turn, "answer", self.staged_model)
            trace.append({"type": "stage_output", "arm": "staged", "turn": turn, "stage": "answer",
                          "iteration": "timeout_answer", "raw_output": result.raw_output,
                          "notes": list(result.notes), "ignored_requested_work": bool(
                              result.memory_operations or result.search_queries)})
            arm.state.notes.extend(result.notes)
            self._finish_stage(arm, result.final_answer, result.raw_output, trace, turn, "answer")
        except Exception as exc:
            self._record_model_call(arm, trace, turn, "answer", self.staged_model)
            arm.diagnostics.append(f"timeout answer failed: {type(exc).__name__}: {exc}")
            trace.append({"type": "stage_error", "arm": "staged", "turn": turn, "stage": "answer",
                          "iteration": "timeout_answer", "error": arm.diagnostics[-1]})

    def _run_staged(self, arm: ArmResult, trace: JsonlTrace, turn: int) -> None:
        started = time.monotonic()
        timeout_seconds = self._emergency_timeout_seconds()
        deadline = started + timeout_seconds
        timed_out = False
        cancelled = False
        try:
            stages = build_stages(self.config.stages, self.staged_model)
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
            while True:
                if self._cancel_requested(arm.state) and stage.name != "answer":
                    cancelled = True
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
                prompt = self.prompts.get(stage.name, self.prompts.get("core", ""))
                if stage.name == "answer":
                    prompt = self.prompts.get("core", prompt)
                try:
                    stage_result = stage.run(StageContext(stage.name, prompt, arm.state, view))
                    self._record_model_call(arm, trace, turn, stage.name, self.staged_model)
                    trace.append({"type": "stage_output", "arm": "staged", "turn": turn,
                                  "stage": stage.name, "iteration": iteration,
                                  "raw_output": stage_result.raw_output, "notes": list(stage_result.notes)})
                    arm.state.notes.extend(stage_result.notes)
                    requested_work = bool(stage_result.memory_operations or stage_result.search_queries)
                    self._execute_memory_operations(arm, stage_result.memory_operations, trace, turn, stage.name, iteration)
                    self._execute_searches(arm, stage_result.search_queries, trace, turn, stage.name, iteration)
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
                    if not requested_work:
                        if stage.name == "answer":
                            self._finish_stage(arm, stage_result.final_answer, stage_result.raw_output, trace, turn, stage.name)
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
        arm.latency_ms += (time.monotonic() - started) * 1000
        self._complete_arm(arm, trace, turn)

    def _execute_memory_operations(self, arm: ArmResult, operations: Sequence[MemoryOperation], trace: JsonlTrace,
                                   turn: int, stage: str, iteration: int) -> None:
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
                if result.content:
                    source_ids = ", ".join(result.source_ids) or "no source id"
                    arm.state.notes.append(
                        f"Memory {operation.action} ({source_ids}): {result.content[:limit]}"
                    )
                trace.append({"type": "memory_operation", "arm": "staged", "turn": turn, "stage": stage, "iteration": iteration,
                              "operation": operation, "content": result.content,
                              "source_ids": list(result.source_ids), "elapsed_ms": result.elapsed_ms})
            except Exception as exc:
                arm.diagnostics.append(f"memory operation failed: {type(exc).__name__}: {exc}")
                trace.append({"type": "memory_operation_error", "arm": "staged", "turn": turn, "iteration": iteration,
                              "stage": stage, "operation": operation, "error": arm.diagnostics[-1]})

    def _execute_searches(self, arm: ArmResult, queries: Sequence[str], trace: JsonlTrace, turn: int, stage: str,
                          iteration: int) -> None:
        if not queries:
            return
        if self.search_transport is None or self.source_loader is None:
            arm.diagnostics.append("research requested discovery but search or source loading is unavailable")
            trace.append({"type": "research_unavailable", "arm": "staged", "turn": turn, "stage": stage, "iteration": iteration,
                          "queries": list(queries)})
            return
        from .contracts import SourceInput
        for query in queries:
            if self._cancel_requested(arm.state):
                break
            try:
                hits = self.search_transport.search(query)
                trace.append({"type": "search", "arm": "staged", "turn": turn, "stage": stage, "iteration": iteration,
                              "query": query, "backend": getattr(self.search_transport, "backend", "unknown"),
                              "hits": [{"title": hit.title, "url": hit.url, "snippet": hit.snippet} for hit in hits]})
            except Exception as exc:
                arm.diagnostics.append(f"search failed: {type(exc).__name__}: {exc}")
                trace.append({"type": "search_error", "arm": "staged", "turn": turn, "stage": stage, "iteration": iteration,
                              "query": query, "error": arm.diagnostics[-1]})
                continue
            for hit in hits:
                if self._cancel_requested(arm.state):
                    break
                try:
                    source = self.source_loader.load(SourceInput("discovered_url", hit.url, hit.title))
                    if not source.text.strip():
                        raise ValueError("loaded source had empty text")
                    arm.state.sources[source.id] = source
                    arm.state.discoveries.append(source.id)
                    arm.state.notes.append(f"Loaded discovered source {source.id}: {source.name} ({source.final_url or source.origin})")
                    trace.append({"type": "discovered_source_loaded", "arm": "staged", "turn": turn, "iteration": iteration,
                                  "stage": stage, "source_id": source.id, "final_url": source.final_url,
                                  "origin": source.origin, "sha256": source.sha256})
                except Exception as exc:
                    arm.diagnostics.append(f"discovered source failed: {type(exc).__name__}: {exc}")
                    trace.append({"type": "discovered_source_error", "arm": "staged", "turn": turn, "iteration": iteration,
                                  "stage": stage, "url": hit.url, "error": arm.diagnostics[-1]})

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

    @staticmethod
    def _cancel_requested(state: RunState) -> bool:
        return state.metadata.get("cancel_requested") is True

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
