"""Loopback JSON API for the first AltBench browser demo."""

from __future__ import annotations

import concurrent.futures
import copy
import hashlib
import json
import subprocess
import threading
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from types import MappingProxyType
from typing import Any, Callable, Mapping

from fastapi import Body, FastAPI, HTTPException
from fastapi.responses import PlainTextResponse, Response

from .contracts import ModelChoice, RunState, SourceInput
from .harness import ArmResult, BenchmarkRun, ExperimentHarness, build_memory_strategy, parse_harness_toml
from .history import RUN_ID, RunHistoryStore
from .judge import BlindedJudge
from .memory import PluginMemoryStrategy
from .plugins import (
    ActiveSourceLoader,
    PluginCatalog,
    PluginSearchTransport,
    resolve_plugins,
)
from .providers import model_client_factory, provider_options
from .search import build_search_transports
from .sources import DirectSourceLoader
from .stages import build_stages
from .trace import JsonlTrace
from .workspace import parse_workspace_settings


STARTER_QUESTION = (
    "We’re launching an automated prequalification flow that uses credit-report and "
    "bank-transaction data. If the system declines an applicant or offers a smaller loan "
    "than requested, what notices and specific reasons must we provide under Regulation B, "
    "and how quickly must we provide them?"
)
STARTER_SOURCES = [
    {"kind": "url", "value": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/"},
    {"kind": "url", "value": "https://www.consumerfinance.gov/rules-policy/regulations/1002/2/"},
]
DEFAULT_MODEL = {
    "provider": "chatgpt",
    "model": "gpt-5.6-luna",
    "effort": "medium",
}
PROMPT_NAMES = ("core", "analyze", "research", "judge")
PROMPT_FILES = {
    "core": "core-v2.md",
    "analyze": "analyze.md",
    "research": "research.md",
    "judge": "judge.md",
}


class PromptStore:
    def __init__(self, root: Path) -> None:
        self.root = root
        self._lock = threading.RLock()
        with self._lock:
            self._values = self._load()
        # Startup must fail clearly if the checked-in starter is invalid.
        _validate_harness(self._values["harness"])

    def _load(self) -> dict[str, str]:
        values: dict[str, str] = {}
        for name in PROMPT_NAMES:
            path = self.root / "prompts" / PROMPT_FILES[name]
            if name == "core" and not path.exists():
                path = self.root / "prompts" / "core.md"
            values[name] = path.read_text(encoding="utf-8")
        values["harness"] = (self.root / "config" / "harness.toml").read_text(encoding="utf-8")
        return values

    def values(self) -> dict[str, str]:
        with self._lock:
            return dict(self._values)

    def save(self, supplied: Mapping[str, Any]) -> dict[str, str]:
        values = _prompt_files(supplied)
        # Validate before changing any in-memory or on-disk value. This is what
        # keeps the last valid TOML active when the editor contains an error.
        with self._lock:
            _validate_harness(values["harness"])
            for name in PROMPT_NAMES:
                (self.root / "prompts" / PROMPT_FILES[name]).write_text(
                    values[name], encoding="utf-8"
                )
            (self.root / "config" / "harness.toml").write_text(values["harness"], encoding="utf-8")
            self._values = values
            return dict(self._values)

    def refresh_unchanged(
        self, supplied: Mapping[str, Any], baseline: Mapping[str, Any] | None = None
    ) -> dict[str, str]:
        """Pick up direct file edits while preserving unsaved browser edits."""
        values = _prompt_files(supplied)
        base = _prompt_files(baseline) if baseline is not None else None
        with self._lock:
            disk = self._load()
            for name in (*PROMPT_NAMES, "harness"):
                unchanged = values[name] == (base[name] if base is not None else self._values[name])
                if unchanged:
                    values[name] = disk[name]
            self._values = dict(disk)
        return values


@dataclass
class RunEntry:
    run: BenchmarkRun
    judge_prompt: str
    condition: Mapping[str, Any]
    harness: ExperimentHarness | None = None
    evaluation: dict[str, Any] = field(default_factory=lambda: {"status": "idle"})
    evaluations: list[dict[str, Any]] = field(default_factory=list)
    resource_at_evaluation: dict[str, dict[str, float | None]] = field(default_factory=dict)
    action_running: bool = True
    run_diagnostics: list[str] = field(default_factory=list)
    cancel_signal: threading.Event = field(default_factory=threading.Event)
    published_snapshot: Mapping[str, Any] = field(default_factory=dict)
    lock: threading.RLock = field(default_factory=threading.RLock)


def _prompt_files(value: Mapping[str, Any]) -> dict[str, str]:
    result: dict[str, str] = {}
    for name in (*PROMPT_NAMES, "harness"):
        item = value.get(name)
        if not isinstance(item, str):
            raise ValueError(f"{name} must be text")
        result[name] = item
    return result


def _validate_harness(text: str) -> Any:
    """Validate syntax and the two constructible first-demo extension seams."""
    config = parse_harness_toml(text)
    try:
        build_memory_strategy(config)
        if config.stages != ("builtin:workspace",):
            build_stages(
                config.stages,
                object(),
                {name: "" for name in config.stages if name.startswith("plugin:")},
            )
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Harness configuration needs fixing: {exc}") from exc
    return config


def _discover_providers() -> list[dict[str, Any]]:
    """Best-effort live catalogs without allowing one provider to break bootstrap."""
    from playmaker.provider_models import query_provider_models
    from .providers import _provider_settings, _resolve_selected_provider

    options = provider_options()
    settings = _provider_settings()
    results: dict[str, list[str]] = {}

    def query(name: str) -> tuple[str, list[str]]:
        configured = settings.get(name, {})
        fallbacks = [str(configured["model"])] if configured.get("model") else []
        if configured.get("fixed_model_catalog"):
            return name, fallbacks
        try:
            resolved = _resolve_selected_provider(configured)
            return name, query_provider_models(resolved)
        except Exception:
            return name, fallbacks

    pool = concurrent.futures.ThreadPoolExecutor(max_workers=min(8, max(1, len(options))))
    futures = [pool.submit(query, option["name"]) for option in options]
    done, _ = concurrent.futures.wait(futures, timeout=20)
    for future in done:
        try:
            name, models = future.result()
            results[name] = models
        except Exception:
            continue
    pool.shutdown(wait=False, cancel_futures=True)
    catalog = []
    for option in options:
        models = list(dict.fromkeys(results.get(option["name"], [])))
        if option["name"] == DEFAULT_MODEL["provider"] and DEFAULT_MODEL["model"] not in models:
            models.insert(0, DEFAULT_MODEL["model"])
        catalog.append({"name": option["name"], "models": models, "efforts": option["efforts"]})
    if not any(item["name"] == DEFAULT_MODEL["provider"] for item in catalog):
        catalog.append({"name": DEFAULT_MODEL["provider"], "models": [DEFAULT_MODEL["model"]],
                        "efforts": [DEFAULT_MODEL["effort"]]})
    return catalog


def _artifact_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _app_revision(project_root: Path) -> dict[str, str | bool | None]:
    """Read Git revision evidence without making Git a run dependency."""
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=project_root, capture_output=True,
            text=True, check=True, timeout=5,
        ).stdout.strip()
        dirty = bool(subprocess.run(
            ["git", "status", "--porcelain"], cwd=project_root, capture_output=True,
            text=True, check=True, timeout=5,
        ).stdout)
        return {"git_commit": commit or None, "worktree_dirty": dirty}
    except (OSError, subprocess.SubprocessError):
        return {"git_commit": None, "worktree_dirty": None}


