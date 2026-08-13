"""Movable first-demo Analyze, Research, and Answer stages."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from .contracts import MemoryOperation, StageContext, StageResult


def _stage_schema() -> dict[str, Any]:
    # Adapters may insist on structured output.  Parsing remains best effort:
    # useful free text is preserved by the model bridge and never discarded.
    return {
        "type": "object",
        "properties": {
            "answer": {"type": "string"},
            "notes": {"type": "array", "items": {"type": "string"}},
            "search_queries": {"type": "array", "items": {"type": "string"}},
            "memory_operations": {"type": "array", "items": {"type": "object"}},
        },
        "required": ["answer", "notes", "search_queries", "memory_operations"],
        "additionalProperties": False,
    }


def _parse_object(text: str) -> dict[str, Any] | None:
    try:
        value = json.loads(text)
    except (TypeError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def _operations(value: Any) -> tuple[MemoryOperation, ...]:
    if not isinstance(value, list):
        return ()
    results: list[MemoryOperation] = []
    for item in value:
        if not isinstance(item, dict) or item.get("action") not in {"list", "search", "read"}:
            continue
        try:
            results.append(MemoryOperation(
                action=item["action"], source_id=item.get("source_id"),
                query=item.get("query"), start=max(0, int(item.get("start", 0))),
                length=(int(item["length"]) if item.get("length") is not None else None),
            ))
        except (TypeError, ValueError):
            continue
    return tuple(results)


@dataclass(frozen=True)
class PromptStage:
    """A narrow stage that asks the selected model and reports requested work."""

    name: str
    model: Any

    def run(self, context: StageContext) -> StageResult:
        messages = [
            {"role": "system", "content": context.prompt},
            {"role": "user", "content": self._request(context)},
        ]
        result = self.model.call(messages, schema=_stage_schema())
        payload = _parse_object(result.text)
        if payload is None:
            if self.name == "answer":
                return StageResult(final_answer=result.text or None, raw_output=result.text or None)
            return StageResult(notes=(result.text,) if result.text else (), raw_output=result.text or None)

        notes = tuple(note for note in payload.get("notes", []) if isinstance(note, str) and note.strip())
        queries = tuple(query for query in payload.get("search_queries", []) if isinstance(query, str) and query.strip())
        answer = payload.get("answer")
        # Only the Answer stage controls the displayed response.  An accidental
        # intermediate answer is a note, not a hidden rewrite or gate.
        if self.name != "answer" and isinstance(answer, str) and answer.strip():
            notes = (*notes, answer)
            answer = None
        return StageResult(
            notes=notes,
            memory_operations=_operations(payload.get("memory_operations")),
            search_queries=queries,
            final_answer=answer if isinstance(answer, str) and answer.strip() else None,
            raw_output=result.text or None,
        )

    def _request(self, context: StageContext) -> str:
        # Memory owns stored history.  The lexical strategy keeps it outside
        # active context behind list/search/read, while full_context and Raw
        # deliberately provide it in their MemoryView.  Only the current user
        # turn is always active so a follow-up remains intelligible.
        current_turn = next((
            message.get("content", "")
            for message in reversed(context.run_state.history)
            if message.get("role") == "user"
        ), context.run_state.question)
        return "\n\n".join(part for part in (
            f"Starting question:\n{context.run_state.question}",
            f"Current user turn:\n{current_turn}" if current_turn else "",
            "Prior stage and memory notes:\n" + "\n".join(context.run_state.notes)
            if context.run_state.notes else "",
            f"Active context:\n{context.memory.content}" if context.memory.content else "",
            "For a final answer, put the response in `answer`. For research, use "
            "`search_queries` and `memory_operations` only when useful.",
        ) if part)


class AnalyzeStage(PromptStage):
    def __init__(self, model: Any):
        super().__init__("analyze", model)


class ResearchStage(PromptStage):
    def __init__(self, model: Any):
        super().__init__("research", model)


class AnswerStage(PromptStage):
    def __init__(self, model: Any):
        super().__init__("answer", model)


STAGE_REGISTRY = {
    "analyze": AnalyzeStage,
    "research": ResearchStage,
    "answer": AnswerStage,
}


def build_stages(names: tuple[str, ...] | list[str], model: Any) -> list[PromptStage]:
    stages: list[PromptStage] = []
    for name in names:
        try:
            stages.append(STAGE_REGISTRY[name](model))
        except KeyError as exc:
            raise ValueError(f"unknown configured stage: {name}") from exc
    return stages
