"""Versioned contracts for bounded repository-local experiment plugins."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal, Mapping


HOST_CONTRACT_VERSION = "1"
PLUGIN_PROTOCOL_VERSION = 1
PluginKind = Literal["prompt", "command"]
PluginSlot = Literal[
    "source_loader", "research_transport", "retriever", "reranker", "prompt_stage"
]
COMMAND_SLOTS = {"source_loader", "research_transport", "retriever", "reranker"}
KNOWN_SLOTS = COMMAND_SLOTS | {"prompt_stage"}


@dataclass(frozen=True)
class PluginManifest:
    id: str
    version: str
    ready: bool
    kind: PluginKind
    slot: PluginSlot
    protocol_version: int
    host_contract: str
    root: Path
    settings: tuple[str, ...] = ()
    env: tuple[str, ...] = ()
    entrypoint: tuple[str, ...] = ()
    prompts: Mapping[str, Path] = field(default_factory=dict)
    input_kinds: tuple[str, ...] = ()
    file_hashes: Mapping[str, str] = field(default_factory=dict)

    def frozen(self, resolved_settings: Mapping[str, Any]) -> dict[str, Any]:
        return {
            "id": self.id,
            "version": self.version,
            "kind": self.kind,
            "slot": self.slot,
            "protocol_version": self.protocol_version,
            "host_contract": self.host_contract,
            "settings": dict(resolved_settings),
            "env_names": list(self.env),
            "input_kinds": list(self.input_kinds),
            "file_hashes": dict(self.file_hashes),
        }


@dataclass(frozen=True)
class RetrievalCandidate:
    source_id: str
    start: int
    end: int
    text: str
    score: float
    retriever: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "source_id": self.source_id,
            "start": self.start,
            "end": self.end,
            "text": self.text,
            "score": self.score,
            "retriever": self.retriever,
        }