def _frozen_condition(choice: ModelChoice, config: Any) -> Mapping[str, Any]:
    """Capture the effective experiment condition once, before run setup begins."""
    memory_policy = (
        "full source text"
        if config.memory_strategy == "full_context"
        else "catalog plus list/search/read"
    )
    condition = {
        "provider": choice.provider,
        "model": choice.model,
        "effort": choice.effort,
        "memory_strategy": config.memory_strategy,
        "memory_policy": memory_policy,
        "research_transports": tuple(config.search_transports),
        "research_selection": str(
            config.research_settings.get("selection", "first_fetchable")
        ),
        "carry_stage_notes": config.carry_stage_notes,
        "stages": tuple(config.stages),
    }
    if config.stages == ("builtin:workspace",):
        condition["workspace"] = asdict(parse_workspace_settings(config.workspace_settings))
    return MappingProxyType(condition)


def _persist_discoveries(run: BenchmarkRun, *, turn: int) -> None:
    """Keep discovered full text replayable outside the in-memory source store."""
    for index, source_id in enumerate(run.staged.state.discoveries):
        source = run.staged.state.sources.get(source_id)
        if source is None:
            continue
        name = f"discovered-source-{index}-{source.sha256[:12]}.txt"
        path = run.trace.run_dir / name
        if not path.exists():
            run.trace.write_artifact(name, source.text)


