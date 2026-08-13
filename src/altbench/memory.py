"""The two deliberately small, swappable source-context strategies."""

from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter

from .contracts import MemoryOperation, MemoryResult, MemoryView, RunState, SourceRecord


HISTORY_SOURCE_ID = "__history__"


def _source_catalog(records: tuple[SourceRecord, ...], history: str) -> str:
    lines = ["Available sources:"]
    for record in records:
        location = record.final_url or record.origin
        lines.append(f"- {record.id}: {record.name} ({len(record.text)} chars; {location})")
    if history:
        lines.append(f"- {HISTORY_SOURCE_ID}: stored conversation ({len(history)} chars)")
    return "\n".join(lines)


def _history_text(run_state: RunState) -> str:
    return "\n\n".join(
        f"[{item.get('role', 'unknown')}]\n{item.get('content', '')}" for item in run_state.history
    )


def _records(run_state: RunState) -> tuple[SourceRecord, ...]:
    return tuple(run_state.sources.values())


def _operation_length(operation: MemoryOperation, maximum: int) -> int:
    if operation.start < 0:
        raise ValueError("memory slice start cannot be negative")
    if operation.length is not None and operation.length < 1:
        raise ValueError("memory slice length must be positive")
    return min(operation.length or maximum, maximum)


@dataclass(frozen=True)
class FullContextMemoryStrategy:
    """Put every successfully loaded source and stored turn in the active context."""

    name: str = "full_context"

    def prepare(self, stage: str, run_state: RunState) -> MemoryView:
        del stage
        records = _records(run_state)
        sections: list[str] = []
        for record in records:
            provenance = f"origin: {record.origin}"
            if record.final_url:
                provenance += f"\nfinal URL: {record.final_url}"
            sections.append(f"[Source {record.id}: {record.name}]\n{provenance}\nsha256: {record.sha256}\n\n{record.text}")
        history = _history_text(run_state)
        if history:
            sections.append(f"[Stored conversation]\n{history}")
        return MemoryView(content="\n\n".join(sections), included_source_ids=tuple(record.id for record in records))

    def execute(self, operation: MemoryOperation, run_state: RunState) -> MemoryResult:
        del operation, run_state
        raise ValueError("full_context does not expose memory operations")


@dataclass(frozen=True)
class LexicalToolsMemoryStrategy:
    """Expose a compact catalog plus bounded lexical operations over frozen text."""

    slice_chars: int = 6_000
    max_search_results: int = 5
    name: str = "lexical_tools"

    def __post_init__(self) -> None:
        if self.slice_chars < 1 or self.max_search_results < 1:
            raise ValueError("lexical memory limits must be positive")

    def prepare(self, stage: str, run_state: RunState) -> MemoryView:
        del stage
        return MemoryView(
            content=_source_catalog(_records(run_state), _history_text(run_state)),
            available_operations=("list", "search", "read"),
        )

    def execute(self, operation: MemoryOperation, run_state: RunState) -> MemoryResult:
        started = perf_counter()
        records = _records(run_state)
        history = _history_text(run_state)
        if operation.action == "list":
            result = MemoryResult(
                operation=operation,
                content=_source_catalog(records, history),
                source_ids=tuple(record.id for record in records) + ((HISTORY_SOURCE_ID,) if history else ()),
            )
        elif operation.action == "read":
            result = self._read(operation, records, history)
        elif operation.action == "search":
            result = self._search(operation, records, history)
        else:  # Contract keeps this unreachable, but gives callers a clear error if malformed input slips through.
            raise ValueError(f"unsupported memory operation {operation.action!r}")
        return MemoryResult(
            operation=result.operation,
            content=result.content,
            source_ids=result.source_ids,
            elapsed_ms=(perf_counter() - started) * 1_000,
        )

    def _read(
        self,
        operation: MemoryOperation,
        records: tuple[SourceRecord, ...],
        history: str,
    ) -> MemoryResult:
        if not operation.source_id:
            raise ValueError("read requires a source id")
        length = _operation_length(operation, self.slice_chars)
        if operation.source_id == HISTORY_SOURCE_ID:
            text = history
        else:
            by_id = {record.id: record for record in records}
            try:
                text = by_id[operation.source_id].text
            except KeyError as exc:
                raise ValueError(f"unknown source id {operation.source_id!r}") from exc
        return MemoryResult(operation=operation, content=text[operation.start : operation.start + length], source_ids=(operation.source_id,))

    def _search(
        self,
        operation: MemoryOperation,
        records: tuple[SourceRecord, ...],
        history: str,
    ) -> MemoryResult:
        if not operation.query or not operation.query.strip():
            raise ValueError("search requires a non-empty query")
        if operation.start < 0:
            raise ValueError("memory slice start cannot be negative")
        query = operation.query.casefold()
        candidates = [(record.id, record.text) for record in records]
        if history:
            candidates.append((HISTORY_SOURCE_ID, history))
        entries: list[str] = []
        source_ids: list[str] = []
        remaining = min(operation.length or self.slice_chars, self.slice_chars)
        for source_id, text in candidates:
            match = text.casefold().find(query, operation.start)
            if match < 0:
                continue
            if len(entries) >= self.max_search_results or remaining < 1:
                break
            # Center a bounded raw-text slice around the case-insensitive
            # match. The label records offsets into that unchanged raw text.
            rough_budget = max(1, remaining - len(source_id) - 16)
            start = max(0, match - rough_budget // 3)
            end = min(len(text), start + rough_budget)
            for _ in range(2):
                header = f"[{source_id} {start}:{end}]\n"
                available = remaining - len(header)
                if available < 1:
                    break
                end = min(len(text), start + available)
            else:
                header = f"[{source_id} {start}:{end}]\n"
                entry = header + text[start:end]
                entries.append(entry)
                source_ids.append(source_id)
                remaining -= len(entry)
                if remaining > 0:
                    remaining -= 1
                continue
            # No complete labeled slice fits in the remaining operation budget.
            break
        return MemoryResult(operation=operation, content="\n".join(entries), source_ids=tuple(source_ids))


MEMORY_STRATEGIES = {
    "full_context": FullContextMemoryStrategy,
    "lexical_tools": LexicalToolsMemoryStrategy,
}
