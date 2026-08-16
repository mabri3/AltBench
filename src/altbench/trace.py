"""Append-only, secret-redacting JSONL diagnostics for one AltBench run."""

from __future__ import annotations

import hashlib
import json
import os
import re
import threading
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Mapping
from collections import deque
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


_SECRET_KEY = re.compile(
    r"(?:api[_-]?key|authorization|credential|password|secret|access[_-]?token|"
    r"refresh[_-]?token|auth[_-]?token|cookie)",
    re.I,
)
_SECRET_ENV_KEY = re.compile(
    r"(?:api[_-]?key|authorization|credential|password|secret|token|cookie)", re.I
)
_BEARER = re.compile(r"(?i)\bBearer\s+[^\s\"']+")
_QUERY_SECRET = re.compile(r"(?:api[_-]?key|authorization|credential|password|secret|token)", re.I)
_URL = re.compile(r"https?://[^\s\"'<>]+", re.I)


def _redact_url_query(value: str) -> str:
    """Redact credential-like parameters in standalone or embedded URLs."""
    def clean(match: re.Match[str]) -> str:
        candidate = match.group(0)
        try:
            parts = urlsplit(candidate)
        except ValueError:
            return candidate
        if not parts.query:
            return candidate
        query = urlencode([
            (key, "[REDACTED]" if _QUERY_SECRET.search(key) else item)
            for key, item in parse_qsl(parts.query, keep_blank_values=True)
        ])
        return urlunsplit((parts.scheme, parts.netloc, parts.path, query, parts.fragment))

    return _URL.sub(clean, value)


def _known_secret_values() -> set[str]:
    return {
        value for key, value in os.environ.items()
        if _SECRET_ENV_KEY.search(key) and isinstance(value, str) and value
    }


def redact(value: Any, *, secrets: set[str] | None = None) -> Any:
    """Return a JSON-safe value with credentials and authorization data removed."""
    secrets = _known_secret_values() if secrets is None else secrets
    if isinstance(value, Mapping):
        return {
            str(key): "[REDACTED]" if _SECRET_KEY.search(str(key))
            else redact(item, secrets=secrets)
            for key, item in value.items()
        }
    if isinstance(value, (list, tuple)):
        return [redact(item, secrets=secrets) for item in value]
    if isinstance(value, str):
        cleaned = _BEARER.sub("Bearer [REDACTED]", value)
        for secret in secrets:
            cleaned = cleaned.replace(secret, "[REDACTED]")
        return _redact_url_query(cleaned)
    if isinstance(value, Path):
        return str(value)
    try:
        json.dumps(value)
        return value
    except TypeError:
        return repr(value)


class JsonlTrace:
    """Filesystem-backed append-only trace; it observes events but never gates work."""

    def __init__(self, run_dir: str | Path):
        self.run_dir = Path(run_dir)
        self.path = self.run_dir / "events.jsonl"
        self._lock = threading.Lock()
        self.errors: list[str] = []
        self._event_count = 0
        self._recent_events: deque[dict[str, Any]] = deque(maxlen=20)
        try:
            self.run_dir.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            self.errors.append(f"trace setup failed: {type(exc).__name__}: {exc}")

    def append(self, event: Mapping[str, Any]) -> None:
        try:
            record = {
                "timestamp": datetime.now(UTC).isoformat(),
                **redact(dict(event)),
            }
            encoded = json.dumps(record, ensure_ascii=False, sort_keys=True, default=str)
            with self._lock:
                with self.path.open("a", encoding="utf-8") as handle:
                    handle.write(encoded + "\n")
                    handle.flush()
                    os.fsync(handle.fileno())
                self._event_count += 1
                self._recent_events.append(record)
        except Exception as exc:
            # Diagnostics observe execution; a broken disk/path must never turn
            # an otherwise usable candidate response into no-answer.
            self.errors.append(f"trace append failed: {type(exc).__name__}: {exc}")

    def write_artifact(self, name: str, content: str | bytes) -> Path:
        """Persist a named run artifact and return its path without overwriting events."""
        if Path(name).name != name:
            raise ValueError("artifact name must not contain a directory")
        path = self.run_dir / name
        try:
            if isinstance(content, str):
                path.write_text(redact(content), encoding="utf-8")
            else:
                path.write_bytes(content)
            self.append({"type": "artifact", "name": name, "sha256": hashlib.sha256(
                path.read_bytes()).hexdigest()})
        except Exception as exc:
            self.errors.append(f"artifact write failed: {type(exc).__name__}: {exc}")
        return path

    def events(self) -> list[dict[str, Any]]:
        try:
            if not self.path.exists():
                return []
            lines = self.path.read_text(encoding="utf-8").splitlines()
        except OSError as exc:
            self.errors.append(f"trace read failed: {type(exc).__name__}: {exc}")
            return []
        records: list[dict[str, Any]] = []
        for line in lines:
            try:
                value = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(value, dict):
                records.append(value)
        return records

    def summary(self, limit: int = 20) -> dict[str, Any]:
        """Return bounded in-memory trace evidence for ordinary polling."""
        with self._lock:
            safe_limit = max(0, min(limit, self._recent_events.maxlen or 20))
            return {
                "event_count": self._event_count,
                "recent_events": [dict(event) for event in list(self._recent_events)[-safe_limit:]],
                "trace_errors": list(self.errors),
            }
