"""Pure, bounded state mechanics for the disabled model-owned workspace test."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
import hashlib
import json
from typing import Any, Mapping, Sequence

from .contracts import MemoryOperation, MemoryView, RunState
from .memory import HISTORY_SOURCE_ID, history_text


@dataclass(frozen=True)
class WorkspaceSettings:
    max_iterations: int = 8
    max_pins: int = 24
    max_pin_chars: int = 24_000
    max_pin_slice_chars: int = 6_000
    review_on_finish: bool = True
    min_iterations: int = 1
    first_pass_instruction: str = ""
    second_pass_instruction: str = ""


@dataclass(frozen=True)
class WorkspacePinRequest:
    action: str
    source_id: str | None = None
    start: int = 0
    length: int | None = None
    label: str = ""
    reason: str = ""
    pin_id: str | None = None


@dataclass(frozen=True)
class WorkspacePin:
    pin_id: str
    source_id: str
    start: int
    end: int
    text: str
    source_name: str
    origin: str
    final_url: str | None
    source_sha256: str | None
    label: str
    reason: str


@dataclass(frozen=True)
class WorkspaceModelStep:
    draft: str | None = None
    memory_operations: tuple[MemoryOperation, ...] = ()
    search_queries: tuple[str, ...] = ()
    fetch_result_ids: tuple[str, ...] = ()
    pin_operations: tuple[WorkspacePinRequest, ...] = ()
    finish: bool = False
    errors: tuple[str, ...] = ()
    parse_error: str | None = None


@dataclass
class WorkspaceState:
    draft: str = ""
    pins: dict[str, WorkspacePin] = field(default_factory=dict)
    revision: int = 0
    finish_requested: bool = False
    review_completed: bool = False
    latest_results: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class WorkspaceMutation:
    added: tuple[str, ...] = ()
    removed: tuple[str, ...] = ()
    errors: tuple[str, ...] = ()


def parse_workspace_settings(value: Mapping[str, Any]) -> WorkspaceSettings:
    if not isinstance(value, Mapping):
        raise ValueError("workspace settings must be a table")
    allowed = {
        "max_iterations", "min_iterations", "max_pins", "max_pin_chars",
        "max_pin_slice_chars", "review_on_finish", "first_pass_instruction",
        "second_pass_instruction",
    }
    unknown = sorted(set(value) - allowed)
    if unknown:
        raise ValueError(f"workspace settings has unsupported fields: {', '.join(unknown)}")
    defaults = WorkspaceSettings()
    values: dict[str, Any] = {}
    for name in ("max_iterations", "max_pins", "max_pin_chars", "max_pin_slice_chars"):
        item = value.get(name, getattr(defaults, name))
        if isinstance(item, bool) or not isinstance(item, int) or item < 1:
            raise ValueError(f"workspace.{name} must be a positive integer")
        values[name] = item
    minimum = value.get("min_iterations", defaults.min_iterations)
    if isinstance(minimum, bool) or not isinstance(minimum, int) or minimum < 1:
        raise ValueError("workspace.min_iterations must be a positive integer")
    if minimum > values["max_iterations"]:
        raise ValueError("workspace.min_iterations must not exceed max_iterations")
    review = value.get("review_on_finish", defaults.review_on_finish)
    if not isinstance(review, bool):
        raise ValueError("workspace.review_on_finish must be true or false")
    instructions: dict[str, str] = {}
    for name in ("first_pass_instruction", "second_pass_instruction"):
        instruction = value.get(name, getattr(defaults, name))
        if not isinstance(instruction, str):
            raise ValueError(f"workspace.{name} must be a string")
        instructions[name] = instruction
    if values["max_pin_slice_chars"] > values["max_pin_chars"]:
        raise ValueError("workspace.max_pin_slice_chars must not exceed max_pin_chars")
    return WorkspaceSettings(
        **values, review_on_finish=review, min_iterations=minimum, **instructions,
    )


def workspace_schema(*, memory_enabled: bool, search_enabled: bool,
                     fetch_enabled: bool, review: bool = False) -> dict[str, Any]:
    properties: dict[str, Any] = {"draft": {"type": "string"}, "finish": {"type": "boolean"}}
    required = ["draft", "finish"]
    if not review:
        if memory_enabled:
            properties["memory_operations"] = {
                "type": "array", "items": {"type": "object", "properties": {
                    "action": {"type": "string", "enum": ["list", "search", "read"]},
                    "source_id": {"type": "string"}, "query": {"type": "string"},
                    "start": {"type": "integer", "minimum": 0}, "length": {"type": "integer", "minimum": 1},
                }, "required": ["action"], "additionalProperties": False},
            }
            required.append("memory_operations")
        if search_enabled:
            properties["search_queries"] = {"type": "array", "items": {"type": "string"}}
            required.append("search_queries")
        if fetch_enabled:
            properties["fetch_result_ids"] = {"type": "array", "items": {"type": "string"}}
            required.append("fetch_result_ids")
        properties["pin_operations"] = {"type": "array", "items": {"type": "object", "properties": {
            "action": {"type": "string", "enum": ["pin", "unpin"]},
            "source_id": {"type": "string"}, "start": {"type": "integer", "minimum": 0},
            "length": {"type": "integer", "minimum": 1}, "label": {"type": "string"},
            "reason": {"type": "string"}, "pin_id": {"type": "string"},
        }, "required": ["action"], "additionalProperties": False}}
        required.append("pin_operations")
    return {"type": "object", "properties": properties, "required": required, "additionalProperties": False}


def _strings(value: Any, field: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if not isinstance(value, list):
        return (), (f"{field} must be an array",)
    accepted: list[str] = []
    errors: list[str] = []
    for index, item in enumerate(value):
        if not isinstance(item, str):
            errors.append(f"{field}[{index}] must be a string")
        elif item.strip():
            accepted.append(item.strip())
    return tuple(accepted), tuple(errors)


def _memory_operations(value: Any) -> tuple[tuple[MemoryOperation, ...], tuple[str, ...]]:
    if not isinstance(value, list):
        return (), ("memory_operations must be an array",)
    operations: list[MemoryOperation] = []
    errors: list[str] = []
    allowed = {"action", "source_id", "query", "start", "length"}
    for index, item in enumerate(value):
        prefix = f"memory_operations[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        extra = sorted(set(item) - allowed)
        if extra:
            errors.append(f"{prefix} has unsupported fields: {', '.join(extra)}")
            continue
        action, start, length = item.get("action"), item.get("start", 0), item.get("length")
        source_id, query = item.get("source_id"), item.get("query")
        if action not in {"list", "search", "read"}:
            errors.append(f"{prefix}.action must be one of: list, search, read")
        elif isinstance(start, bool) or not isinstance(start, int) or start < 0:
            errors.append(f"{prefix}.start must be an integer greater than or equal to 0")
        elif length is not None and (isinstance(length, bool) or not isinstance(length, int) or length < 1):
            errors.append(f"{prefix}.length must be a positive integer")
        elif action == "read" and (not isinstance(source_id, str) or not source_id.strip()):
            errors.append(f"{prefix}.source_id is required for read")
        elif action == "search" and (not isinstance(query, str) or not query.strip()):
            errors.append(f"{prefix}.query is required for search")
        else:
            operations.append(MemoryOperation(action, source_id.strip() if isinstance(source_id, str) else None, query.strip() if isinstance(query, str) else None, start, length))
    return tuple(operations), tuple(errors)


def _pin_operations(value: Any) -> tuple[tuple[WorkspacePinRequest, ...], tuple[str, ...]]:
    if not isinstance(value, list):
        return (), ("pin_operations must be an array",)
    requests: list[WorkspacePinRequest] = []
    errors: list[str] = []
    allowed = {"action", "source_id", "start", "length", "label", "reason", "pin_id"}
    for index, item in enumerate(value):
        prefix = f"pin_operations[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        extra = sorted(set(item) - allowed)
        if extra:
            errors.append(f"{prefix} has unsupported fields: {', '.join(extra)}")
            continue
        action = item.get("action")
        if action == "unpin":
            if not isinstance(item.get("pin_id"), str) or not item["pin_id"].strip():
                errors.append(f"{prefix}.pin_id is required for unpin")
            else:
                requests.append(WorkspacePinRequest("unpin", pin_id=item["pin_id"].strip()))
            continue
        source_id, start, length = item.get("source_id"), item.get("start", 0), item.get("length")
        if action != "pin":
            errors.append(f"{prefix}.action must be one of: pin, unpin")
        elif not isinstance(source_id, str) or not source_id.strip():
            errors.append(f"{prefix}.source_id is required for pin")
        elif isinstance(start, bool) or not isinstance(start, int) or start < 0:
            errors.append(f"{prefix}.start must be an integer greater than or equal to 0")
        elif isinstance(length, bool) or not isinstance(length, int) or length < 1:
            errors.append(f"{prefix}.length must be a positive integer")
        else:
            label, reason = item.get("label", ""), item.get("reason", "")
            if not isinstance(label, str) or not isinstance(reason, str):
                errors.append(f"{prefix}.label and .reason must be strings")
            else:
                requests.append(WorkspacePinRequest("pin", source_id.strip(), start, length, label, reason))
    return tuple(requests), tuple(errors)


def parse_workspace_output(text: str, *, memory_enabled: bool, search_enabled: bool,
                           fetch_enabled: bool, review: bool = False) -> WorkspaceModelStep:
    try:
        payload = json.loads(text)
    except (TypeError, ValueError):
        return WorkspaceModelStep(draft=text if isinstance(text, str) and text.strip() else None, parse_error="workspace output was not a JSON object")
    if not isinstance(payload, dict):
        return WorkspaceModelStep(draft=text if isinstance(text, str) and text.strip() else None, parse_error="workspace output was not a JSON object")
    schema = workspace_schema(
        memory_enabled=memory_enabled,
        search_enabled=search_enabled,
        fetch_enabled=fetch_enabled,
        review=review,
    )
    label = "workspace review output" if review else "workspace output"
    errors: list[str] = []
    unexpected = sorted(set(payload) - set(schema["properties"]))
    if unexpected:
        errors.append(f"{label} has unsupported fields: {', '.join(unexpected)}")
    for required in schema["required"]:
        if required not in payload:
            errors.append(f"{label} is missing required field: {required}")
    draft = payload.get("draft")
    if "draft" in payload and not isinstance(draft, str):
        errors.append("draft must be a string")
        draft = None
    if isinstance(draft, str) and not draft.strip():
        draft = None
    if draft is None and "draft" not in payload:
        for field in ("answer", "response", "content"):
            candidate = payload.get(field)
            if isinstance(candidate, str) and candidate.strip():
                draft = candidate
                errors.append(f"{label} used alternate prose field: {field}")
                break
    finish = payload.get("finish", False)
    if not isinstance(finish, bool):
        errors.append("finish must be true or false")
        finish = False
    memory_operations: tuple[MemoryOperation, ...] = ()
    search_queries: tuple[str, ...] = ()
    fetch_result_ids: tuple[str, ...] = ()
    pin_operations: tuple[WorkspacePinRequest, ...] = ()
    if not review:
        if memory_enabled and "memory_operations" in payload:
            memory_operations, field_errors = _memory_operations(payload["memory_operations"]); errors.extend(field_errors)
        if search_enabled and "search_queries" in payload:
            search_queries, field_errors = _strings(payload["search_queries"], "search_queries"); errors.extend(field_errors)
        if fetch_enabled and "fetch_result_ids" in payload:
            fetch_result_ids, field_errors = _strings(payload["fetch_result_ids"], "fetch_result_ids"); errors.extend(field_errors)
        if "pin_operations" in payload:
            pin_operations, field_errors = _pin_operations(payload["pin_operations"]); errors.extend(field_errors)
    return WorkspaceModelStep(draft, memory_operations, search_queries, fetch_result_ids, pin_operations, finish, tuple(errors))


def _current_turn(run_state: RunState) -> str:
    return next((item.get("content", "") for item in reversed(run_state.history) if item.get("role") == "user"), run_state.question)


def _pin_text(pin: WorkspacePin) -> str:
    provenance = f"source: {pin.source_name}\norigin: {pin.origin}"
    if pin.final_url:
        provenance += f"\nfinal URL: {pin.final_url}"
    if pin.source_sha256:
        provenance += f"\nsha256: {pin.source_sha256}"
    return f"[Pinned {pin.pin_id} {pin.source_id} {pin.start}:{pin.end}]\n{provenance}\nmodel-written label: {pin.label}\nmodel-written reason: {pin.reason}\n\n{pin.text}"


def build_workspace_messages(*, core_prompt: str, run_state: RunState,
                             memory_view: MemoryView, state: WorkspaceState,
                             review: bool = False, iteration: int = 1,
                             min_iterations: int = 1,
                             first_pass_instruction: str = "",
                             second_pass_instruction: str = "") -> list[dict[str, str]]:
    parts = [
        (
            "For this workspace condition, `draft` replaces the core prompt's `answer` field. "
            "Keep the complete current chat response in `draft` on every call."
        ),
        f"Starting question:\n{run_state.question}", f"Current user turn:\n{_current_turn(run_state)}",
        f"Current draft:\n{state.draft}",
        "Exact model-selected pins:\n" + "\n\n".join(_pin_text(pin) for pin in state.pins.values()) if state.pins else "Exact model-selected pins:\n(none)",
    ]
    if review:
        parts.insert(1, (
            "This is the final tool-free review. Inspect and correct the complete current draft "
            "against the core instructions and exact pins. Keep the complete revised response "
            "in `draft`. Only the complete draft and exact pins are available during this review. "
            "Do not request tool work. Do not produce a separate critique."
        ))
    else:
        if memory_view.available_operations:
            memory_guidance = (
                "The Memory catalog lists material; it is not the material itself. Memory reads "
                "return bounded slices, so use targeted searches or additional reads with offsets "
                "when the current slice does not contain the support you need."
            )
            memory_label = "Memory catalog"
        else:
            memory_guidance = (
                "The Memory context below contains the full source and conversation text available "
                "for this call. Use that material directly; Memory operations are not available."
            )
            memory_label = "Full Memory context"
        parts.insert(1, (
            "This is an iterative workspace. Use the available fields to gather and preserve "
            f"evidence while you improve one persistent draft. {memory_guidance} Tool results are "
            "available only on the next workspace call. "
            "If any `memory_operations`, `search_queries`, or `fetch_result_ids` entry is non-empty, "
            "set `finish` to false. Pin only exact source or conversation ranges displayed in results "
            "from an earlier workspace call; do not guess offsets. Pins persist, and the final review "
            "sees only the complete draft and exact pins. Set `finish` to true only on a later call "
            "with no new tool work, after you have checked the material claims and coverage against "
            "the returned evidence, corrected the draft, and kept needed support in pins. Do not "
            "finish merely because a draft exists."
        ))
        pass_instruction = (
            first_pass_instruction if iteration == 1
            else second_pass_instruction if iteration == 2
            else ""
        )
        if pass_instruction.strip():
            parts.insert(2, f"Workspace pass {iteration} instruction:\n{pass_instruction}")
        if min_iterations > 1:
            if iteration < min_iterations:
                pass_guidance = (
                    f"This experiment requires at least {min_iterations} normal workspace calls; "
                    f"this is pass {iteration}. Build the strongest complete draft you can now and "
                    "set `finish` to false. On the next required pass, re-read the complete evidence "
                    "and the user request, check every material issue, deadline, exception, practical "
                    "step, and source-supported claim, then correct omissions or errors."
                )
            else:
                pass_guidance = (
                    f"This is required pass {iteration} of {min_iterations}. Re-read the complete "
                    "evidence and user request, compare them against the current draft, and correct "
                    "material omissions, errors, deadlines, exceptions, practical steps, and weak "
                    "source support. Return the complete revised draft. Do not repeat it unchanged "
                    "without first performing this check. You may set `finish` to true when done."
                )
            parts.insert(2, pass_guidance)
        if memory_view.content:
            parts.append(f"{memory_label}:\n{memory_view.content}")
        if state.latest_results:
            parts.append("New results since the prior workspace call:\n" + "\n\n".join(state.latest_results))
    return [{"role": "system", "content": core_prompt}, {"role": "user", "content": "\n\n".join(parts)}]


def update_draft(state: WorkspaceState, candidate: str | None) -> bool:
    if not isinstance(candidate, str) or not candidate.strip() or candidate == state.draft:
        return False
    state.draft = candidate
    state.revision += 1
    return True


def _source_text(request: WorkspacePinRequest, run_state: RunState) -> tuple[str, str, str, str | None, str | None] | None:
    if request.source_id == HISTORY_SOURCE_ID:
        return history_text(run_state), "Stored conversation", "append-only conversation", None, None
    if request.source_id is None or request.source_id not in run_state.sources:
        return None
    record = run_state.sources[request.source_id]
    return record.text, record.name, record.origin, record.final_url, record.sha256


def apply_pin_operations(state: WorkspaceState, operations: Sequence[WorkspacePinRequest],
                         run_state: RunState, settings: WorkspaceSettings) -> WorkspaceMutation:
    added: list[str] = []
    removed: list[str] = []
    errors: list[str] = []
    for request in operations:
        if request.action == "unpin":
            if not request.pin_id or request.pin_id not in state.pins:
                errors.append(f"workspace pin {request.pin_id or '<missing>'} does not exist")
            else:
                del state.pins[request.pin_id]
                removed.append(request.pin_id)
            continue
        if request.action != "pin":
            errors.append(f"workspace pin action {request.action!r} is unsupported")
            continue
        source = _source_text(request, run_state)
        if source is None:
            errors.append(f"workspace pin source {request.source_id!r} does not exist")
            continue
        text, name, origin, final_url, source_sha256 = source
        if isinstance(request.start, bool) or not isinstance(request.start, int) or request.start < 0:
            errors.append("workspace pin start must be an integer greater than or equal to 0")
            continue
        if isinstance(request.length, bool) or not isinstance(request.length, int) or request.length < 1:
            errors.append("workspace pin length must be a positive integer")
            continue
        if request.length > settings.max_pin_slice_chars:
            errors.append("workspace pin length exceeds max_pin_slice_chars")
            continue
        end = request.start + request.length
        if request.start >= len(text) or end > len(text):
            errors.append("workspace pin slice is empty or outside the immutable source")
            continue
        exact = text[request.start:end]
        digest = hashlib.sha256(exact.encode()).hexdigest()
        pin_id = "pin-" + hashlib.sha256(f"{request.source_id}:{request.start}:{end}:{digest}".encode()).hexdigest()[:16]
        if pin_id in state.pins:
            continue
        if len(state.pins) >= settings.max_pins:
            errors.append("workspace pin count exceeds max_pins")
            continue
        if sum(len(pin.text) for pin in state.pins.values()) + len(exact) > settings.max_pin_chars:
            errors.append("workspace pinned text exceeds max_pin_chars")
            continue
        state.pins[pin_id] = WorkspacePin(pin_id, request.source_id or "", request.start, end, exact, name, origin, final_url, source_sha256, request.label, request.reason)
        added.append(pin_id)
    return WorkspaceMutation(tuple(added), tuple(removed), tuple(errors))


def start_workspace_turn(state: WorkspaceState) -> None:
    state.finish_requested = False
    state.review_completed = False
    state.latest_results.clear()


def workspace_snapshot(state: WorkspaceState, settings: WorkspaceSettings, *, turn: int) -> dict[str, Any]:
    return {"turn": turn, "settings": asdict(settings), "draft": state.draft, "revision": state.revision,
            "pins": [asdict(pin) for pin in state.pins.values()], "finish_requested": state.finish_requested,
            "review_completed": state.review_completed, "latest_results": list(state.latest_results)}
