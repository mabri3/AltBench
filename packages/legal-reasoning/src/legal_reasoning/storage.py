"""Scoped write-once records, content hashes, atomic pointers and append-only events."""
from __future__ import annotations

from contextlib import contextmanager
from datetime import UTC, datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import uuid
from typing import Any

from .contracts import Scope, SetupError, identifier


def now() -> str:
    return datetime.now(UTC).isoformat()


def encode(value: Any) -> bytes:
    if hasattr(value, "model_dump"):
        value = value.model_dump(mode="json")
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False, indent=2) + "\n").encode()


def digest(value: Any) -> str:
    data = value if isinstance(value, bytes) else value.encode() if isinstance(value, str) else encode(value)
    return hashlib.sha256(data).hexdigest()


def uid(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4().hex[:20]}"


class Store:
    def __init__(self, root: str | Path):
        path = Path(root).absolute()
        if any(p.is_symlink() for p in (path, *path.parents)):
            raise SetupError("storage root cannot contain symlinks")
        self.root = path
        self.root.mkdir(parents=True, exist_ok=True)

    def path(self, scope: Scope, *parts: str) -> Path:
        path = self.root / scope.workspace_id / scope.workflow_id
        for part in parts:
            path /= identifier(part)
        if any(p.is_symlink() for p in (path, *path.parents)):
            raise SetupError("symlink access is forbidden")
        if not path.resolve().is_relative_to(self.root):
            raise SetupError("scope escape")
        return path

    @contextmanager
    def lock(self, scope: Scope, name: str):
        p = self.path(scope, "locks", identifier(name) + ".lock")
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("a") as handle:
            fcntl.flock(handle, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(handle, fcntl.LOCK_UN)

    def write_once(self, path: Path, data: bytes) -> str:
        if not path.is_relative_to(self.root) or any(p.is_symlink() for p in (path, *path.parents)):
            raise SetupError("unsafe artifact path")
        path.parent.mkdir(parents=True, exist_ok=True)
        # Link a complete temporary object atomically. Readers never see half a JSON file.
        tmp = path.parent / ("tmp-" + uuid.uuid4().hex)
        try:
            with tmp.open("xb") as h:
                h.write(data); h.flush(); os.fsync(h.fileno())
            try:
                os.link(tmp, path)
            except FileExistsError:
                if path.read_bytes() != data:
                    raise SetupError(f"immutable artifact already exists: {path.name}")
        finally:
            tmp.unlink(missing_ok=True)
        return digest(data)

    def put(self, scope: Scope, area: str, record_id: str, value: Any) -> str:
        data = value.model_dump(mode="json") if hasattr(value, "model_dump") else value
        if isinstance(data, dict):
            for key, expected in scope.model_dump().items():
                if key in data and data[key] != expected:
                    raise SetupError(f"cross-scope {key}")
        return self.write_once(self.path(scope, area, identifier(record_id) + ".json"), encode(data))

    def get(self, scope: Scope, area: str, record_id: str) -> dict:
        value = json.loads(self.path(scope, area, identifier(record_id) + ".json").read_bytes())
        if isinstance(value, dict):
            if value.get("schema_version", 1) != 1:
                raise SetupError("incompatible stored schema")
            for name, expected in scope.model_dump().items():
                if name in value and value[name] != expected:
                    raise SetupError("stored record crosses workspace/workflow scope")
        return value

    def list(self, scope: Scope, area: str) -> list[dict]:
        folder = self.path(scope, area)
        return [self.get(scope, area, p.stem) for p in sorted(folder.glob("*.json"))]

    def put_once(self, scope: Scope, content: bytes, metadata: dict[str, Any]) -> str:
        identity = digest(content)
        self.write_once(self.path(scope, "objects", identity), content)
        self.put(scope, "object-metadata", digest({"hash": identity, **metadata}), {"hash": identity, **metadata})
        return identity

    def object(self, scope: Scope, identity: str) -> bytes:
        value = self.path(scope, "objects", identity).read_bytes()
        if digest(value) != identity:
            raise SetupError("artifact hash mismatch")
        return value

    def append(self, scope: Scope, event: dict[str, Any]) -> str:
        with self.lock(scope, "events"):
            p = self.path(scope, "events.jsonl")
            identity = uid("event")
            record = {**event, **scope.model_dump(), "schema_version": 1, "id": identity, "at": now()}
            with p.open("a") as h:
                h.write(json.dumps(record, ensure_ascii=False, allow_nan=False) + "\n")
                h.flush(); os.fsync(h.fileno())
        return identity

    def pointer(self, scope: Scope, name: str, value: dict | None = None) -> dict | None:
        p = self.path(scope, "pointers", name + ".json")
        if value is None:
            return json.loads(p.read_bytes()) if p.exists() else None
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_name(uid("pointer") + ".json")
        with tmp.open("xb") as h:
            h.write(encode(value)); h.flush(); os.fsync(h.fileno())
        os.replace(tmp, p)
        return value


def base(scope: Scope, record_id: str) -> dict:
    return {**scope.model_dump(), "schema_version": 1, "id": identifier(record_id)}