def _arm_snapshot(arm: ArmResult) -> dict[str, Any]:
    result = {
        "status": arm.status,
        "messages": [dict(item) for item in arm.state.history],
        "calls": arm.calls,
        "latency_ms": round(arm.latency_ms, 3),
        "tokens": arm.tokens,
        "cost": arm.cost,
        "diagnostics": list(arm.diagnostics),
    }
    if arm.answer:
        result["answer"] = arm.answer
    return result


def _published_value(entry: RunEntry) -> dict[str, Any]:
    trace_summary = entry.run.trace.summary()
    return {
        "run_id": entry.run.run_id,
        "turn": entry.run.turn,
        "condition": dict(entry.condition),
        "raw": _arm_snapshot(entry.run.raw),
        "staged": _arm_snapshot(entry.run.staged),
        "evaluation": dict(entry.evaluation),
        "action_running": entry.action_running,
        "diagnostics": list(entry.run_diagnostics),
        **trace_summary,
    }


def _publish(
    entry: RunEntry,
    completed_arm: ArmResult | None = None,
    *,
    preserve_arms: bool = False,
) -> None:
    """Freeze one complete API DTO after a lifecycle boundary."""
    with entry.lock:
        if (completed_arm is None and not preserve_arms) or not entry.published_snapshot:
            value = _published_value(entry)
        else:
            value = copy.deepcopy(dict(entry.published_snapshot))
            current = _published_value(entry)
            for name in ("run_id", "turn", "condition", "evaluation", "action_running", "diagnostics",
                         "event_count", "recent_events", "trace_errors"):
                value[name] = current[name]
            if completed_arm is not None:
                value[completed_arm.arm] = _arm_snapshot(completed_arm)
        entry.published_snapshot = MappingProxyType(copy.deepcopy(value))


def _snapshot(entry: RunEntry) -> dict[str, Any]:
    with entry.lock:
        if not entry.published_snapshot:
            _publish(entry)
        return copy.deepcopy(dict(entry.published_snapshot))


def _plain_error(status: int, message: str) -> HTTPException:
    # The application exception handler below intentionally makes operator
    # validation failures plain text instead of FastAPI's nested detail JSON.
    return HTTPException(status_code=status, detail=message)


