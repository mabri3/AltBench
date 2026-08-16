"""Fixed-root discovery and JSONL execution for AltBench experiment plugins."""

from __future__ import annotations

import hashlib
import json
import os
import re
import signal
import subprocess
import tempfile
import threading
import time
import tomllib
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from .contracts import SearchHit, SourceInput, SourceRecord
from .plugin_contracts import (
    COMMAND_SLOTS,
    HOST_CONTRACT_VERSION,
    KNOWN_SLOTS,
    PLUGIN_PROTOCOL_VERSION,
    PluginManifest,
    RetrievalCandidate,
)


MAX_PLUGIN_OUTPUT_BYTES = 1_000_000
DEFAULT_PLUGIN_TIMEOUT_SECONDS = 30.0
PLUGIN_ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _inside(root: Path, relative: str, *, label: str) -> Path:
    candidate = Path(relative)
    if not relative or candidate.is_absolute() or ".." in candidate.parts:
        raise ValueError(f"plugin {label} must be a non-empty relative path")
    # Keep the directory check lexical so the ordinary .venv/bin/python
    # symlink may point at its base interpreter while the configured path
    # itself remains owned by the plugin directory.
    return (root / candidate).absolute()


def _contained_file(root: Path, relative: str, *, label: str) -> Path:
    candidate = _inside(root, relative, label=label)
    resolved_root = root.resolve()
    resolved = candidate.resolve()
    if resolved_root not in resolved.parents:
        raise ValueError(f"plugin {label} escapes its plugin directory")
    return resolved


def _strings(value: Any, *, label: str) -> tuple[str, ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or not all(isinstance(item, str) and item for item in value):
        raise ValueError(f"plugin {label} must be a list of non-empty names")
    if len(set(value)) != len(value):
        raise ValueError(f"plugin {label} must not contain duplicates")
    return tuple(value)


def _hash_files(root: Path) -> dict[str, str]:
    hashes: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if not path.is_file() or any(part in {".venv", "__pycache__", ".pytest_cache"} for part in relative.parts):
            continue
        digest = hashlib.sha256()
        with path.open("rb") as handle:
            while chunk := handle.read(64 * 1024):
                digest.update(chunk)
        hashes[str(relative)] = digest.hexdigest()
    return hashes


class PluginCatalog:
    """Rescan versioned manifests only from the repository's fixed plugins root."""

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root).resolve()

    def discover(self) -> dict[str, PluginManifest]:
        manifests: dict[str, PluginManifest] = {}
        if not self.root.exists():
            return manifests
        for manifest_path in sorted(self.root.glob("*/plugin.toml")):
            manifest = self._read(manifest_path)
            if manifest.id in manifests:
                raise ValueError(f"duplicate plugin id: {manifest.id}")
            manifests[manifest.id] = manifest
        return manifests

    def _read(self, path: Path) -> PluginManifest:
        root = path.parent.resolve()
        try:
            value = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, tomllib.TOMLDecodeError) as exc:
            raise ValueError(f"invalid plugin manifest {path.parent.name}: {exc}") from exc
        plugin_id = value.get("id")
        if (
            not isinstance(plugin_id, str)
            or not PLUGIN_ID_PATTERN.fullmatch(plugin_id)
            or plugin_id != path.parent.name
        ):
            raise ValueError(f"plugin id must match directory name {path.parent.name!r}")
        version = value.get("version")
        if not isinstance(version, str) or not version:
            raise ValueError(f"plugin {plugin_id} needs a version")
        ready = value.get("ready")
        if not isinstance(ready, bool):
            raise ValueError(f"plugin {plugin_id} ready must be true or false")
        kind = value.get("kind")
        slot = value.get("slot")
        if kind not in {"prompt", "command"}:
            raise ValueError(f"plugin {plugin_id} has unknown kind: {kind}")
        if slot not in KNOWN_SLOTS:
            raise ValueError(f"plugin {plugin_id} has unknown slot: {slot}")
        if (kind == "prompt") != (slot == "prompt_stage"):
            raise ValueError(f"plugin {plugin_id} kind {kind!r} is incompatible with slot {slot!r}")
        protocol = value.get("protocol_version")
        if protocol != PLUGIN_PROTOCOL_VERSION:
            raise ValueError(f"plugin {plugin_id} uses unsupported protocol version: {protocol}")
        host_contract = value.get("host_contract")
        if host_contract != HOST_CONTRACT_VERSION:
            raise ValueError(f"plugin {plugin_id} is incompatible with host contract {HOST_CONTRACT_VERSION}")
        settings = _strings(value.get("settings"), label=f"{plugin_id} settings")
        env = _strings(value.get("env"), label=f"{plugin_id} env")
        entrypoint: tuple[str, ...] = ()
        prompts: dict[str, Path] = {}
        if kind == "command":
            entrypoint = _strings(value.get("entrypoint"), label=f"{plugin_id} entrypoint")
            if not entrypoint:
                raise ValueError(f"plugin {plugin_id} needs an entrypoint")
            executable = _inside(root, entrypoint[0], label="entrypoint")
            if not executable.is_file():
                raise ValueError(f"plugin {plugin_id} entrypoint is missing: {entrypoint[0]}")
            for argument in entrypoint[1:]:
                if Path(argument).is_absolute() or ".." in Path(argument).parts:
                    raise ValueError(f"plugin {plugin_id} entrypoint arguments must stay local")
        else:
            prompt_values = value.get("prompts")
            if not isinstance(prompt_values, dict) or not prompt_values:
                raise ValueError(f"plugin {plugin_id} needs at least one prompt")
            for name, relative in prompt_values.items():
                if not isinstance(name, str) or not name or not isinstance(relative, str):
                    raise ValueError(f"plugin {plugin_id} prompt names and paths must be text")
                prompt = _contained_file(root, relative, label="prompt path")
                if not prompt.is_file():
                    raise ValueError(f"plugin {plugin_id} prompt is missing: {relative}")
                prompts[name] = prompt
        input_kinds = _strings(value.get("input_kinds"), label=f"{plugin_id} input_kinds")
        if slot == "source_loader" and not input_kinds:
            raise ValueError(f"plugin {plugin_id} source loader needs input_kinds")
        if slot != "source_loader" and input_kinds:
            raise ValueError(f"plugin {plugin_id} input_kinds apply only to source loaders")
        return PluginManifest(
            id=plugin_id,
            version=version,
            ready=ready,
            kind=kind,
            slot=slot,
            protocol_version=protocol,
            host_contract=host_contract,
            root=root,
            settings=settings,
            env=env,
            entrypoint=entrypoint,
            prompts=prompts,
            input_kinds=input_kinds,
            file_hashes=_hash_files(root),
        )


