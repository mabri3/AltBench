"""Standalone, source-grounded just-in-time legal branch-map compiler."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Sequence

from .contracts import ModelClient, StageContext, StageResult


MAP_VERSION = "jit_branch_map.v1"
BRANCH_STATUSES = ("applies", "does_not_apply", "uncertain", "not_reached")
RELATIONSHIPS = ("independent", "cumulative", "alternative", "exception", "cross_reference")
GAP_KINDS = ("fact", "authority")
CHECK_KINDS = (
    "legal_conclusion",
    "timing",
    "notice",
    "content",
    "product_control",
    "uncertainty",
)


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
    model_diagnostics: tuple[str, ...] = ()
    metrics: Mapping[str, Any] = field(default_factory=dict)

    @property
    def valid(self) -> bool:
        return self.map is not None and not self.validation_errors


def branch_map_schema() -> dict[str, Any]:
    """Return the strict provider schema for one temporary branch map."""
    branch = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "test": {"type": "string"},
            "rule": {"type": "string"},
            "authority_ids": {"type": "array", "items": {"type": "string"}, "minItems": 1},
            "support_quotes": {"type": "array", "items": {"type": "string"}, "minItems": 1},
            "fact_ids": {"type": "array", "items": {"type": "string"}},
            "status": {"type": "string", "enum": list(BRANCH_STATUSES)},
            "reason": {"type": "string"},
            "missing_facts": {"type": "array", "items": {"type": "string"}},
        },
        "required": [
            "id", "test", "rule", "authority_ids", "support_quotes",
            "fact_ids", "status", "reason", "missing_facts",
        ],
        "additionalProperties": False,
    }
    issue = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "legal_question": {"type": "string"},
            "law_families": {"type": "array", "items": {"type": "string"}},
            "branches": {"type": "array", "items": branch, "minItems": 1},
        },
        "required": ["id", "legal_question", "law_families", "branches"],
        "additionalProperties": False,
    }
    interaction = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "branch_ids": {"type": "array", "items": {"type": "string"}, "minItems": 1},
            "relationship": {"type": "string", "enum": list(RELATIONSHIPS)},
            "instruction": {"type": "string"},
            "authority_ids": {"type": "array", "items": {"type": "string"}, "minItems": 1},
        },
        "required": ["id", "branch_ids", "relationship", "instruction", "authority_ids"],
        "additionalProperties": False,
    }
    gap = {
        "type": "object",
        "properties": {
            "kind": {"type": "string", "enum": list(GAP_KINDS)},
            "description": {"type": "string"},
            "effect": {"type": "string"},
            "needs_user_question": {"type": "boolean"},
        },
        "required": ["kind", "description", "effect", "needs_user_question"],
        "additionalProperties": False,
    }
    answer_check = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "kind": {"type": "string", "enum": list(CHECK_KINDS)},
            "instruction": {"type": "string"},
            "branch_ids": {"type": "array", "items": {"type": "string"}, "minItems": 1},
        },
        "required": ["id", "kind", "instruction", "branch_ids"],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {
            "schema_version": {"type": "string", "enum": [MAP_VERSION]},
            "issues": {"type": "array", "items": issue, "minItems": 1},
            "interactions": {"type": "array", "items": interaction},
            "gaps": {"type": "array", "items": gap},
            "answer_checks": {"type": "array", "items": answer_check, "minItems": 1},
        },
        "required": ["schema_version", "issues", "interactions", "gaps", "answer_checks"],
        "additionalProperties": False,
    }


def _nonempty(value: Any, path: str, errors: list[str]) -> str | None:
    if not isinstance(value, str) or not value.strip():
        errors.append(f"{path} must be a non-empty string")
        return None
    return value.strip()


def _string_list(value: Any, path: str, errors: list[str], *, nonempty: bool = False) -> list[str]:
    if not isinstance(value, list):
        errors.append(f"{path} must be an array")
        return []
    result: list[str] = []
    for index, item in enumerate(value):
        text = _nonempty(item, f"{path}[{index}]", errors)
        if text is not None:
            result.append(text)
    if nonempty and not result:
        errors.append(f"{path} must contain at least one item")
    return result


def _fields(value: Any, expected: set[str], path: str, errors: list[str]) -> Mapping[str, Any] | None:
    if not isinstance(value, Mapping):
        errors.append(f"{path} must be an object")
        return None
    missing = sorted(expected - set(value))
    extra = sorted(set(value) - expected)
    if missing:
        errors.append(f"{path} is missing fields: {', '.join(missing)}")
    if extra:
        errors.append(f"{path} has unsupported fields: {', '.join(extra)}")
    return value


def validate_branch_map(value: Any, request: BranchMapInput) -> tuple[str, ...]:
    """Validate shape, references, and exact-quote provenance, but not legal correctness."""
    errors: list[str] = []
    root_fields = {"schema_version", "issues", "interactions", "gaps", "answer_checks"}
    root = _fields(value, root_fields, "map", errors)
    if root is None:
        return tuple(errors)
    if root.get("schema_version") != MAP_VERSION:
        errors.append(f"map.schema_version must be {MAP_VERSION!r}")

    fact_ids = {item.id for item in request.facts}
    source_by_id = {item.id: item for item in request.sources}
    seen_ids: set[str] = set()
    branch_ids: set[str] = set()

    issues = root.get("issues")
    if not isinstance(issues, list) or not issues:
        errors.append("map.issues must contain at least one item")
        issues = []
    for issue_index, raw_issue in enumerate(issues):
        path = f"map.issues[{issue_index}]"
        issue = _fields(raw_issue, {"id", "legal_question", "law_families", "branches"}, path, errors)
        if issue is None:
            continue
        issue_id = _nonempty(issue.get("id"), f"{path}.id", errors)
        if issue_id:
            if issue_id in seen_ids:
                errors.append(f"duplicate map id: {issue_id}")
            seen_ids.add(issue_id)
        _nonempty(issue.get("legal_question"), f"{path}.legal_question", errors)
        _string_list(issue.get("law_families"), f"{path}.law_families", errors)
        branches = issue.get("branches")
        if not isinstance(branches, list) or not branches:
            errors.append(f"{path}.branches must contain at least one item")
            continue
        for branch_index, raw_branch in enumerate(branches):
            branch_path = f"{path}.branches[{branch_index}]"
            branch = _fields(raw_branch, {
                "id", "test", "rule", "authority_ids", "support_quotes", "fact_ids",
                "status", "reason", "missing_facts",
            }, branch_path, errors)
            if branch is None:
                continue
            branch_id = _nonempty(branch.get("id"), f"{branch_path}.id", errors)
            if branch_id:
                if branch_id in seen_ids:
                    errors.append(f"duplicate map id: {branch_id}")
                seen_ids.add(branch_id)
                branch_ids.add(branch_id)
            _nonempty(branch.get("test"), f"{branch_path}.test", errors)
            _nonempty(branch.get("rule"), f"{branch_path}.rule", errors)
            _nonempty(branch.get("reason"), f"{branch_path}.reason", errors)
            if branch.get("status") not in BRANCH_STATUSES:
                errors.append(f"{branch_path}.status is not supported")
            authorities = _string_list(
                branch.get("authority_ids"), f"{branch_path}.authority_ids", errors, nonempty=True
            )
            unknown_authorities = sorted(set(authorities) - set(source_by_id))
            if unknown_authorities:
                errors.append(f"{branch_path}.authority_ids reference unknown sources: {', '.join(unknown_authorities)}")
            used_facts = _string_list(branch.get("fact_ids"), f"{branch_path}.fact_ids", errors)
            unknown_facts = sorted(set(used_facts) - fact_ids)
            if unknown_facts:
                errors.append(f"{branch_path}.fact_ids reference unknown facts: {', '.join(unknown_facts)}")
            quotes = _string_list(
                branch.get("support_quotes"), f"{branch_path}.support_quotes", errors, nonempty=True
            )
            source_texts = [source_by_id[item].text for item in authorities if item in source_by_id]
            for quote_index, quote in enumerate(quotes):
                if source_texts and not any(quote in text for text in source_texts):
                    errors.append(f"{branch_path}.support_quotes[{quote_index}] is not exact text from a referenced source")
            _string_list(branch.get("missing_facts"), f"{branch_path}.missing_facts", errors)

    interactions = root.get("interactions")
    if not isinstance(interactions, list):
        errors.append("map.interactions must be an array")
        interactions = []
    for index, raw_interaction in enumerate(interactions):
        path = f"map.interactions[{index}]"
        interaction = _fields(raw_interaction, {"id", "branch_ids", "relationship", "instruction", "authority_ids"}, path, errors)
        if interaction is None:
            continue
        item_id = _nonempty(interaction.get("id"), f"{path}.id", errors)
        if item_id:
            if item_id in seen_ids:
                errors.append(f"duplicate map id: {item_id}")
            seen_ids.add(item_id)
        refs = _string_list(interaction.get("branch_ids"), f"{path}.branch_ids", errors, nonempty=True)
        unknown = sorted(set(refs) - branch_ids)
        if unknown:
            errors.append(f"{path}.branch_ids reference unknown branches: {', '.join(unknown)}")
        if interaction.get("relationship") not in RELATIONSHIPS:
            errors.append(f"{path}.relationship is not supported")
        _nonempty(interaction.get("instruction"), f"{path}.instruction", errors)
        sources = _string_list(interaction.get("authority_ids"), f"{path}.authority_ids", errors, nonempty=True)
        unknown_sources = sorted(set(sources) - set(source_by_id))
        if unknown_sources:
            errors.append(f"{path}.authority_ids reference unknown sources: {', '.join(unknown_sources)}")

    gaps = root.get("gaps")
    if not isinstance(gaps, list):
        errors.append("map.gaps must be an array")
        gaps = []
    for index, raw_gap in enumerate(gaps):
        path = f"map.gaps[{index}]"
        gap = _fields(raw_gap, {"kind", "description", "effect", "needs_user_question"}, path, errors)
        if gap is None:
            continue
        if gap.get("kind") not in GAP_KINDS:
            errors.append(f"{path}.kind is not supported")
        _nonempty(gap.get("description"), f"{path}.description", errors)
        _nonempty(gap.get("effect"), f"{path}.effect", errors)
        if not isinstance(gap.get("needs_user_question"), bool):
            errors.append(f"{path}.needs_user_question must be a boolean")

    checks = root.get("answer_checks")
    if not isinstance(checks, list) or not checks:
        errors.append("map.answer_checks must contain at least one item")
        checks = []
    for index, raw_check in enumerate(checks):
        path = f"map.answer_checks[{index}]"
        check = _fields(raw_check, {"id", "kind", "instruction", "branch_ids"}, path, errors)
        if check is None:
            continue
        item_id = _nonempty(check.get("id"), f"{path}.id", errors)
        if item_id:
            if item_id in seen_ids:
                errors.append(f"duplicate map id: {item_id}")
            seen_ids.add(item_id)
        if check.get("kind") not in CHECK_KINDS:
            errors.append(f"{path}.kind is not supported")
        _nonempty(check.get("instruction"), f"{path}.instruction", errors)
        refs = _string_list(check.get("branch_ids"), f"{path}.branch_ids", errors, nonempty=True)
        unknown = sorted(set(refs) - branch_ids)
        if unknown:
            errors.append(f"{path}.branch_ids reference unknown branches: {', '.join(unknown)}")
    return tuple(errors)


def validate_branch_map_input(value: BranchMapInput) -> None:
    if not value.question.strip():
        raise ValueError("branch-map question must be non-empty")
    if not value.facts:
        raise ValueError("branch-map input requires at least one fact")
    if not value.sources:
        raise ValueError("branch-map input requires at least one source")
    for label, records in (("fact", value.facts), ("source", value.sources)):
        ids = [record.id.strip() for record in records]
        if any(not item for item in ids):
            raise ValueError(f"branch-map {label} IDs must be non-empty")
        if len(ids) != len(set(ids)):
            raise ValueError(f"branch-map {label} IDs must be unique")
    if any(not fact.text.strip() for fact in value.facts):
        raise ValueError("branch-map facts must be non-empty")
    for source in value.sources:
        if any(not item.strip() for item in (
            source.law_family, source.authority_type, source.citation, source.locator, source.text
        )):
            raise ValueError("branch-map source fields must be non-empty")
    if not value.source_boundary.strip():
        raise ValueError("branch-map source boundary must be non-empty")


def render_branch_map_input(value: BranchMapInput) -> str:
    validate_branch_map_input(value)
    facts = [{"id": fact.id, "text": fact.text} for fact in value.facts]
    sources = [{
        "id": source.id,
        "law_family": source.law_family,
        "authority_type": source.authority_type,
        "citation": source.citation,
        "locator": source.locator,
        "text": source.text,
    } for source in value.sources]
    return "\n\n".join((
        "QUESTION\n" + value.question.strip(),
        "FIXED FACTS\n" + json.dumps(facts, indent=2, ensure_ascii=False),
        "SOURCE BOUNDARY\n" + value.source_boundary.strip(),
        "SUPPLIED SOURCES\n" + json.dumps(sources, indent=2, ensure_ascii=False),
        "Return only the JIT branch map described by the system instructions.",
    ))


class JitBranchMapCompiler:
    """Compile one temporary branch map through the ordinary model boundary."""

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
        return BranchMapResult(
            map=parsed if isinstance(parsed, Mapping) else None,
            raw_output=raw,
            validation_errors=errors,
            model_diagnostics=tuple(result.diagnostics),
            metrics=dict(result.metrics),
        )


@dataclass(frozen=True)
class JitBranchMapStage:
    """Thin, opt-in adapter; it is intentionally absent from the default registry."""

    compiler: JitBranchMapCompiler
    request_builder: Callable[[StageContext], BranchMapInput]
    name: str = "jit_branch_map"

    def run(self, context: StageContext) -> StageResult:
        result = self.compiler.compile(self.request_builder(context))
        notes: tuple[str, ...] = ()
        if result.valid and result.map is not None:
            notes = ("JIT_BRANCH_MAP\n" + json.dumps(result.map, ensure_ascii=False, sort_keys=True),)
        return StageResult(
            notes=notes,
            operation_errors=result.validation_errors,
            raw_output=result.raw_output,
        )
