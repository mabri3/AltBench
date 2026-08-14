"""Movable first-demo Analyze, Research, and Answer stages."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from .contracts import MemoryOperation, StageContext, StageResult


def _stage_schema(
    *,
    notes_enabled: bool = True,
    memory_operations_enabled: bool = True,
    search_enabled: bool = True,
    fetch_selection_enabled: bool = True,
) -> dict[str, Any]:
    # Adapters may insist on structured output.  Parsing remains best effort:
    # useful free text is preserved by the model bridge and never discarded.
    properties: dict[str, Any] = {"answer": {"type": "string"}}
    required = ["answer"]
    if notes_enabled:
        properties["notes"] = {"type": "array", "items": {"type": "string"}}
        required.append("notes")
    if search_enabled:
        properties["search_queries"] = {"type": "array", "items": {"type": "string"}}
        required.append("search_queries")
    if memory_operations_enabled:
        properties["memory_operations"] = {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["list", "search", "read"]},
                    "source_id": {"type": "string"},
                    "query": {"type": "string"},
                    "start": {"type": "integer", "minimum": 0},
                    "length": {"type": "integer", "minimum": 1},
                },
                "required": ["action"],
                "additionalProperties": False,
            },
        }
        required.append("memory_operations")
    if fetch_selection_enabled:
        properties["fetch_result_ids"] = {"type": "array", "items": {"type": "string"}}
        required.append("fetch_result_ids")
    return {
        "type": "object",
        "properties": properties,
        "required": required,
        "additionalProperties": False,
    }


def _parse_object(text: str) -> dict[str, Any] | None:
    try:
        value = json.loads(text)
    except (TypeError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def _strings(value: Any, field: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if not isinstance(value, list):
        return (), (f"{field} must be an array",)
    strings: list[str] = []
    errors: list[str] = []
    for index, item in enumerate(value):
        if not isinstance(item, str):
            errors.append(f"{field}[{index}] must be a string")
        elif item.strip():
            strings.append(item.strip())
    return tuple(strings), tuple(errors)


def _operations(value: Any) -> tuple[tuple[MemoryOperation, ...], tuple[str, ...]]:
    if not isinstance(value, list):
        return (), ("memory_operations must be an array",)
    results: list[MemoryOperation] = []
    errors: list[str] = []
    allowed_fields = {"action", "source_id", "query", "start", "length"}
    for index, item in enumerate(value):
        prefix = f"memory_operations[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        unexpected = sorted(set(item) - allowed_fields)
        if unexpected:
            errors.append(f"{prefix} has unsupported fields: {', '.join(unexpected)}")
            continue
        action = item.get("action")
        if action not in {"list", "search", "read"}:
            errors.append(f"{prefix}.action must be one of: list, search, read")
            continue
        source_id = item.get("source_id")
        query = item.get("query")
        start = item.get("start", 0)
        length = item.get("length")
        if source_id is not None and not isinstance(source_id, str):
            errors.append(f"{prefix}.source_id must be a string")
            continue
        if query is not None and not isinstance(query, str):
            errors.append(f"{prefix}.query must be a string")
            continue
        if isinstance(start, bool) or not isinstance(start, int) or start < 0:
            errors.append(f"{prefix}.start must be an integer greater than or equal to 0")
            continue
        if length is not None and (
            isinstance(length, bool) or not isinstance(length, int) or length < 1
        ):
            errors.append(f"{prefix}.length must be an integer greater than or equal to 1")
            continue
        if action == "search" and (not isinstance(query, str) or not query.strip()):
            errors.append(f"{prefix}.query is required for search")
            continue
        if action == "read" and (not isinstance(source_id, str) or not source_id.strip()):
            errors.append(f"{prefix}.source_id is required for read")
            continue
        results.append(MemoryOperation(
            action=action,
            source_id=source_id.strip() if isinstance(source_id, str) else None,
            query=query.strip() if isinstance(query, str) else None,
            start=start,
            length=length,
        ))
    return tuple(results), tuple(errors)


@dataclass(frozen=True)
class PromptStage:
    """A narrow stage that asks the selected model and reports requested work."""

    name: str
    model: Any

    def run(self, context: StageContext) -> StageResult:
        notes_enabled = self.name != "answer"
        memory_operations_enabled = bool(context.memory.available_operations)
        messages = [
            {"role": "system", "content": context.prompt},
            {"role": "user", "content": self._request(context)},
        ]
        result = self.model.call(messages, schema=_stage_schema(
            notes_enabled=notes_enabled,
            memory_operations_enabled=memory_operations_enabled,
            search_enabled=context.search_enabled,
            fetch_selection_enabled=context.fetch_selection_enabled,
        ))
        payload = _parse_object(result.text)
        if payload is None:
            if self.name == "answer":
                return StageResult(final_answer=result.text or None, raw_output=result.text or None)
            return StageResult(raw_output=result.text or None)

        if notes_enabled:
            notes, note_errors = _strings(payload.get("notes"), "notes")
        else:
            notes, note_errors = (), ()
        if context.search_enabled:
            queries, query_errors = _strings(payload.get("search_queries"), "search_queries")
        else:
            queries, query_errors = (), ()
        if context.fetch_selection_enabled:
            fetch_result_ids, fetch_errors = _strings(
                payload.get("fetch_result_ids"), "fetch_result_ids"
            )
        else:
            fetch_result_ids, fetch_errors = (), ()
        if memory_operations_enabled:
            operations, operation_errors = _operations(payload.get("memory_operations"))
        else:
            operations, operation_errors = (), ()
        operation_errors = (*note_errors, *query_errors, *fetch_errors, *operation_errors)
        answer = payload.get("answer")
        # Only the Answer stage controls the displayed response.  An accidental
        # intermediate answer is a note, not a hidden rewrite or gate.
        if self.name != "answer" and isinstance(answer, str) and answer.strip():
            notes = (*notes, answer)
            answer = None
        return StageResult(
            notes=notes,
            memory_operations=operations,
            search_queries=queries,
            fetch_result_ids=fetch_result_ids,
            operation_errors=operation_errors,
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
        external_work = ""
        if context.search_enabled:
            external_work = (
                "For external research, put precise discovery requests in `search_queries`."
            )
            if context.fetch_selection_enabled:
                external_work += (
                    " To fetch a displayed result, put its exact current-turn ID in "
                    "`fetch_result_ids`, for example "
                    "[\"search-hit-0123456789abcdef\"]."
                )
        memory_work = ""
        if context.memory.available_operations:
            memory_work = (
                "Use `memory_operations` only when useful. Canonical work example: "
                "`memory_operations`: [{\"action\":\"list\"}, "
                "{\"action\":\"search\",\"query\":\"adverse action\"}, "
                "{\"action\":\"read\",\"source_id\":\"source-1\",\"start\":0,"
                "\"length\":1200}]."
            )
        return "\n\n".join(part for part in (
            f"Starting question:\n{context.run_state.question}",
            f"Current user turn:\n{current_turn}" if current_turn else "",
            "Latest stage notes:\n" + "\n".join(
                f"[{stage}]\n" + "\n".join(notes)
                for stage, notes in context.run_state.stage_notes.items() if notes
            ) if any(context.run_state.stage_notes.values()) else "",
            "Host observations:\n" + "\n".join(context.run_state.observations)
            if context.run_state.observations else "",
            f"Active context:\n{context.memory.content}" if context.memory.content else "",
            "For a final answer, put the response in `answer`.",
            memory_work,
            external_work,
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


def build_stages(
    names: tuple[str, ...] | list[str],
    model: Any,
    plugin_prompts: dict[str, str] | None = None,
) -> list[PromptStage]:
    stages: list[PromptStage] = []
    available_plugins = plugin_prompts or {}
    for name in names:
        if name.startswith("plugin:"):
            if name not in available_plugins:
                raise ValueError(f"unknown configured stage: {name}")
            stages.append(PromptStage(name, model))
            continue
        builtin_name = name.split(":", 1)[1] if name.startswith("builtin:") else name
        try:
            stages.append(STAGE_REGISTRY[builtin_name](model))
        except KeyError as exc:
            raise ValueError(f"unknown configured stage: {name}") from exc
    return stages
