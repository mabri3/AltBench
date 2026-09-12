"""Data boundaries. Public facts and private evaluation keys are different types."""
from __future__ import annotations

import re
from typing import Any, Literal, Protocol

from pydantic import BaseModel, ConfigDict, Field, field_validator


def identifier(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", value) or ".." in value:
        raise ValueError("IDs must be simple names, never paths")
    return value


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)


class Scope(Strict):
    workspace_id: str
    workflow_id: str

    _ids = field_validator("workspace_id", "workflow_id")(identifier)


class Record(Scope):
    schema_version: Literal[1] = 1
    id: str

    _id = field_validator("id")(identifier)


class Model(Strict):
    provider: str
    model: str
    effort: str


class SourceRef(Strict):
    version_id: str
    unit_id: str
    quote: str
    explanation: str
    component: Literal["operative", "definition", "exception", "cross_reference"] = "operative"

    _ids = field_validator("version_id", "unit_id")(identifier)


class Review(Strict):
    status: Literal["unresolved", "fixture", "model_source_checked", "human_reviewed"]
    actor: str = Field(min_length=1)
    receipt: str = Field(min_length=1)
    reviewed_hash: str = Field(pattern=r"^[a-f0-9]{64}$")
    findings: str = Field(min_length=1)


class Authority(Record):
    source_id: str
    source_type: str
    weight: str
    jurisdiction: str
    canonical_url: str
    final_url: str
    citation: str
    retrieved_at: str
    published_on: str | None = None
    effective_from: str | None = None
    effective_to: str | None = None
    date_evidence: str = "unknown"
    text: str
    text_sha256: str
    units: dict[str, str]
    relationships: list[dict[str, str]] = Field(default_factory=list)
    review: Review | None = None
    fixture: bool = False


class PublicCase(Record):
    matter_id: str
    as_of: str
    question: str
    facts: list[str]
    source_versions: list[str]
    response_type: str = "product counsel response"

    _matter = field_validator("matter_id")(identifier)


class Item(Strict):
    id: str
    assertion: str
    prohibited_claim: str = ""
    critical: bool = False
    required_components: list[Literal["operative", "definition", "exception", "cross_reference"]]
    sources: list[SourceRef]
    review: Review

    _id = field_validator("id")(identifier)


class PrivateKey(Record):
    case_id: str
    family_id: str
    split: Literal["train", "validation", "test"]
    normalized_facts: list[str]
    decisive_facts: list[str]
    missing_facts: list[str]
    flip_facts: list[str]
    expected_outcomes: list[str]
    acceptable_range: str
    items: list[Item]
    slices: list[str]
    pair_id: str | None = None
    pair_relation: Literal["different", "same"] | None = None
    origin_id: str
    fingerprint: str
    provenance: Literal["raw_synthetic", "source_linked", "model_source_checked", "human_reviewed", "fixture"]
    review: Review

    _ids = field_validator("case_id", "family_id", "origin_id")(identifier)


class Skill(Record):
    skill_id: str
    learner_lane_id: str
    version: str
    parent_hash: str | None
    core: str
    adapters: dict[str, str]
    purpose: str
    source_versions: list[str]
    content_hash: str
    proposal_id: str | None = None
    status: Literal["seed_experimental", "candidate", "draft", "experimental"]

    _ids = field_validator("skill_id", "learner_lane_id", "version")(identifier)


class Request(Strict):
    call_id: str
    role: Literal["learner", "evaluator", "generator", "challenger", "verifier", "maintainer", "proposer"]
    model: Model
    messages: list[dict[str, str]]
    output_schema: dict[str, Any] | None = None
    output_chars: int = Field(gt=0)
    tools: tuple[()] = ()
    automatic_repairs: Literal[False] = False
    fallback: Literal[False] = False

    def rendered_prompt(self) -> str:
        import json
        text = "\n\n".join(m["role"].upper() + ":\n" + m["content"] for m in self.messages)
        text += f"\nKeep the complete response within {self.output_chars} characters."
        if self.output_schema:
            text += "\nReturn one JSON object matching this schema:\n" + json.dumps(self.output_schema)
        return text


class Response(Strict):
    text: str
    parsed: Any = None
    attempts: list[dict[str, Any]] = Field(default_factory=list)
    metrics: dict[str, Any] = Field(default_factory=dict)
    diagnostics: list[str] = Field(default_factory=list)
    fixture: bool = False


class ModelRunner(Protocol):
    mode: str

    def run(self, request: Request) -> Response: ...


class AuthorityReader(Protocol):
    def read(self, scope: Scope, version_ids: list[str], unit_ids: list[str] | None = None) -> list[Authority]: ...


class EventSink(Protocol):
    def append(self, scope: Scope, event: dict[str, Any]) -> str: ...


class ArtifactStore(Protocol):
    def put_once(self, scope: Scope, content: bytes, metadata: dict[str, Any]) -> str: ...


class SetupError(ValueError):
    """Invalid input/evidence; CLI exit 2."""


class IncompleteError(RuntimeError):
    """Execution is incomplete. Never interpret missing cells as zero quality."""


class TransportFailure(RuntimeError):
    """A visible failed attempt; uncertain attempts cannot be automatically retried."""

    def __init__(self, message: str, *, uncertain: bool = True, text: str = ""):
        super().__init__(message)
        self.uncertain = uncertain
        self.text = text
