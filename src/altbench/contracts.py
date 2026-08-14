"""Small shared contracts for the first AltBench demo."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal, Mapping, Protocol, Sequence


ArmName = Literal["raw", "staged"]
SourceKind = Literal["url", "local_text", "local_document", "discovered_url"]
StageName = Literal["analyze", "research", "answer"]


@dataclass(frozen=True)
class ModelChoice:
    provider: str
    model: str
    effort: str = "default"


@dataclass(frozen=True)
class SourceInput:
    kind: SourceKind
    value: str
    name: str | None = None
    media_type: str | None = None


@dataclass(frozen=True)
class SourceRecord:
    id: str
    kind: SourceKind
    name: str
    origin: str
    final_url: str | None
    text: str
    sha256: str
    loaded_at: str


@dataclass(frozen=True)
class SearchHit:
    title: str
    url: str
    snippet: str = ""
    source: str = ""


@dataclass(frozen=True)
class MemoryOperation:
    action: Literal["list", "search", "read"]
    source_id: str | None = None
    query: str | None = None
    start: int = 0
    length: int | None = None


@dataclass(frozen=True)
class MemoryResult:
    operation: MemoryOperation
    content: str
    source_ids: tuple[str, ...] = ()
    elapsed_ms: float = 0.0


@dataclass(frozen=True)
class MemoryView:
    content: str
    available_operations: tuple[str, ...] = ()
    included_source_ids: tuple[str, ...] = ()


@dataclass
class RunState:
    run_id: str
    arm: ArmName
    question: str
    sources: dict[str, SourceRecord]
    history: list[dict[str, str]] = field(default_factory=list)
    stage_notes: dict[str, tuple[str, ...]] = field(default_factory=dict)
    observations: list[str] = field(default_factory=list)
    discoveries: list[str] = field(default_factory=list)
    final_answer: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class StageContext:
    name: str
    prompt: str
    run_state: RunState
    memory: MemoryView
    search_enabled: bool = True
    fetch_selection_enabled: bool = True


@dataclass(frozen=True)
class StageResult:
    notes: tuple[str, ...] = ()
    memory_operations: tuple[MemoryOperation, ...] = ()
    search_queries: tuple[str, ...] = ()
    fetch_result_ids: tuple[str, ...] = ()
    operation_errors: tuple[str, ...] = ()
    final_answer: str | None = None
    raw_output: str | None = None


@dataclass(frozen=True)
class ModelCallResult:
    text: str
    metrics: Mapping[str, Any] = field(default_factory=dict)
    diagnostics: tuple[str, ...] = ()


class ModelClient(Protocol):
    choice: ModelChoice

    def call(
        self,
        messages: Sequence[Mapping[str, str]],
        schema: dict[str, Any] | None = None,
    ) -> ModelCallResult: ...


class Stage(Protocol):
    name: str

    def run(self, context: StageContext) -> StageResult: ...


class MemoryStrategy(Protocol):
    name: str

    def prepare(self, stage: str, run_state: RunState) -> MemoryView: ...

    def execute(self, operation: MemoryOperation, run_state: RunState) -> MemoryResult: ...


class SearchTransport(Protocol):
    backend: str

    def search(self, query: str) -> list[SearchHit]: ...


class SourceLoader(Protocol):
    def load(self, source: SourceInput) -> SourceRecord: ...


class Trace(Protocol):
    run_dir: Path

    def append(self, event: Mapping[str, Any]) -> None: ...
