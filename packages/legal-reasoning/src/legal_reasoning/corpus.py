"""Source-bounded public cases, private keys, family splits and exposure records."""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import date
import re

from .authority import PinnedAuthority, check_reference
from .contracts import PrivateKey, PublicCase, Scope, SetupError
from .storage import Store, base, digest


def case_fingerprint(case: PublicCase) -> str:
    # Mechanical duplicate screen only. Semantic novelty requires a separate receipt.
    return digest(re.sub(r"\W+", " ", case.question.lower() + " " + " ".join(sorted(case.facts))).strip())


def item_review_hash(item: dict) -> str:
    return digest({k: v for k, v in item.items() if k != "review"})


def key_review_hash(key: dict) -> str:
    return digest({k: v for k, v in key.items() if k not in {"review", "provenance"}})


def validate_exposure(store: Store, scope: Scope, keys: list[PrivateKey]) -> None:
    """Recheck held-out eligibility at import, freeze and execution, not just once."""
    prior = store.list(scope, "exposures")
    for key in keys:
        if key.split == "train":
            continue  # Exposed material may be used as clearly labeled training.
        for event in prior:
            related = (event["fingerprint"] == key.fingerprint or event.get("family_id") == key.family_id
                       or event.get("origin_id") == key.origin_id)
            if related and (event.get("retired") or event["split"] != key.split):
                raise SetupError("previously exposed case/family cannot become held-out selection material")


def validate_cases(store: Store, scope: Scope, cases: list[PublicCase], keys: list[PrivateKey], *, fixture: bool, check_exposure: bool = True) -> dict:
    if not cases or len(cases) != len(keys) or len({c.id for c in cases}) != len(cases):
        raise SetupError("cases and unique private keys must match")
    keymap = {k.case_id: k for k in keys}
    if set(keymap) != {c.id for c in cases} or len(keymap) != len(keys):
        raise SetupError("missing or duplicate private case key")
    families, origins, fingerprints, pairs = {}, {}, {}, defaultdict(list)
    packets = {tuple(c.source_versions) for c in cases}
    if len(packets) != 1:
        raise SetupError("primary cases must share one identical workflow-wide packet")
    if check_exposure:
        validate_exposure(store, scope, keys)
    for case in cases:
        key = keymap[case.id]
        for record in (case, key):
            if (record.workspace_id, record.workflow_id) != (scope.workspace_id, scope.workflow_id):
                raise SetupError("cross-workflow corpus")
        date.fromisoformat(case.as_of)
        if not case.question.strip() or not case.source_versions or not key.items:
            raise SetupError("question, sources and scored items must be explicit")
        for value, mapping in ((key.family_id, families), (key.origin_id, origins)):
            if value in mapping and mapping[value] != key.split:
                raise SetupError("family/origin leakage across splits")
            mapping[value] = key.split
        fingerprint = case_fingerprint(case)
        if key.fingerprint != fingerprint or fingerprint in fingerprints:
            raise SetupError("wrong fingerprint or duplicate public facts; review before import")
        fingerprints[fingerprint] = key.split
        if key.pair_id:
            if key.pair_relation is None:
                raise SetupError("minimal pair needs a reviewed relation")
            pairs[key.pair_id].append(key)
        sources = PinnedAuthority(store).read(scope, case.source_versions)
        for source in sources:
            if fixture != source.fixture:
                raise SetupError("fixture and legal evidence cannot be mixed")
            if not fixture and (not source.effective_from or not source.review or source.review.status == "unresolved"):
                raise SetupError("legal temporal/source review is incomplete")
            if source.effective_from and case.as_of < source.effective_from:
                raise SetupError("source was not effective on case date")
            if source.effective_to and case.as_of > source.effective_to:
                raise SetupError("source no longer effective on case date")
        if key.review.status == "unresolved" or key.review.reviewed_hash != key_review_hash(key.model_dump()):
            raise SetupError("private key semantic review is unresolved or for other content")
        if fixture != (key.review.status == "fixture") or fixture != (key.provenance == "fixture"):
            raise SetupError("wrong corpus review provenance")
        if len({i.id for i in key.items}) != len(key.items):
            raise SetupError("duplicate required-item IDs")
        for item in key.items:
            if not item.required_components or not item.sources:
                raise SetupError("source coverage is incomplete")
            if not set(item.required_components) <= {r.component for r in item.sources}:
                raise SetupError("missing operative/definition/exception/cross-reference coverage")
            for ref in item.sources:
                check_reference(ref, sources)
            if item.review.status == "unresolved" or item.review.reviewed_hash != item_review_hash(item.model_dump()):
                raise SetupError("citation existence is not semantic support; reviewed item required")
            if fixture != (item.review.status == "fixture"):
                raise SetupError("wrong item review provenance")
    for members in pairs.values():
        if len(members) != 2 or len({(k.family_id, k.split, k.pair_relation) for k in members}) != 1:
            raise SetupError("minimal pairs must have two members in one family and split")
    return {"status": "valid", "cases": len(cases), "families": len(families),
            "splits": dict(Counter(k.split for k in keys)), "fixture": fixture,
            "legal_truth": False, "evaluator_ready": False}


def import_corpus(store: Store, scope: Scope, manifest: dict) -> dict:
    if set(manifest) != {"schema_version", "id", "fixture", "cases", "keys", "semantic_novelty_receipt"} or manifest["schema_version"] != 1:
        raise SetupError("expected all-private corpus import v1")
    if not manifest["semantic_novelty_receipt"]:
        raise SetupError("semantic family/duplicate review receipt is required")
    cases = [PublicCase.model_validate(x) for x in manifest["cases"]]
    keys = [PrivateKey.model_validate(x) for x in manifest["keys"]]
    result = validate_cases(store, scope, cases, keys, fixture=manifest["fixture"])
    for case, key in [(c, next(k for k in keys if k.case_id == c.id)) for c in cases]:
        store.put(scope, "cases", case.id, case)
        store.put(scope, "private-keys", case.id, key)
        store.put(scope, "exposures", digest({"case": case.id, "corpus": manifest["id"]}), {
            **base(scope, case.id), "fingerprint": key.fingerprint, "origin_id": key.origin_id,
            "family_id": key.family_id, "split": key.split, "retired": False,
        })
    record = {**base(scope, manifest["id"]), "case_ids": [c.id for c in cases],
              "public_hash": digest([c.model_dump() for c in cases]),
              "private_hash": digest([k.model_dump() for k in keys]),
              "semantic_novelty_receipt": manifest["semantic_novelty_receipt"], **result}
    store.put(scope, "corpora", manifest["id"], record)
    store.append(scope, {"type": "corpus_imported", "corpus_id": manifest["id"], **result})
    return record


def load_corpus(store: Store, scope: Scope, corpus_id: str) -> tuple[dict, list[PublicCase], list[PrivateKey]]:
    record = store.get(scope, "corpora", corpus_id)
    cases = [PublicCase.model_validate(store.get(scope, "cases", i)) for i in record["case_ids"]]
    keys = [PrivateKey.model_validate(store.get(scope, "private-keys", i)) for i in record["case_ids"]]
    if digest([c.model_dump() for c in cases]) != record["public_hash"] or digest([k.model_dump() for k in keys]) != record["private_hash"]:
        raise SetupError("corpus changed after import")
    validate_cases(store, scope, cases, keys, fixture=record["fixture"], check_exposure=False)
    return record, cases, keys