class CommandPlugin:
    def __init__(
        self,
        manifest: PluginManifest,
        settings: Mapping[str, Any],
        *,
        trace: Any | None = None,
        timeout_seconds: float = DEFAULT_PLUGIN_TIMEOUT_SECONDS,
        output_limit: int = MAX_PLUGIN_OUTPUT_BYTES,
        cancel_check: Callable[[], bool] | None = None,
    ) -> None:
        self.manifest = manifest
        self.settings = dict(settings)
        self.trace = trace
        self.timeout_seconds = timeout_seconds
        self.output_limit = output_limit
        self.cancel_check = cancel_check

    def set_cancel_check(self, callback: Callable[[], bool] | None) -> None:
        self.cancel_check = callback

    def call(self, operation: str, payload: Mapping[str, Any]) -> dict[str, Any]:
        if _hash_files(self.manifest.root) != dict(self.manifest.file_hashes):
            raise RuntimeError(
                f"plugin {self.manifest.id} changed after this run was frozen; start a new run"
            )
        request_id = uuid.uuid4().hex
        request = {
            "protocol_version": PLUGIN_PROTOCOL_VERSION,
            "id": request_id,
            "operation": operation,
            "settings": self.settings,
            "payload": dict(payload),
        }
        command = [str(_inside(self.manifest.root, self.manifest.entrypoint[0], label="entrypoint"))]
        for argument in self.manifest.entrypoint[1:]:
            local = self.manifest.root / argument
            command.append(str(_contained_file(self.manifest.root, argument, label="entrypoint argument")) if local.exists() else argument)
        env = {"PATH": os.environ.get("PATH", ""), "PYTHONUNBUFFERED": "1"}
        env.update({name: os.environ[name] for name in self.manifest.env if name in os.environ})
        started = time.monotonic()
        self._event({"type": "plugin_process_started", "plugin": self.manifest.id,
                     "version": self.manifest.version, "operation": operation,
                     "request_id": request_id})
        with tempfile.TemporaryFile() as stdout_file, tempfile.TemporaryFile() as stderr_file:
            process = subprocess.Popen(
                command,
                cwd=self.manifest.root,
                stdin=subprocess.PIPE,
                stdout=stdout_file,
                stderr=stderr_file,
                text=False,
                env=env,
                start_new_session=os.name == "posix",
            )
            request_bytes = (json.dumps(request, ensure_ascii=False) + "\n").encode("utf-8")
            writer_error: list[Exception] = []

            def write_request() -> None:
                try:
                    assert process.stdin is not None
                    process.stdin.write(request_bytes)
                    process.stdin.close()
                except (BrokenPipeError, OSError, ValueError) as exc:
                    writer_error.append(exc)

            writer = threading.Thread(target=write_request, name=f"plugin-input-{request_id[:8]}", daemon=True)
            writer.start()
            status = "ok"
            while process.poll() is None:
                if self.cancel_check is not None and self.cancel_check():
                    status = "cancelled"
                    self._terminate_process(process)
                    break
                if time.monotonic() - started >= self.timeout_seconds:
                    status = "timeout"
                    self._terminate_process(process)
                    break
                if stdout_file.tell() > self.output_limit or stderr_file.tell() > self.output_limit:
                    status = "oversized"
                    self._terminate_process(process)
                    break
                time.sleep(0.01)
            process.wait()
            writer.join(timeout=0.2)
            stdout_file.seek(0)
            stderr_file.seek(0)
            stdout = stdout_file.read(self.output_limit + 1)
            stderr = stderr_file.read(self.output_limit + 1)
        if status in {"timeout", "cancelled"}:
            self._event({"type": "plugin_process_finished", "plugin": self.manifest.id,
                         "operation": operation, "request_id": request_id, "status": status,
                         "latency_ms": round((time.monotonic() - started) * 1000, 3),
                         "stderr": stderr.decode("utf-8", errors="replace")[:4000]})
            if status == "cancelled":
                raise InterruptedError(f"plugin {self.manifest.id} was cancelled")
            raise TimeoutError(f"plugin {self.manifest.id} timed out")
        if status == "oversized" or len(stdout) > self.output_limit or len(stderr) > self.output_limit:
            self._event({"type": "plugin_process_finished", "plugin": self.manifest.id,
                         "operation": operation, "request_id": request_id, "status": "oversized",
                         "latency_ms": round((time.monotonic() - started) * 1000, 3)})
            raise ValueError(f"plugin {self.manifest.id} output exceeded {self.output_limit} bytes")
        stderr_text = stderr.decode("utf-8", errors="replace")[:4000]
        if process.returncode != 0:
            self._event({"type": "plugin_process_finished", "plugin": self.manifest.id,
                         "operation": operation, "request_id": request_id, "status": "crashed",
                         "returncode": process.returncode, "stderr": stderr_text,
                         "latency_ms": round((time.monotonic() - started) * 1000, 3)})
            raise RuntimeError(f"plugin {self.manifest.id} exited with code {process.returncode}")
        if writer_error:
            raise RuntimeError(f"plugin {self.manifest.id} could not receive its request")
        try:
            lines = stdout.decode("utf-8", errors="strict").splitlines()
            if len(lines) != 1:
                raise ValueError(f"plugin {self.manifest.id} must return one JSON line")
            response = json.loads(lines[0])
            if not isinstance(response, dict) or response.get("protocol_version") != PLUGIN_PROTOCOL_VERSION:
                raise ValueError(f"plugin {self.manifest.id} returned an incompatible envelope")
            if response.get("id") != request_id:
                raise ValueError(f"plugin {self.manifest.id} returned the wrong request id")
        except (UnicodeError, json.JSONDecodeError, ValueError) as exc:
            message = (
                f"plugin {self.manifest.id} returned invalid JSON"
                if isinstance(exc, json.JSONDecodeError) else str(exc)
            )
            self._event({"type": "plugin_process_finished", "plugin": self.manifest.id,
                         "operation": operation, "request_id": request_id, "status": "malformed",
                         "error": message,
                         "latency_ms": round((time.monotonic() - started) * 1000, 3)})
            raise ValueError(message) from exc
        elapsed = round((time.monotonic() - started) * 1000, 3)
        self._event({"type": "plugin_operation", "plugin": self.manifest.id,
                     "version": self.manifest.version, "slot": self.manifest.slot,
                     "operation": operation, "request": request, "response": response,
                     "stderr": stderr_text, "latency_ms": elapsed,
                     "tokens": response.get("metrics", {}).get("tokens") if isinstance(response.get("metrics"), dict) else None,
                     "cost": response.get("metrics", {}).get("cost") if isinstance(response.get("metrics"), dict) else None})
        self._event({"type": "plugin_process_finished", "plugin": self.manifest.id,
                     "operation": operation, "request_id": request_id,
                     "status": "ok" if response.get("ok") is True else "error",
                     "latency_ms": elapsed})
        if response.get("ok") is not True or not isinstance(response.get("result"), dict):
            raise RuntimeError(str(response.get("error") or f"plugin {self.manifest.id} failed"))
        return response["result"]

    @staticmethod
    def _terminate_process(process: subprocess.Popen[bytes]) -> None:
        if os.name == "posix":
            try:
                os.killpg(process.pid, signal.SIGKILL)
                return
            except (ProcessLookupError, PermissionError, OSError):
                pass
        process.kill()

    def _event(self, event: Mapping[str, Any]) -> None:
        if self.trace is not None:
            self.trace.append(event)


