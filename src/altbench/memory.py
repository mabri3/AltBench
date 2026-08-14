"""The two deliberately small, swappable source-context strategies."""

from __future__ import annotations

from dataclasses import dataclass
import re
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


@dataclass
class PluginMemoryStrategy:
    """Add bounded plugin retrieval candidates while keeping assembly host-owned."""

    base: object
    retrievers: tuple[object, ...] = ()
    include_builtin_lexical: bool = False
    reranker: object | None = None
    max_context_chars: int = 18_000

    @property
    def name(self) -> str:
        return getattr(self.base, "name", "plugin_memory")

    def prepare(self, stage: str, run_state: RunState) -> MemoryView:
        view = self.base.prepare(stage, run_state)
        from .plugins import rerank_candidates, retrieval_candidates

        current_query = next((
            item.get("content", "") for item in reversed(run_state.history)
            if item.get("role") == "user"
        ), run_state.question)
        candidates = []
        records = tuple(run_state.sources.values())
        if self.include_builtin_lexical:
            candidates.extend(_lexical_candidates(current_query, records))
        for retriever in self.retrievers:
            try:
                candidates.extend(retrieval_candidates(
                    retriever, current_query, records,
                    cancel_check=lambda: run_state.metadata.get("cancel_requested") is True,
                ))
            except Exception as exc:
                retriever._event({
                    "type": "plugin_error", "plugin": retriever.manifest.id,
                    "slot": "retriever", "error": f"{type(exc).__name__}: {exc}",
                    "action": "continue_with_available_context",
                })
        if self.reranker is not None and candidates:
            try:
                candidates = rerank_candidates(
                    self.reranker, current_query, candidates, records,
                    cancel_check=lambda: run_state.metadata.get("cancel_requested") is True,
                )
            except Exception as exc:
                self.reranker._event({
                    "type": "plugin_error", "plugin": self.reranker.manifest.id,
                    "slot": "reranker", "error": f"{type(exc).__name__}: {exc}",
                    "action": "continue_with_unreranked_candidates",
                })
        maximum = max(1, int(self.max_context_chars))
        base_budget = maximum if not candidates else max(1, maximum // 3)
        base_content = view.content[:base_budget]
        remaining = maximum - len(base_content)
        sections: list[str] = []
        included: list[str] = list(view.included_source_ids)
        for candidate in candidates:
            label = (
                f"[Retrieved {candidate.source_id} {candidate.start}:{candidate.end} "
                f"via {candidate.retriever}; score={candidate.score:.4f}]\n"
            )
            section = label + candidate.text
            if len(section) > remaining:
                section = section[:remaining]
            if not section:
                break
            sections.append(section)
            included.append(candidate.source_id)
            remaining -= len(section)
            if remaining <= 0:
                break
        content = base_content
        if sections:
            content = "\n\n".join(part for part in (content, *sections) if part)
        content = content[:maximum]
        return MemoryView(
            content=content,
            available_operations=view.available_operations,
            included_source_ids=tuple(dict.fromkeys(included)),
        )

    def execute(self, operation: MemoryOperation, run_state: RunState) -> MemoryResult:
        return self.base.execute(operation, run_state)


def _lexical_candidates(
    query: str,
    records: tuple[SourceRecord, ...],
    *,
    max_results: int = 8,
    slice_chars: int = 900,
) -> list[object]:
    from .plugin_contracts import RetrievalCandidate

    terms = {item.casefold() for item in re.findall(r"[A-Za-z0-9]+", query) if len(item) >= 3}
    ranked: list[tuple[float, int, int, RetrievalCandidate]] = []
    for source_index, source in enumerate(records):
        lowered = source.text.casefold()
        positions = [lowered.find(term) for term in terms]
        positions = [position for position in positions if position >= 0]
        if not positions:
            continue
        center = min(positions)
        start = max(0, center - slice_chars // 4)
        end = min(len(source.text), start + slice_chars)
        score = sum(1 for term in terms if term in lowered) / max(1, len(terms))
        candidate = RetrievalCandidate(
            source.id, start, end, source.text[start:end], score, "builtin:lexical"
        )
        ranked.append((-score, source_index, start, candidate))
    ranked.sort(key=lambda item: item[:3])
    return [item[3] for item in ranked[:max_results]]
