"""Mechanical authority coverage. Existence of a citation never proves legal meaning."""
from datetime import date, datetime

from .contracts import Authority, Scope, SetupError, SourceRef, identifier
from .storage import Store, digest


def validate_authority(value: Authority) -> None:
    if not value.text.strip() or value.text_sha256 != digest(value.text):
        raise SetupError("authority has empty text or a wrong hash")
    parsed = datetime.fromisoformat(value.retrieved_at.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise SetupError("retrieval time requires a timezone")
    for day in (value.published_on, value.effective_from, value.effective_to):
        if day:
            date.fromisoformat(day)
    if (value.effective_from or value.effective_to) and value.date_evidence == "unknown":
        raise SetupError("effective dates require evidence, not retrieval dates")
    if value.effective_from and value.effective_to and value.effective_from > value.effective_to:
        raise SetupError("effective date interval is reversed")
    if not value.units:
        raise SetupError("authority has no legal units")
    for unit, text in value.units.items():
        identifier(unit)
        if not text.strip() or text not in value.text:
            raise SetupError("legal unit is not exact source text")
    if value.review and value.review.reviewed_hash != value.text_sha256:
        raise SetupError("authority review is for different text")
    if value.fixture != (value.review is not None and value.review.status == "fixture"):
        raise SetupError("fixture authority requires an explicit fixture review")


def import_authority(store: Store, scope: Scope, manifest: dict) -> list[str]:
    if manifest.get("schema_version") != 1 or set(manifest) != {"schema_version", "authorities"}:
        raise SetupError("expected an authority manifest v1")
    values = [Authority.model_validate(x) for x in manifest["authorities"]]
    if len({a.id for a in values}) != len(values):
        raise SetupError("duplicate authority versions")
    for value in values:
        if (value.workspace_id, value.workflow_id) != (scope.workspace_id, scope.workflow_id):
            raise SetupError("cross-workflow authority import")
        validate_authority(value)
    for value in values:
        store.put(scope, "authority", value.id, value)
    return [v.id for v in values]


class PinnedAuthority:
    def __init__(self, store: Store):
        self.store = store

    def read(self, scope: Scope, version_ids: list[str], unit_ids: list[str] | None = None) -> list[Authority]:
        result = []
        for version in version_ids:
            value = Authority.model_validate(self.store.get(scope, "authority", version))
            validate_authority(value)
            if unit_ids is not None and any(unit not in value.units for unit in unit_ids):
                raise SetupError("requested unit is absent from pinned version")
            result.append(value)
        return result


def check_reference(ref: SourceRef, sources: list[Authority]) -> None:
    source = next((s for s in sources if s.id == ref.version_id), None)
    if source is None or ref.unit_id not in source.units:
        raise SetupError("scored item is absent from candidate-visible authority")
    if not ref.quote.strip() or ref.quote not in source.units[ref.unit_id] or not ref.explanation.strip():
        raise SetupError("source quote/pinpoint/support explanation is missing or inexact")


def packet(sources: list[Authority]) -> list[dict]:
    return [{"version": a.id, "citation": a.citation, "url": a.final_url,
             "text_sha256": a.text_sha256, "units": a.units, "text": a.text} for a in sources]