@dataclass
class ResolvedPlugins:
    manifests: dict[str, PluginManifest] = field(default_factory=dict)
    settings: dict[str, Mapping[str, Any]] = field(default_factory=dict)
    prompt_stages: dict[str, str] = field(default_factory=dict)
    source_loaders: list[CommandPlugin] = field(default_factory=list)
    research_transports: list[CommandPlugin] = field(default_factory=list)
    retrievers: list[CommandPlugin] = field(default_factory=list)
    reranker: CommandPlugin | None = None

    def frozen(self) -> list[dict[str, Any]]:
        return [self.manifests[key].frozen(self.settings.get(key, {})) for key in sorted(self.manifests)]


def plugin_id(reference: str, *, slot: str | None = None) -> str | None:
    if not reference.startswith("plugin:"):
        return None
    rest = reference[len("plugin:"):]
    result = rest.split("/", 1)[0]
    if not PLUGIN_ID_PATTERN.fullmatch(result):
        raise ValueError(f"invalid plugin reference: {reference}")
    return result


def resolve_plugins(
    catalog: PluginCatalog,
    *,
    stage_refs: Sequence[str],
    source_refs: Sequence[str],
    transport_refs: Sequence[str],
    retriever_refs: Sequence[str],
    reranker_ref: str | None,
    configured_settings: Mapping[str, Any],
    trace: Any | None = None,
) -> ResolvedPlugins:
    requested: dict[str, set[str]] = {}
    for slot, refs in (
        ("prompt_stage", stage_refs), ("source_loader", source_refs),
        ("research_transport", transport_refs), ("retriever", retriever_refs),
        ("reranker", [reranker_ref] if reranker_ref else []),
    ):
        for reference in refs:
            candidate = plugin_id(reference)
            if candidate:
                requested.setdefault(candidate, set()).add(slot)
    result = ResolvedPlugins()
    unknown_settings = set(configured_settings) - set(requested)
    if unknown_settings:
        raise ValueError(f"settings configured for inactive plugin: {sorted(unknown_settings)[0]}")
    for selected, slots in requested.items():
        manifest_path = catalog.root / selected / "plugin.toml"
        try:
            manifest_path = _contained_file(catalog.root, f"{selected}/plugin.toml", label="manifest path")
        except ValueError as exc:
            raise ValueError(f"invalid configured plugin: {selected}") from exc
        if not manifest_path.is_file():
            raise ValueError(f"unknown configured plugin: {selected}")
        manifest = catalog._read(manifest_path)
        if manifest.id != selected:
            raise ValueError(f"configured plugin id does not match manifest: {selected}")
        if not manifest.ready:
            raise ValueError(f"configured plugin is not ready: {selected}")
        if slots != {manifest.slot}:
            raise ValueError(f"plugin {selected} cannot fill {', '.join(sorted(slots))}; it provides {manifest.slot}")
        settings = configured_settings.get(selected, {})
        if not isinstance(settings, dict):
            raise ValueError(f"plugin settings must be a table: {selected}")
        unknown = set(settings) - set(manifest.settings)
        if unknown:
            raise ValueError(f"undeclared setting for plugin {selected}: {sorted(unknown)[0]}")
        result.manifests[selected] = manifest
        result.settings[selected] = dict(settings)
        if manifest.kind == "prompt":
            prefix = f"plugin:{selected}/"
            referenced_names = {
                reference[len(prefix):] for reference in stage_refs if reference.startswith(prefix)
            }
            missing = referenced_names - set(manifest.prompts)
            if missing:
                raise ValueError(f"unknown prompt stage for plugin {selected}: {sorted(missing)[0]}")
            for name in referenced_names:
                result.prompt_stages[prefix + name] = manifest.prompts[name].read_text(encoding="utf-8")
            continue
        command = CommandPlugin(manifest, settings, trace=trace)
        if manifest.slot == "source_loader":
            result.source_loaders.append(command)
        elif manifest.slot == "research_transport":
            result.research_transports.append(command)
        elif manifest.slot == "retriever":
            result.retrievers.append(command)
        elif manifest.slot == "reranker":
            if result.reranker is not None:
                raise ValueError("only one reranker plugin may be active")
            result.reranker = command
    return result


