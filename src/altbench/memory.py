"""The two deliberately small, swappable source-context strategies."""

from __future__ import annotations

from dataclasses import dataclass
import re
from time import perf_counter

from .contracts import MemoryOperation, MemoryResult, MemoryView, RunState, SourceRecord


HISTORY_SOURCE_ID = "__history__"
_LEXICAL_STOP_WORDS = frozenset({
    "the", "and", "for", "that", "with", "from", "what", "when", "where",
    "which", "this", "into", "uses", "provide",
})


def _meaningful_terms(query: str) -> list[str]:
    return [
        term.casefold()
        for term in re.findall(r"[A-Za-z0-9]+", query)
        if len(term) >= 3 and term.casefold() not in _LEXICAL_STOP_WORDS
    ]


def _lexical_passages(
    query: str,
    source_id: str,
    text: str,
    source_index: int,
    *,
    window_chars: int = 900,
) -> list[tuple[int, int, int, int, int, str, str]]:
    terms = list(dict.fromkeys(_meaningful_terms(query)))
    if not terms or not text:
        return []
    lowered = text.casefold()
    normalized_query = " ".join(terms)
    bounds: set[tuple[int, int]] = set()
    for term in terms:
        for match in re.finditer(rf"(?<![A-Za-z0-9]){re.escape(term)}(?![A-Za-z0-9])", lowered):
            start = max(0, match.start() - 225)
            end = min(len(text), start + window_chars)
            bounds.add((start, end))
    passages: list[tuple[int, int, int, int, int, str, str]] = []
    for start, end in bounds:
        window = lowered[start:end]
        coverage = sum(term in re.findall(r"[a-z0-9]+", window) for term in terms)
        occurrences = sum(len(re.findall(rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])", window)) for term in terms)
        normalized_window = " ".join(re.findall(r"[a-z0-9]+", window))
        phrase = int(normalized_query in normalized_window)
        passages.append((-coverage, -occurrences, -phrase, source_index, start, source_id, text[start:end]))
    passages.sort(key=lambda item: item[:5])
    return passages


def _diverse_passages(
    passages: list[tuple[int, int, int, int, int, str, str]],
    maximum: int,
    query_terms: set[str],
) -> list[tuple[int, int, int, int, int, str, str]]:
    """Represent each matching source and suppress heavily overlapping windows."""
    ranked = sorted(passages, key=lambda item: item[:5])
    by_source: dict[str, list[tuple[int, int, int, int, int, str, str]]] = {}
    for passage in ranked:
        by_source.setdefault(passage[5], []).append(passage)
    selected: list[tuple[int, int, int, int, int, str, str]] = []

    def add_if_distinct(passage: tuple[int, int, int, int, int, str, str]) -> bool:
        start = passage[4]
        end = start + len(passage[6])
        for existing in selected:
            if existing[5] != passage[5]:
                continue
            other_start = existing[4]
            other_end = other_start + len(existing[6])
            overlap = max(0, min(end, other_end) - max(start, other_start))
            if overlap > min(end - start, other_end - other_start) // 2:
                return False
        selected.append(passage)
        return True

    for source_passages in by_source.values():
        add_if_distinct(source_passages[0])
        if len(selected) >= maximum:
            return selected
    while len(selected) < maximum:
        covered = {
            term for passage in selected for term in query_terms
            if re.search(rf"(?<![A-Za-z0-9]){re.escape(term)}(?![A-Za-z0-9])", passage[6], re.IGNORECASE)
        }
        remaining = [passage for passage in ranked if passage not in selected]
        remaining.sort(key=lambda passage: (
            -sum(
                term not in covered and re.search(
                    rf"(?<![A-Za-z0-9]){re.escape(term)}(?![A-Za-z0-9])",
                    passage[6],
                    re.IGNORECASE,
                ) is not None
                for term in query_terms
            ),
            *passage[:5],
        ))
        if not any(add_if_distinct(passage) for passage in remaining):
            break
    return selected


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
        if not _meaningful_terms(operation.query):
            return MemoryResult(operation=operation, content="", source_ids=())
        candidates = [(record.id, record.text) for record in records]
        if history:
            candidates.append((HISTORY_SOURCE_ID, history))
        passages: list[tuple[int, int, int, int, int, str, str]] = []
        for source_index, (source_id, text) in enumerate(candidates):
            passages.extend(_lexical_passages(operation.query, source_id, text, source_index))
        passages = _diverse_passages(
            passages, self.max_search_results, set(_meaningful_terms(operation.query))
        )
        entries: list[str] = []
        source_ids: list[str] = []
        remaining = min(operation.length or self.slice_chars, self.slice_chars)
        for _coverage, _occurrences, _phrase, _source_index, start, source_id, passage in passages:
            if start < operation.start:
                continue
            if remaining < 1:
                break
            end = start + len(passage)
            header = f"[{source_id} {start}:{end}]\n"
            available = remaining - len(header)
            if available < 1:
                break
            if available < len(passage):
                end = start + available
                header = f"[{source_id} {start}:{end}]\n"
                available = remaining - len(header)
            entry = header + passage[:available]
            entries.append(entry)
            source_ids.append(source_id)
            remaining -= len(entry)
            if remaining > 0:
                remaining -= 1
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

    passages: list[tuple[int, int, int, int, int, str, str]] = []
    for source_index, source in enumerate(records):
        passages.extend(_lexical_passages(
            query, source.id, source.text, source_index, window_chars=slice_chars
        ))
    terms = set(_meaningful_terms(query))
    return [
        RetrievalCandidate(
            source_id,
            start,
            start + len(text),
            text,
            (-coverage) / max(1, len(terms)),
            "builtin:lexical",
        )
        for coverage, _occurrences, _phrase, _index, start, source_id, text
        in _diverse_passages(passages, max_results, terms)
    ]
