"""The two deliberately small, swappable source-context strategies."""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from dataclasses import dataclass
import heapq
import re
from time import perf_counter

from .contracts import MemoryOperation, MemoryResult, MemoryView, RunState, SourceRecord


HISTORY_SOURCE_ID = "__history__"
_LEXICAL_STOP_WORDS = frozenset({
    "the", "and", "for", "that", "with", "from", "what", "when", "where",
    "which", "this", "into", "uses", "provide",
})
_MAX_LEXICAL_WINDOWS = 256


def _meaningful_terms(query: str) -> list[str]:
    return [
        term.casefold()
        for term in re.findall(r"[A-Za-z0-9]+", query)
        if len(term) >= 3 and term.casefold() not in _LEXICAL_STOP_WORDS
    ]


def _compiled_terms(query: str) -> tuple[tuple[str, re.Pattern[str]], ...]:
    return tuple(
        (term, re.compile(rf"(?<![A-Za-z0-9]){re.escape(term)}(?![A-Za-z0-9])"))
        for term in dict.fromkeys(_meaningful_terms(query))
    )


def _lexical_passages(
    terms: tuple[tuple[str, re.Pattern[str]], ...],
    source_id: str,
    text: str,
    source_index: int,
    *,
    window_chars: int = 900,
) -> list[tuple[int, int, int, int, int, str, str]]:
    if not terms or not text:
        return []
    lowered = text.casefold()
    normalized_query = " ".join(term for term, _pattern in terms)
    bounds: set[tuple[int, int]] = set()
    positions: dict[str, list[int]] = {}
    for term, pattern in terms:
        term_positions: list[int] = []
        for match in pattern.finditer(lowered):
            term_positions.append(match.start())
            start = max(0, match.start() - 225)
            end = min(len(text), start + window_chars)
            bounds.add((start, end))
        positions[term] = term_positions

    def scored_passage(
        bound: tuple[int, int],
    ) -> tuple[int, int, int, int, int, str, str]:
        start, end = bound
        window = lowered[start:end]
        coverage = sum(
            bisect_left(term_positions, end - len(term)) > bisect_left(term_positions, start)
            for term, term_positions in positions.items()
        )
        occurrences = sum(
            bisect_right(term_positions, end - len(term)) - bisect_left(term_positions, start)
            for term, term_positions in positions.items()
        )
        normalized_window = " ".join(re.findall(r"[a-z0-9]+", window))
        phrase = int(normalized_query in normalized_window)
        return (-coverage, -occurrences, -phrase, source_index, start, source_id, text[start:end])

    passages = heapq.nsmallest(
        _MAX_LEXICAL_WINDOWS,
        (scored_passage(bound) for bound in bounds),
        key=lambda item: item[:5],
    )
    passages.sort(key=lambda item: item[:5])
    return passages


def _diverse_passages(
    passages: list[tuple[int, int, int, int, int, str, str]],
    maximum: int,
    compiled_terms: tuple[tuple[str, re.Pattern[str]], ...],
) -> list[tuple[int, int, int, int, int, str, str]]:
    """Represent each matching source and suppress heavily overlapping windows."""
    ranked = sorted(enumerate(passages), key=lambda item: item[1][:5])
    by_source: dict[str, list[int]] = {}
    passage_terms = {
        index: {term for term, pattern in compiled_terms if pattern.search(passage[6])}
        for index, passage in enumerate(passages)
    }
    for index, passage in ranked:
        by_source.setdefault(passage[5], []).append(index)
    selected_indexes: list[int] = []
    selected_index_set: set[int] = set()

    def add_if_distinct(index: int) -> bool:
        passage = passages[index]
        start = passage[4]
        end = start + len(passage[6])
        for existing_index in selected_indexes:
            existing = passages[existing_index]
            if existing[5] != passage[5]:
                continue
            other_start = existing[4]
            other_end = other_start + len(existing[6])
            overlap = max(0, min(end, other_end) - max(start, other_start))
            if overlap > min(end - start, other_end - other_start) // 2:
                return False
        selected_indexes.append(index)
        selected_index_set.add(index)
        return True

    for source_passages in by_source.values():
        add_if_distinct(source_passages[0])
        if len(selected_indexes) >= maximum:
            return [passages[index] for index in selected_indexes]
    while len(selected_indexes) < maximum:
        covered = set().union(*(passage_terms[index] for index in selected_indexes))
        remaining = [index for index, _passage in ranked if index not in selected_index_set]
        remaining.sort(key=lambda index: (
            -len(passage_terms[index] - covered),
            *passages[index][:5],
        ))
        if not any(add_if_distinct(index) for index in remaining):
            break
    return [passages[index] for index in selected_indexes]