def create_app(
    *,
    root: str | Path | None = None,
    trace_root: str | Path | None = None,
    model_factory_builder: Callable[[ModelChoice], Callable[[], Any]] = model_client_factory,
    source_loader_factory: Callable[[], Any] = DirectSourceLoader,
    search_transport_factory: Callable[[], Any] | None = None,
    judge_factory: Callable[[], Any] = BlindedJudge,
    providers_factory: Callable[[], list[dict[str, Any]]] = _discover_providers,
    reasoning_store_root: Path | None = None,
    fixture_mode: bool = False,
) -> FastAPI:
    project_root = Path(root) if root is not None else Path(__file__).resolve().parents[2]
    runs_root = Path(trace_root) if trace_root is not None else project_root / ".altbench" / "runs"
    annotations_path = (
        project_root / ".altbench" / "run-history.json"
        if trace_root is None else Path(trace_root).parent / "run-history.json"
    )
    history_store = RunHistoryStore(runs_root, annotations_path, project_root)
    prompts = PromptStore(project_root)
    from .reasoning.api import ChatSkills
    chat_skills = ChatSkills(project_root, reasoning_store_root)
    plugin_catalog = PluginCatalog(project_root / "plugins")
    entries: dict[str, RunEntry] = {}
    entries_lock = threading.Lock()
    provider_cache: list[dict[str, Any]] | None = None
    provider_lock = threading.Lock()

    app = FastAPI(title="AltBench", docs_url=None, redoc_url=None)

    @app.exception_handler(HTTPException)
    async def plain_http_error(_request: Any, exc: HTTPException) -> PlainTextResponse:
        return PlainTextResponse(str(exc.detail), status_code=exc.status_code)

    def providers() -> list[dict[str, Any]]:
        nonlocal provider_cache
        with provider_lock:
            if provider_cache is None:
                provider_cache = providers_factory()
            return [dict(item) for item in provider_cache]

    def bootstrap() -> dict[str, Any]:
        return {
            "question": STARTER_QUESTION,
            "sources": list(STARTER_SOURCES),
            "model": dict(DEFAULT_MODEL),
            "providers": providers(),
            "prompts": prompts.values(),
            "reasoning": chat_skills.catalog(),
            "fixture_mode": fixture_mode,
        }

    def entry_for(run_id: str) -> RunEntry:
        with entries_lock:
            entry = entries.get(run_id)
        if entry is None:
            raise _plain_error(404, "Run not found.")
        return entry

    @app.get("/api/bootstrap")
    def get_bootstrap() -> dict[str, Any]:
        return bootstrap()

    @app.get("/api/history")
    def get_history() -> dict[str, Any]:
        return history_store.read()

    @app.patch("/api/history/{run_id}/turns/{turn}")
    def update_history(run_id: str, turn: int, body: dict[str, Any] = Body(...)) -> dict[str, Any]:
        allowed = {"excluded", "exclusion_reason", "operator_note"}
        unknown = sorted(set(body) - allowed)
        if unknown:
            raise _plain_error(400, f"Unknown history field: {unknown[0]}.")
        if not RUN_ID.fullmatch(run_id):
            raise _plain_error(400, "Run ID must be 32 lowercase hexadecimal characters.")
        if turn < 0:
            raise _plain_error(400, "Turn must be zero or greater.")
        if "excluded" in body and not isinstance(body["excluded"], bool):
            raise _plain_error(400, "excluded must be true or false.")
        for name in ("exclusion_reason", "operator_note"):
            if name in body and not isinstance(body[name], str):
                raise _plain_error(400, f"{name} must be text.")
            if isinstance(body.get(name), str) and len(body[name]) > 2_000:
                raise _plain_error(400, f"{name} must be 2,000 characters or fewer.")
        if body.get("excluded") is True and not (
            isinstance(body.get("exclusion_reason"), str) and body["exclusion_reason"].strip()
        ):
            raise _plain_error(400, "Add an exclusion reason before excluding this observation.")
        try:
            return history_store.update(run_id, turn, body)
        except KeyError as exc:
            raise _plain_error(404, "History observation not found.") from exc

    @app.get("/api/history.csv")
    def get_history_csv(include_excluded: bool = False) -> Response:
        return Response(
            history_store.csv_text(include_excluded=include_excluded),
            media_type="text/csv; charset=utf-8",
            headers={"Content-Disposition": 'attachment; filename="altbench-run-history.csv"'},
        )

    @app.post("/api/prompts")
    def save_prompts(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
        try:
            prompts.save(body)
        except ValueError as exc:
            raise _plain_error(400, str(exc)) from exc
        return bootstrap()

    @app.post("/api/runs")
    def start_run(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
        question = body.get("question")
        if not isinstance(question, str) or not question.strip():
            raise _plain_error(400, "Add a non-empty question before starting a run.")
        model_value = body.get("model")
        if not isinstance(model_value, Mapping):
            raise _plain_error(400, "Choose a provider and model before starting a run.")
        try:
            choice = ModelChoice(
                provider=str(model_value.get("provider", "")).strip(),
                model=str(model_value.get("model", "")).strip(),
                effort=str(model_value.get("effort", "default")).strip() or "default",
            )
            if not choice.provider or not choice.model:
                raise ValueError("provider and model must be non-empty")
            supplied_prompts = prompts.refresh_unchanged(
                body.get("prompts", prompts.values()), body.get("prompt_baseline")
            )
        except ValueError as exc:
            raise _plain_error(400, str(exc)) from exc
        try:
            selected_skill = chat_skills.resolve(body.get("reasoning_selection"), choice)
        except (ValueError, FileNotFoundError) as exc:
            raise _plain_error(400, str(exc)) from exc
        active_harness = supplied_prompts["harness"]
        try:
            config = _validate_harness(active_harness)
        except ValueError as exc:
            raise _plain_error(400, str(exc)) from exc
        try:
            # Manifest discovery is deliberately repeated for every run. This
            # makes a newly delivered ready plugin visible without restarting.
            resolve_plugins(
                plugin_catalog,
                stage_refs=config.stages,
                source_refs=config.source_loaders,
                transport_refs=config.search_transports,
                retriever_refs=config.retrievers,
                reranker_ref=config.reranker,
                configured_settings=config.plugin_settings,
            )
        except ValueError as exc:
            raise _plain_error(400, f"Harness configuration needs fixing: {exc}") from exc
        source_values = body.get("sources", [])
        if not isinstance(source_values, list):
            raise _plain_error(400, "Sources must be a list.")
        source_inputs: list[SourceInput] = []
        try:
            for value in source_values:
                if not isinstance(value, Mapping) or value.get("kind") not in {"url", "local_text", "local_document"}:
                    raise ValueError("Each source must be a web URL, local text file, PDF, or DOCX.")
                source_inputs.append(SourceInput(
                    kind=value["kind"], value=str(value.get("value", "")),
                    name=str(value["name"]) if value.get("name") is not None else None,
                    media_type=str(value["media_type"]) if value.get("media_type") is not None else None,
                ))
        except ValueError as exc:
            raise _plain_error(400, str(exc)) from exc

        app_revision = _app_revision(project_root)
        run_id = uuid.uuid4().hex
        trace = JsonlTrace(runs_root / run_id)
        raw_state = RunState(run_id=run_id, arm="raw", question=question.strip(), sources={})
        staged_state = RunState(run_id=run_id, arm="staged", question=question.strip(), sources={})
        run = BenchmarkRun(
            run_id, trace,
            ArmResult("raw", raw_state, status="running"),
            ArmResult("staged", staged_state, status="running"),
        )
        entry = RunEntry(
            run=run,
            judge_prompt=supplied_prompts["judge"],
            condition=_frozen_condition(choice, config),
        )
        if selected_skill:
            entry.condition = MappingProxyType({**entry.condition, "reasoning_skill": {
                key: value for key, value in selected_skill.items() if key != "text"
            }})
            trace.write_artifact("reasoning-skill.json", json.dumps(selected_skill, indent=2))
        _publish(entry)
        with entries_lock:
            entries[run_id] = entry

        # Freeze operator-controlled material before any candidate call. Source
        # contents are added to this snapshot after their best-effort load and
        # before either arm receives them.
        for name in PROMPT_NAMES:
            trace.write_artifact(f"prompt-{name}.md", supplied_prompts[name])
        trace.write_artifact("harness.toml", active_harness)
        trace.append({"type": "run_requested", "run_id": run_id, "question": question.strip(),
                      "fixture": fixture_mode,
                      "model": asdict(choice), "prompt_hashes": {
                          name: _artifact_hash(supplied_prompts[name]) for name in (*PROMPT_NAMES, "harness")
                      }})
        def worker() -> None:
            try:
                resolved_plugins = resolve_plugins(
                    plugin_catalog,
                    stage_refs=config.stages,
                    source_refs=config.source_loaders,
                    transport_refs=config.search_transports,
                    retriever_refs=config.retrievers,
                    reranker_ref=config.reranker,
                    configured_settings=config.plugin_settings,
                    trace=trace,
                )
                frozen_plugins = resolved_plugins.frozen()
                trace.write_artifact("plugins.json", json.dumps(frozen_plugins, indent=2))
                for plugin in frozen_plugins:
                    trace.append({"type": "plugin_resolved", "plugin": plugin})
                loader = ActiveSourceLoader(
                    source_loader_factory(), config.source_loaders, resolved_plugins.source_loaders,
                    cancel_check=lambda: entry.cancel_signal.is_set() or (
                        raw_state.metadata.get("cancel_requested") is True
                        or staged_state.metadata.get("cancel_requested") is True
                    ),
                )
                loaded = {}
                failures = []
                for index, source_input in enumerate(source_inputs):
                    try:
                        source = loader.load(source_input)
                        loaded[source.id] = source
                        trace.write_artifact(f"starting-source-{index}.txt", source.text)
                        trace.append({"type": "starting_source_loaded", "source": asdict(source)})
                    except Exception as exc:
                        failure = f"{type(exc).__name__}: {exc}"
                        failures.append({"input": asdict(source_input), "error": failure})
                        entry.run_diagnostics.append(f"starting source failed: {failure}")
                        trace.append({"type": "starting_source_error", "input": asdict(source_input),
                                      "error": failure})
                snapshot_value = {
                    "run_id": run_id, "question": question.strip(), "model": asdict(choice),
                    "app_revision": app_revision,
                    "prompts": {name: {"sha256": _artifact_hash(supplied_prompts[name])}
                                for name in PROMPT_NAMES},
                    "harness": {"text": active_harness, "sha256": _artifact_hash(active_harness)},
                    "research": {
                        "search_transports": list(config.search_transports),
                        "mode": config.research_mode,
                        "selection": entry.condition["research_selection"],
                        "max_queries_per_turn": config.max_queries_per_turn,
                        "max_results_per_transport": config.max_results_per_transport,
                        "max_fetches_per_query": config.max_fetches_per_query,
                        "max_iterations_per_stage": config.max_iterations_per_stage,
                    },
                    "stage_notes": {"carry": config.carry_stage_notes},
                    "workspace": (asdict(parse_workspace_settings(config.workspace_settings))
                                  if config.stages == ("builtin:workspace",) else None),
                    "sources": [asdict(source) for source in loaded.values()],
                    "source_failures": failures,
                    "plugins": frozen_plugins,
                    "reasoning_skill": selected_skill,
                }
                trace.write_artifact("starting-snapshot.json", json.dumps(snapshot_value, indent=2))
                raw_state.sources = dict(loaded)
                staged_state.sources = dict(loaded)
                builtin_transport_ids = [
                    item.split(":", 1)[1] if item.startswith("builtin:") else item
                    for item in config.search_transports if not item.startswith("plugin:")
                ]
                selected_transports = (
                    [] if search_transport_factory is not None
                    else build_search_transports(
                        builtin_transport_ids,
                        max_results=config.max_results_per_transport,
                    )
                )
                plugin_transports = {
                    f"plugin:{item.manifest.id}": PluginSearchTransport(item)
                    for item in resolved_plugins.research_transports
                }
                builtin_by_id = {
                    f"builtin:{getattr(item, 'backend', '')}": item for item in selected_transports
                }
                ordered_transports = [search_transport_factory()] if search_transport_factory is not None else []
                if search_transport_factory is None:
                    for reference in config.search_transports:
                        selected = plugin_transports.get(reference) or builtin_by_id.get(reference)
                        if selected is None and reference == "official_federal":
                            selected = builtin_by_id.get("builtin:official_federal")
                        if selected is not None:
                            ordered_transports.append(selected)
                base_memory = build_memory_strategy(config)
                memory = (
                    PluginMemoryStrategy(
                        base=base_memory,
                        retrievers=tuple(resolved_plugins.retrievers),
                        include_builtin_lexical="builtin:lexical" in config.retrievers,
                        reranker=resolved_plugins.reranker,
                        max_context_chars=int(config.memory_settings.get("max_context_chars", 18_000)),
                    )
                    if resolved_plugins.retrievers or resolved_plugins.reranker is not None
                    else base_memory
                )
                harness = ExperimentHarness(
                    prompts=supplied_prompts,
                    config=config,
                    memory=memory,
                    trace_root=runs_root,
                    model_factory=model_factory_builder(choice),
                    search_transports=ordered_transports,
                    source_loader=loader,
                    plugin_prompts=resolved_plugins.prompt_stages,
                    on_arm_complete=lambda arm: _publish(entry, arm),
                    cancel_check=entry.cancel_signal.is_set,
                    reasoning_skill=selected_skill,
                )
                entry.harness = harness
                trace.append({"type": "run_started", "run_id": run_id, "question": question.strip(),
                              "model": asdict(choice), "memory": {"strategy": config.memory_strategy,
                              **dict(config.memory_settings)}, "stages": list(config.stages),
                              "research": snapshot_value["research"],
                              "stage_notes": snapshot_value["stage_notes"],
                              "workspace": snapshot_value["workspace"],
                              "source_ids": sorted(loaded)})
                harness._run_pair(run, message=question.strip(), initial=True)
                _persist_discoveries(run, turn=0)
                for arm in (run.raw, run.staged):
                    if arm.answer:
                        trace.write_artifact(f"answer-{arm.arm}-turn-0.md", arm.answer)
            except Exception as exc:
                message = f"Run setup failed: {type(exc).__name__}: {exc}"
                for arm in (run.raw, run.staged):
                    if arm.status == "running":
                        arm.status = "no_answer"
                        arm.diagnostics.append(message)
                trace.append({"type": "run_setup_error", "error": message})
            finally:
                with entry.lock:
                    entry.action_running = False
                _publish(entry)

        threading.Thread(target=worker, name=f"altbench-run-{run_id[:8]}", daemon=True).start()
        return _snapshot(entry)

    @app.get("/api/reasoning/skills")
    def reasoning_skills() -> dict[str, Any]:
        return chat_skills.catalog()

    @app.post("/api/reasoning/drafts")
    def save_reasoning_draft(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
        try:
            return chat_skills.draft(body)
        except (ValueError, FileNotFoundError) as exc:
            raise _plain_error(400, str(exc)) from exc

    @app.get("/api/runs/{run_id}")
    def get_run(run_id: str) -> dict[str, Any]:
        return _snapshot(entry_for(run_id))

    @app.get("/api/runs/{run_id}/trace")
    def get_run_trace(run_id: str) -> dict[str, Any]:
        entry = entry_for(run_id)
        return {"run_id": run_id, "events": entry.run.trace.events(),
                "trace_errors": list(entry.run.trace.errors)}

    @app.post("/api/runs/{run_id}/cancel")
    def cancel_run(run_id: str) -> dict[str, Any]:
        """Ask active candidate arms to stop optional work and answer now."""
        entry = entry_for(run_id)
        with entry.lock:
            if not entry.action_running or not (
                entry.run.raw.status == "running" or entry.run.staged.status == "running"
            ):
                raise _plain_error(409, "There is no active candidate work to cancel.")
            entry.cancel_signal.set()
            entry.run.raw.state.metadata["cancel_requested"] = True
            entry.run.staged.state.metadata["cancel_requested"] = True
            turn = entry.run.turn
        entry.run.trace.append({
            "type": "run_cancellation_requested",
            "turn": turn,
            "message": "Stop optional work and make a best-effort answer.",
        })
        _publish(entry, preserve_arms=True)
        return _snapshot(entry)

    @app.post("/api/runs/{run_id}/follow-ups")
    def follow_up(run_id: str, body: dict[str, Any] = Body(...)) -> dict[str, Any]:
        entry = entry_for(run_id)
        message = body.get("message")
        if not isinstance(message, str) or not message.strip():
            raise _plain_error(400, "Add a non-empty follow-up message.")
        with entry.lock:
            if entry.action_running or entry.harness is None:
                raise _plain_error(409, "This run is still working. Try again when the current action finishes.")
            entry.action_running = True
            entry.cancel_signal.clear()
            entry.run.turn += 1
            entry.run.raw.status = "running"
            entry.run.staged.status = "running"
            entry.run.raw.answer = None
            entry.run.staged.answer = None
            entry.run.raw.state.final_answer = None
            entry.run.staged.state.final_answer = None
            entry.run.raw.state.metadata.pop("cancel_requested", None)
            entry.run.staged.state.metadata.pop("cancel_requested", None)
            entry.evaluation = {"status": "idle"}
            turn = entry.run.turn
        _publish(entry)

        def worker() -> None:
            try:
                assert entry.harness is not None
                entry.harness._run_pair(entry.run, message=message.strip(), initial=False)
                _persist_discoveries(entry.run, turn=turn)
                for arm in (entry.run.raw, entry.run.staged):
                    if arm.answer:
                        entry.run.trace.write_artifact(f"answer-{arm.arm}-turn-{turn}.md", arm.answer)
            except Exception as exc:
                error_message = f"Follow-up failed: {type(exc).__name__}: {exc}"
                for arm in (entry.run.raw, entry.run.staged):
                    if arm.status == "running":
                        arm.status = "answered" if arm.answer else "no_answer"
                        arm.diagnostics.append(error_message)
                entry.run.trace.append({"type": "follow_up_error", "turn": turn, "error": error_message})
            finally:
                with entry.lock:
                    entry.action_running = False
                _publish(entry)

        threading.Thread(target=worker, name=f"altbench-followup-{run_id[:8]}", daemon=True).start()
        return _snapshot(entry)

    @app.post("/api/runs/{run_id}/evaluate")
    def evaluate(run_id: str) -> dict[str, Any]:
        entry = entry_for(run_id)
        with entry.lock:
            if entry.action_running:
                raise _plain_error(409, "This run is still working. Try again when it finishes.")
            if not entry.run.raw.answer and not entry.run.staged.answer:
                raise _plain_error(400, "Neither arm produced an answer to evaluate.")
            entry.action_running = True
            entry.evaluation = {"status": "running"}
            frozen_resources = {
                arm.arm: {"calls": arm.calls, "latency_ms": arm.latency_ms,
                          "tokens": arm.tokens, "cost": arm.cost}
                for arm in (entry.run.raw, entry.run.staged)
            }
            prior = entry.evaluations[-1] if entry.evaluations else None
        _publish(entry)

        def worker() -> None:
            try:
                result = judge_factory().evaluate(
                    run=entry.run, judge_prompt=entry.judge_prompt, prior=prior,
                )
                previous_resources = entry.resource_at_evaluation
                incremental = {
                    arm: {
                        name: (
                            None
                            if value is None
                            else round(
                                value - (
                                    previous_resources.get(arm, {}).get(name)
                                    if isinstance(previous_resources.get(arm, {}).get(name), (int, float))
                                    else 0.0
                                ),
                                3,
                            )
                        )
                        for name, value in metrics.items()
                    }
                    for arm, metrics in frozen_resources.items()
                }
                result["incremental_resources"] = incremental
                entry.run.trace.append({"type": "evaluation_resource_delta", "turn": entry.run.turn,
                                        "resources": incremental})
                with entry.lock:
                    entry.evaluation = result
                    if result.get("status") == "complete":
                        entry.evaluations.append(result)
                        entry.resource_at_evaluation = frozen_resources
            except Exception as exc:
                with entry.lock:
                    entry.evaluation = {"status": "error", "error":
                                        f"Judge failed: {type(exc).__name__}: {exc}"}
            finally:
                with entry.lock:
                    entry.action_running = False
                _publish(entry)

        threading.Thread(target=worker, name=f"altbench-evaluate-{run_id[:8]}", daemon=True).start()
        return _snapshot(entry)

    # Exposed only for in-process integration tests and local diagnostics.
    app.state.altbench_runs = entries
    app.state.altbench_prompts = prompts
    return app


app = create_app()
