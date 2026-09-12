"""Resumable family-by-family generation, challenge and source verification."""
from __future__ import annotations

from collections import Counter

from .authority import PinnedAuthority, packet
from .contracts import Request, Scope, SetupError, identifier
from .corpus import import_corpus, case_fingerprint, item_review_hash, key_review_hash
from .evolution import teacher_json
from .planning import TEACHER, cell
from .runs import RecordedRunner, create_run, finish_run
from .storage import Store, base, digest


def generation_plan(store: Store, scope: Scope, config: dict, family_plan: dict, prompts: dict, audit: dict, *, parent_run: str | None = None) -> dict:
    if parent_run:
        store.get(scope, "runs", parent_run)
    if set(family_plan) != {"schema_version", "id", "source_versions", "families", "scope_review_receipt"} or family_plan["schema_version"] != 1:
        raise SetupError("invalid family generation plan")
    identifier(family_plan["id"])
    if not family_plan["scope_review_receipt"]:
        raise SetupError("source map/scope review receipt is required before drafting")
    families = family_plan["families"]
    if len({f["id"] for f in families}) != len(families):
        raise SetupError("duplicate scenario families")
    for family in families:
        if set(family) != {"id", "split", "scenarios", "decisive_factors", "slices"} or family["split"] not in {"train", "validation", "test"}:
            raise SetupError("invalid assigned family")
        identifier(family["id"])
        if len(family["scenarios"]) < 2 or not family["decisive_factors"]:
            raise SetupError("families require material positive/negative distinctions")
    splits = Counter(f["split"] for f in families)
    if [splits[s] for s in ("train", "validation", "test")] != config["corpus"]["family_split"] or sum(len(f["scenarios"]) for f in families) != config["corpus"]["target_cases"]:
        raise SetupError("family plan differs from declared profile")
    sources = PinnedAuthority(store).read(scope, family_plan["source_versions"])
    mode = config["execution"]["default_mode"]
    if any(a.fixture != (mode == "fixture") for a in sources):
        raise SetupError("generation evidence mode mismatch")
    defects = []
    if mode == "live":
        if not config["execution"].get("live_calls_enabled") or not config["execution"].get("authorization_receipt"):
            defects.append("live corpus creation is not authorized")
        if audit.get("live_probe") != "passed":
            defects.append("teacher isolation/schema/effort not_probed")
        if any(not a.review or a.review.status == "unresolved" or not a.effective_from for a in sources):
            defects.append("source version review incomplete")
    limits = {"input_chars": 200000, "teacher_chars": 30000, **config.get("limits", {})}
    schedule = [cell(f"{family['id']}-{role}", role, TEACHER, limits["teacher_chars"], family_id=family["id"])
                for family in families for role in ("generator", "challenger", "verifier")]
    return {**base(scope, family_plan["id"]), "mode": mode, "family_plan": family_plan, "prompts": prompts,
            "sources": packet(sources), "source_hashes": {a.id: digest(a) for a in sources}, "schedule": schedule,
            "limits": limits, "max_transport_retries": config["execution"]["max_transport_retries"],
            "config": config, "config_hash": digest(config), "adapter_audit": audit, "defects": defects, "parent_run_id": parent_run}


def generate_corpus(store: Store, scope: Scope, plan: dict, provider, *, resume_id=None) -> dict:
    if plan["defects"]:
        raise SetupError("generation preflight: " + "; ".join(plan["defects"]))
    for identity, sha in plan["source_hashes"].items():
        if digest(store.get(scope, "authority", identity)) != sha:
            raise SetupError("source changed after generation planning")
    manifest = store.get(scope, "runs", resume_id) if resume_id else create_run(store, scope, kind="corpus", plan=plan, schedule=plan["schedule"])
    if manifest["plan_hash"] != digest(plan):
        raise SetupError("generation resume drift")
    runner = RecordedRunner(store, scope, manifest, provider)
    accepted, rejected = [], []
    for family in plan["family_plan"]["families"]:
        draft = challenge = None
        for role in ("generator", "challenger", "verifier"):
            # Each fresh role receives only its assigned family, never other splits' material.
            payload = {"scope": scope.model_dump(), "family": family, "authority": plan["sources"],
                       "draft": draft, "challenge": challenge}
            from .contracts import PublicCase, PrivateKey
            payload["public_case_schema"] = PublicCase.model_json_schema()
            payload["private_key_schema"] = PrivateKey.model_json_schema()
            import json
            request = Request(call_id=f"{family['id']}-{role}", role=role, model=TEACHER,
                              output_chars=plan["limits"]["teacher_chars"],
                              messages=[{"role": "system", "content": plan["prompts"][role]},
                                        {"role": "user", "content": json.dumps(payload)}])
            value = teacher_json(runner, request)
            store.put(scope, "private-corpus-drafts", f"{manifest['id']}-{request.call_id}", {
                **base(scope, request.call_id), "role": role, "family_id": family["id"], "value": value,
                "provenance": "fixture" if runner.mode == "fixture" else "raw_synthetic"})
            if role == "generator":
                draft = value
            elif role == "challenger":
                challenge = value
            else:
                if value.get("status") not in {"accepted", "rejected", "unresolved"}:
                    raise SetupError("verifier must preserve accepted/rejected/unresolved disposition")
                if value["status"] != "accepted":
                    rejected.append({"family_id": family["id"], "status": value["status"]})
                    continue
                if not value.get("review_receipt") or not value.get("cases") or not value.get("keys"):
                    raise SetupError("accepted family lacks source review receipt/cases/keys")
                if len(value["cases"]) != len(family["scenarios"]) or any(k["family_id"] != family["id"] or k["split"] != family["split"] for k in value["keys"]):
                    raise SetupError("verifier changed the assigned family/split/count")
                expected = "fixture" if runner.mode == "fixture" else "model_source_checked"
                for key in value["keys"]:
                    if key["provenance"] != expected or key["review"]["status"] != expected or any(i["review"]["status"] != expected for i in key["items"]):
                        raise SetupError("generated model agreement cannot claim human review")
                if runner.mode != "fixture":
                    # Bind semantic statements made by this verifier to its actual
                    # frozen response. Models do not calculate cryptographic hashes.
                    for key in value["keys"]:
                        public = PublicCase.model_validate(next(c for c in value["cases"] if c["id"] == key["case_id"]))
                        key["fingerprint"] = case_fingerprint(public)
                        for item in key["items"]:
                            item["review"].update({"reviewed_hash": item_review_hash(item), "actor": "chatgpt/gpt-6-astra/high",
                                                  "receipt": manifest["id"] + "/" + request.call_id})
                        key["review"].update({"reviewed_hash": key_review_hash(key), "actor": "chatgpt/gpt-6-astra/high",
                                              "receipt": manifest["id"] + "/" + request.call_id})
                accepted.append(value)
    corpus = None
    if not rejected:
        corpus = import_corpus(store, scope, {"schema_version": 1, "id": plan["id"], "fixture": runner.mode == "fixture",
            "cases": [c for f in accepted for c in f["cases"]], "keys": [k for f in accepted for k in f["keys"]],
            "semantic_novelty_receipt": [f["review_receipt"] for f in accepted]})
    return finish_run(store, scope, manifest["id"], {"status": "complete" if corpus else "needs_review", "corpus": corpus,
        "rejected_or_unresolved": rejected, "fixture": runner.mode == "fixture", "evaluator_ready": False,
        "next_action": "review family source support and novelty before experiment freeze"})
