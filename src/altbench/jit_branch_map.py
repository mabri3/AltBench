"""Small, source-grounded just-in-time legal branch-map component."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping

from .contracts import ModelClient, StageContext, StageResult


MAP_VERSION = "jit_branch_map.v3"


@dataclass(frozen=True)
class BranchMapFact:
    id: str
    text: str


@dataclass(frozen=True)
class BranchMapSource:
    id: str
    law_family: str
    authority_type: str
    citation: str
    locator: str
    text: str


@dataclass(frozen=True)
class BranchMapInput:
    question: str
    facts: tuple[BranchMapFact, ...]
    sources: tuple[BranchMapSource, ...]
    source_boundary: str


@dataclass(frozen=True)
class BranchMapResult:
    map: Mapping[str, Any] | None
    raw_output: str
    validation_errors: tuple[str, ...] = ()
    reference_warnings: tuple[str, ...] = ()
    model_diagnostics: tuple[str, ...] = ()
    metrics: Mapping[str, Any] = field(default_factory=dict)

    @property
    def valid(self) -> bool:
        return self.map is not None and not self.validation_errors


def branch_map_schema() -> dict[str, Any]:
    """Return the small interchange shape used by the compiler."""
    reference_list = {"type": "array", "items": {"type": "string"}}
    branch = {
        "type": "object",
        "properties": {
            "test": {"type": "string"},
            "rule": {"type": "string"},
            "source_ids": reference_list,
            "fact_ids": reference_list,
            "assessment": {"type": "string"},
            "missing_information": {"type": "array", "items": {"type": "string"}},
        },
        "required": [
            "test", "rule", "source_ids", "fact_ids", "assessment", "missing_information"
        ],
        "additionalProperties": False,
    }
    issue = {
        "type": "object",
        "properties": {
            "legal_question": {"type": "string"},
            "branches": {"type": "array", "items": branch, "minItems": 1},
        },
        "required": ["legal_question", "branches"],
        "additionalProperties": False,
    }
    connection = {
        "type": "object",
        "properties": {
            "description": {"type": "string"},
            "source_ids": reference_list,
        },
        "required": ["description", "source_ids"],
        "additionalProperties": False,
    }
    gap = {
        "type": "object",
        "properties": {
            "description": {"type": "string"},
            "source_ids": reference_list,
            "fact_ids": reference_list,
        },
        "required": ["description", "source_ids", "fact_ids"],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {
            "schema_version": {"type": "string", "enum": [MAP_VERSION]},
            "issues": {"type": "array", "items": issue, "minItems": 1},
            "connections": {"type": "array", "items": connection},
            "gaps": {"type": "array", "items": gap},
            "answer_checks": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["schema_version", "issues", "connections", "gaps", "answer_checks"],
        "additionalProperties": False,
    }


def _references(value: Any, key: str) -> list[str]:
    """Collect reference values without duplicating provider schema validation."""
    found: list[str] = []
    if isinstance(value, Mapping):
        references = value.get(key)
        if isinstance(references, list):
            found.extend(item for item in references if isinstance(item, str))
        for child in value.values():
            found.extend(_references(child, key))
    elif isinstance(value, list):
        for child in value:
            found.extend(_references(child, key))
    return found


def validate_branch_map(value: Any, request: BranchMapInput) -> tuple[str, ...]:
    """Return only structural errors that make a map unusable downstream."""
    if not isinstance(value, Mapping):
        return ("branch map must be a JSON object",)

    errors: list[str] = []
    if value.get("schema_version") != MAP_VERSION:
        errors.append(f"schema_version must be {MAP_VERSION!r}")
    issues = value.get("issues")
    if not isinstance(issues, list) or not issues:
        errors.append("issues must contain at least one item")
    else:
        for index, issue in enumerate(issues):
            if not isinstance(issue, Mapping) or not issue.get("branches"):
                errors.append(f"issues[{index}].branches must contain at least one item")

    return tuple(errors)


def reference_warnings(value: Any, request: BranchMapInput) -> tuple[str, ...]:
    """Record provenance mistakes without suppressing readable model work."""
    warnings: list[str] = []
    unknown_sources = sorted(set(_references(value, "source_ids")) - {item.id for item in request.sources})
    if unknown_sources:
        warnings.append("map references unknown sources: " + ", ".join(unknown_sources))
    unknown_facts = sorted(set(_references(value, "fact_ids")) - {item.id for item in request.facts})
    if unknown_facts:
        warnings.append("map references unknown facts: " + ", ".join(unknown_facts))
    return tuple(warnings)


def render_branch_map_handoff(
    value: Mapping[str, Any] | None,
    raw_output: str,
    diagnostics: tuple[str, ...] = (),
) -> str:
    """Preserve map work while telling revision when structure is unavailable."""
    if value is not None:
        return json.dumps(value, indent=2, ensure_ascii=False)
    detail = "; ".join(diagnostics) or "structured map unavailable"
    if raw_output.strip():
        return (
            "UNSTRUCTURED JIT MAP OUTPUT\n"
            f"Diagnostic: {detail}. This output is a review aid, not authority. "
            "Verify it against the supplied facts and authority.\n"
            + raw_output.strip()
        )
    return (
        "JIT map unavailable. Diagnostic: " + detail
        + ". Complete the answer from the exact draft, supplied facts, and authority."
    )


def validate_branch_map_input(value: BranchMapInput) -> None:
    if not value.question.strip():
        raise ValueError("branch-map question must be non-empty")
    if not value.facts:
        raise ValueError("branch-map input requires at least one fact")
    if not value.sources:
        raise ValueError("branch-map input requires at least one source")
    for label, records in (("fact", value.facts), ("source", value.sources)):
        ids = [record.id.strip() for record in records]
        if any(not item for item in ids) or len(ids) != len(set(ids)):
            raise ValueError(f"branch-map {label} IDs must be non-empty and unique")
    if any(not fact.text.strip() for fact in value.facts):
        raise ValueError("branch-map fact text must be non-empty")
    if any(not source.text.strip() for source in value.sources):
        raise ValueError("branch-map source text must be non-empty")
    if not value.source_boundary.strip():
        raise ValueError("branch-map source boundary must be non-empty")


def render_branch_map_input(value: BranchMapInput) -> str:
    validate_branch_map_input(value)
    facts = [{"id": fact.id, "text": fact.text} for fact in value.facts]
    sources = [
        {
            "id": source.id,
            "law_family": source.law_family,
            "authority_type": source.authority_type,
            "citation": source.citation,
            "locator": source.locator,
            "text": source.text,
        }
        for source in value.sources
    ]
    return "\n\n".join((
        "QUESTION\n" + value.question.strip(),
        "FIXED FACTS\n" + json.dumps(facts, indent=2, ensure_ascii=False),
        "SOURCE BOUNDARY\n" + value.source_boundary.strip(),
        "SUPPLIED SOURCES\n" + json.dumps(sources, indent=2, ensure_ascii=False),
        "Return only the JIT branch map described by the system instructions.",
    ))


class JitBranchMapCompiler:
    """Compile one temporary map through the normal model boundary."""

    def __init__(self, model: ModelClient, prompt: str):
        if not prompt.strip():
            raise ValueError("branch-map prompt must be non-empty")
        self.model = model
        self.prompt = prompt.strip()

    def compile(self, value: BranchMapInput) -> BranchMapResult:
        messages = [
            {"role": "system", "content": self.prompt},
            {"role": "user", "content": render_branch_map_input(value)},
        ]
        result = self.model.call(messages, schema=branch_map_schema())
        raw = result.text or ""
        try:
            parsed = json.loads(raw)
        except (TypeError, json.JSONDecodeError) as exc:
            return BranchMapResult(
                map=None,
                raw_output=raw,
                validation_errors=(f"branch-map output is not valid JSON: {exc}",),
                model_diagnostics=tuple(result.diagnostics),
                metrics=dict(result.metrics),
            )
        errors = validate_branch_map(parsed, value)
        warnings = reference_warnings(parsed, value)
        return BranchMapResult(
            map=parsed if isinstance(parsed, Mapping) else None,
            raw_output=raw,
            validation_errors=errors,
            reference_warnings=warnings,
            model_diagnostics=tuple(result.diagnostics),
            metrics=dict(result.metrics),
        )


@dataclass(frozen=True)
class JitBranchMapStage:
    """Opt-in adapter for any stage location; it is not registered by default."""

    compiler: JitBranchMapCompiler
    request_builder: Callable[[StageContext], BranchMapInput]
    name: str = "jit_branch_map"

    def run(self, context: StageContext) -> StageResult:
        result = self.compiler.compile(self.request_builder(context))
        notes: tuple[str, ...] = ()
        if result.valid and result.map is not None:
            notes = ("JIT_BRANCH_MAP\n" + json.dumps(result.map, ensure_ascii=False),)
        return StageResult(
            notes=notes,
            operation_errors=result.validation_errors + result.reference_warnings,
            raw_output=result.raw_output,
        )