class PluginSearchTransport:
    def __init__(self, command: CommandPlugin) -> None:
        self.command = command
        self.backend = f"plugin:{command.manifest.id}"
        self.transport_version = command.manifest.version
        self.last_external_calls = 0
        self.last_errors: list[str] = []

    def search(self, query: str) -> list[SearchHit]:
        result = self.command.call("search", {"query": query})
        calls = result.get("external_calls", 0)
        self.last_external_calls = calls if isinstance(calls, int) and calls >= 0 else 0
        errors = result.get("errors", [])
        if (
            not isinstance(errors, list)
            or any(not isinstance(error, str) or not error.strip() for error in errors)
        ):
            raise ValueError(f"plugin {self.command.manifest.id} search result has invalid errors")
        self.last_errors = list(errors)
        hits = result.get("hits")
        if not isinstance(hits, list):
            raise ValueError(f"plugin {self.command.manifest.id} search result needs hits")
        parsed: list[SearchHit] = []
        for hit in hits:
            if not isinstance(hit, dict) or not isinstance(hit.get("title"), str) or not isinstance(hit.get("url"), str):
                raise ValueError(f"plugin {self.command.manifest.id} returned an invalid search hit")
            snippet = hit.get("snippet")
            parsed.append(SearchHit(
                hit["title"], hit["url"], snippet if isinstance(snippet, str) else "", self.backend
            ))
        return parsed

    def set_cancel_check(self, callback: Callable[[], bool] | None) -> None:
        self.command.set_cancel_check(callback)