def _source_catalog(records: tuple[SourceRecord, ...], history: str) -> str:
    lines = ["Available sources:"]
    for record in records:
        location = record.final_url or record.origin
        lines.append(f"- {record.id}: {record.name} ({len(record.text)} chars; {location})")
    if history:
        lines.append(f"- {HISTORY_SOURCE_ID}: stored conversation ({len(history)} chars)")
    return "\n".join(lines)


def history_text(run_state: RunState) -> str:
    """Return the canonical append-only conversation text and offset space."""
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
        history = history_text(run_state)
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
            content=_source_catalog(_records(run_state), history_text(run_state)),
            available_operations=("list", "search", "read"),
        )

    def execute(self, operation: MemoryOperation, run_state: RunState) -> MemoryResult:
        started = perf_counter()
        records = _records(run_state)
        history = history_text(run_state)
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
        compiled_terms = _compiled_terms(operation.query)
        if not compiled_terms:
            return MemoryResult(operation=operation, content="", source_ids=())
        candidates = [(record.id, record.text) for record in records]
        if history:
            candidates.append((HISTORY_SOURCE_ID, history))
        passages: list[tuple[int, int, int, int, int, str, str]] = []
        for source_index, (source_id, text) in enumerate(candidates):
            passages.extend(_lexical_passages(compiled_terms, source_id, text, source_index))
        passages = _diverse_passages(
            passages, self.max_search_results, compiled_terms
        )
        passages = passages[operation.start:]
        entries: list[str] = []
        source_ids: list[str] = []
        remaining = min(operation.length or self.slice_chars, self.slice_chars)
        text_by_source_id = dict(candidates)
        for _coverage, _occurrences, _phrase, _source_index, start, source_id, passage in passages:
            if remaining < 1:
                break
            source_text = text_by_source_id[source_id]
            maximum_body = min(len(passage), len(source_text) - start)
            body_length = min(
                maximum_body,
                max(0, remaining - len(f"[{source_id} {start}:{start + maximum_body}]\n")),
            )
            while body_length and (
                len(f"[{source_id} {start}:{start + body_length}]\n") + body_length > remaining
            ):
                body_length -= 1
            if body_length < 1:
                break
            end = start + body_length
            header = f"[{source_id} {start}:{end}]\n"
            entry = header + source_text[start:end]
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
        base_lines: list[str] = []
        base_size = 0
        for line in view.content.splitlines():
            line_size = len(line) + (1 if base_lines else 0)
            if base_size + line_size > base_budget:
                break
            base_lines.append(line)
            base_size += line_size
        base_content = "\n".join(base_lines)
        remaining = maximum - len(base_content)
        sections: list[str] = []
        included: list[str] = list(view.included_source_ids)
        for candidate in candidates:
            label = (
                f"[Retrieved {candidate.source_id} {candidate.start}:{candidate.end} "
                f"via {candidate.retriever}; score={candidate.score:.4f}]\n"
            )
            section = label + candidate.text
            separator_size = 2 if base_content or sections else 0
            if separator_size + len(section) > remaining:
                break
            sections.append(section)
            included.append(candidate.source_id)
            remaining -= separator_size + len(section)
            if remaining <= 0:
                break
        content = base_content
        if sections:
            content = "\n\n".join(part for part in (content, *sections) if part)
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
    compiled_terms = _compiled_terms(query)
    for source_index, source in enumerate(records):
        passages.extend(_lexical_passages(
            compiled_terms, source.id, source.text, source_index, window_chars=slice_chars
        ))
    terms = {term for term, _pattern in compiled_terms}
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
        in _diverse_passages(passages, max_results, compiled_terms)
    ]