class PluginSourceLoader:
    def __init__(self, command: CommandPlugin) -> None:
        self.command = command

    def load(self, source: SourceInput) -> SourceRecord:
        result = self.command.call("load", {"source": asdict(source)})
        required = {"id", "kind", "name", "origin", "text", "sha256", "loaded_at"}
        if not required.issubset(result) or not all(isinstance(result[key], str) for key in required):
            raise ValueError(f"plugin {self.command.manifest.id} returned an invalid source record")
        digest = hashlib.sha256(result["text"].encode("utf-8")).hexdigest()
        if result["sha256"] != digest:
            raise ValueError(f"plugin {self.command.manifest.id} returned incorrect source provenance")
        final_url = result.get("final_url")
        if final_url is not None and not isinstance(final_url, str):
            raise ValueError(f"plugin {self.command.manifest.id} returned an invalid final URL")
        return SourceRecord(final_url=final_url, **{key: result[key] for key in required})


class ActiveSourceLoader:
    """Route selected source kinds through built-ins, then bounded plugin loaders."""

    def __init__(
        self,
        builtin: Any,
        selected: Sequence[str],
        plugins: Sequence[CommandPlugin],
        cancel_check: Callable[[], bool] | None = None,
    ) -> None:
        self.builtin = builtin
        self.selected = tuple(selected)
        self.plugins = tuple(PluginSourceLoader(item) for item in plugins)
        for plugin in plugins:
            plugin.set_cancel_check(cancel_check)

    def load(self, source: SourceInput) -> SourceRecord:
        errors: list[str] = []
        builtin_ref = "builtin:url" if source.kind in {"url", "discovered_url"} else "builtin:text"
        if source.kind != "local_document" and builtin_ref in self.selected:
            try:
                return self.builtin.load(source)
            except Exception as exc:
                errors.append(f"{builtin_ref}: {type(exc).__name__}: {exc}")
        for loader in self.plugins:
            if source.kind not in loader.command.manifest.input_kinds:
                continue
            try:
                return loader.load(source)
            except Exception as exc:
                errors.append(f"plugin:{loader.command.manifest.id}: {type(exc).__name__}: {exc}")
        if not errors:
            raise ValueError(f"no active source loader accepts {source.kind}")
        raise ValueError("; ".join(errors))


def retrieval_candidates(command: CommandPlugin, query: str, sources: Sequence[SourceRecord], *, cancel_check: Callable[[], bool] | None = None) -> list[RetrievalCandidate]:
    command.set_cancel_check(cancel_check)
    result = command.call("retrieve", {"query": query, "sources": [asdict(source) for source in sources]})
    return _validate_candidates(result.get("candidates"), sources, command.manifest.id)


def rerank_candidates(command: CommandPlugin, query: str, candidates: Sequence[RetrievalCandidate], sources: Sequence[SourceRecord], *, cancel_check: Callable[[], bool] | None = None) -> list[RetrievalCandidate]:
    command.set_cancel_check(cancel_check)
    result = command.call("rerank", {"query": query, "candidates": [item.as_dict() for item in candidates]})
    reranked = _validate_candidates(result.get("candidates"), sources, command.manifest.id)
    allowed = {
        (item.source_id, item.start, item.end, item.text): item.retriever
        for item in candidates
    }
    seen: set[tuple[str, int, int, str]] = set()
    results: list[RetrievalCandidate] = []
    for item in reranked:
        identity = (item.source_id, item.start, item.end, item.text)
        if identity not in allowed or identity in seen:
            raise ValueError(
                f"plugin {command.manifest.id} reranker must return a subset of its input candidates"
            )
        seen.add(identity)
        results.append(RetrievalCandidate(
            item.source_id, item.start, item.end, item.text, item.score, allowed[identity]
        ))
    return results


def _validate_candidates(value: Any, sources: Sequence[SourceRecord], plugin: str) -> list[RetrievalCandidate]:
    if not isinstance(value, list):
        raise ValueError(f"plugin {plugin} candidates must be a list")
    by_id = {source.id: source for source in sources}
    results: list[RetrievalCandidate] = []
    for item in value:
        if not isinstance(item, dict) or item.get("source_id") not in by_id:
            raise ValueError(f"plugin {plugin} returned a candidate with unknown provenance")
        try:
            start, end = int(item["start"]), int(item["end"])
            score = float(item.get("score", 0))
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"plugin {plugin} returned invalid candidate bounds") from exc
        source = by_id[item["source_id"]]
        if start < 0 or end <= start or end > len(source.text):
            raise ValueError(f"plugin {plugin} returned out-of-range candidate bounds")
        text = item.get("text")
        if text != source.text[start:end]:
            raise ValueError(f"plugin {plugin} candidate text does not match frozen source")
        results.append(RetrievalCandidate(source.id, start, end, text, score, plugin))
    return results
