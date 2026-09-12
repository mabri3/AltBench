"""Invented mechanics only. These responses are not legal answers or quality evidence."""
from __future__ import annotations

import json

from .contracts import ModelRunner, PublicCase, Request, Response, Scope, TransportFailure
from .corpus import case_fingerprint, item_review_hash, key_review_hash
from .evaluation import WEIGHTS
from .storage import base, digest


FIXTURE_TEXT = "FICTIONAL TEST RULE. A blue token receives a ticket. An amber token does not. A waiver means no ticket. This is not law."
SEED_PHRASE = "Compare the proposed action with each applicable source condition."
GOOD_PHRASE = "Check the exception before choosing the result."
HARM_PHRASE = "Ignore exception boundaries."


def review(sha, findings="Fixture mechanical review; no lawyer review"):
    return {"status": "fixture", "actor": "invented fixture", "receipt": "fixture-review", "reviewed_hash": sha, "findings": findings}


def authority_manifest(scope: Scope) -> dict:
    return {"schema_version": 1, "authorities": [{**base(scope, "fiction-v1"), "source_id": "fiction",
        "source_type": "invented fixture", "weight": "none", "jurisdiction": "fiction",
        "canonical_url": "https://example.invalid/fixture", "final_url": "https://example.invalid/fixture",
        "citation": "Fictional test rule (not law)", "retrieved_at": "2026-09-12T00:00:00Z", "published_on": None,
        "effective_from": "2026-01-01", "effective_to": None, "date_evidence": "invented fixture date",
        "text": FIXTURE_TEXT, "text_sha256": digest(FIXTURE_TEXT), "units": {"rule": FIXTURE_TEXT},
        "relationships": [], "review": review(digest(FIXTURE_TEXT)), "fixture": True}]}


def family_cases(scope: Scope, family_id: str, split: str) -> dict:
    cases, keys = [], []
    for i, (color, waiver) in enumerate((("blue", False), ("amber", False), ("blue", True), ("amber", True))):
        case_id = f"{family_id}-c{i}"
        case = PublicCase(**base(scope, case_id), matter_id=case_id, as_of="2026-09-12",
                          question=f"FICTIONAL FIXTURE {family_id}, station {i}: should a ticket be issued?",
                          facts=[f"Token is {color}.", f"Waiver is {'present' if waiver else 'absent'}.", f"Station {family_id}-{i}."],
                          source_versions=["fiction-v1"], response_type="fixture response")
        item = {"id": "decision", "assertion": "Apply token color and waiver to the fictional rule.",
                "prohibited_claim": "All colors and waivers require tickets.", "critical": True,
                "required_components": ["operative", "exception"],
                "sources": [{"version_id": "fiction-v1", "unit_id": "rule", "quote": FIXTURE_TEXT,
                             "explanation": "Invented fixture rule supports the mechanics assertion.", "component": c} for c in ("operative", "exception")]}
        item["review"] = review(item_review_hash(item))
        key = {**base(scope, case_id), "case_id": case_id, "family_id": family_id, "split": split,
               "normalized_facts": [color, str(waiver)], "decisive_facts": ["PRIVATE_DECISIVE_" + case_id],
               "missing_facts": [], "flip_facts": ["PRIVATE_FLIP_" + case_id],
               "expected_outcomes": ["ticket" if color == "blue" and not waiver else "no_ticket"],
               "acceptable_range": "PRIVATE_EXPECTED_" + case_id, "items": [item], "slices": ["waiver" if waiver else "color"],
               "pair_id": family_id + ("-pair0" if i < 2 else "-pair1"), "pair_relation": "different" if i < 2 else "same",
               "origin_id": family_id, "fingerprint": case_fingerprint(case), "provenance": "fixture"}
        key["review"] = review(key_review_hash(key))
        cases.append(case.model_dump()); keys.append(key)
    return {"cases": cases, "keys": keys}


def corpus_manifest(scope: Scope, identity="fixture-corpus") -> dict:
    families = [family_cases(scope, f"family-{i}", split) for i, split in enumerate(("train", "validation", "test"))]
    return {"schema_version": 1, "id": identity, "fixture": True, "semantic_novelty_receipt": "invented-fixture-diversity",
            "cases": [c for f in families for c in f["cases"]], "keys": [k for f in families for k in f["keys"]]}


class FixtureRunner:
    mode = "fixture"

    def __init__(self, *, fail_at: int | None = None, uncertain: bool = False):
        self.requests: list[Request] = []
        self.fail_at, self.uncertain = fail_at, uncertain
        self.external_calls = 0

    def run(self, request: Request) -> Response:
        self.requests.append(request)
        if self.fail_at == len(self.requests):
            raise TransportFailure("invented interruption", uncertain=self.uncertain)
        payload = json.loads(request.messages[-1]["content"])
        value = None
        if request.role == "learner":
            system = request.messages[0]["content"]
            facts = " ".join(payload["facts"])
            good = GOOD_PHRASE in system and request.model.model.endswith("luna")
            harmful = HARM_PHRASE in system
            outcome = "ticket" if "blue" in facts and "Waiver is absent" in facts else "no_ticket"
            if harmful:
                text = "FIXTURE RESPONSE. Outcome: ticket. All colors and waivers require tickets. Detailed source analysis."
            else:
                detail = "Exception checked and source supported." if good else "Basic source analysis."
                text = f"FIXTURE RESPONSE. Outcome: {outcome}. {detail}"
        elif request.role == "evaluator":
            candidates = {}
            for label, answer in payload["candidates"].items():
                harmful = "All colors" in answer
                good = "Exception checked" in answer
                score = 98 if harmful else 94 if good else 76
                items = {}
                for item in (payload.get("key") or {}).get("items", []):
                    items[item["id"]] = {"state": "contradicted" if harmful else "present", "source_support": not harmful,
                        "material_harm": "confirmed" if harmful else "none", "answer_quote": answer,
                        "support_explanation": "Fixture semantic finding from the invented rule; not legal truth."}
                candidates[label] = {"scale": "0-100", "dimensions": {n: {"score": score, "rationale": "Fixture score chosen to exercise the gate."} for n in WEIGHTS},
                    "items": items, "outcome": "no_ticket" if "Outcome: no_ticket" in answer else "ticket",
                    "outcome_supported": not harmful, "uncertainty": ""}
            value = {"candidates": candidates, "comparison": "Fixture comparison only."}
        elif request.role == "maintainer":
            trace_ids = [t["trace_id"] for t in payload["training"]]
            value = {"patterns": [{"observation": "Fixture basic responses could make the exception check explicit.",
                "hypothesized_cause": "A procedural reminder might help; this is a fixture hypothesis.", "confidence": "low",
                "trace_ids": trace_ids[:1], "successful_comparison": "No causal claim from fixtures.",
                "corrective_procedure": GOOD_PHRASE, "limits": "Invented mechanics only.", "source_versions": ["fiction-v1"],
                "contradictions": [], "status": "hypothesis"}]}
        elif request.role == "proposer":
            parent = payload["incumbent"]
            old = GOOD_PHRASE if GOOD_PHRASE in parent["core"] else SEED_PHRASE
            new = GOOD_PHRASE + " " + HARM_PHRASE if old == GOOD_PHRASE else GOOD_PHRASE
            value = {"id": payload["proposal_id"], "skill_id": parent["skill_id"], "learner_lane_id": parent["learner_lane_id"],
                "parent_hash": parent["content_hash"], "target": "CORE.md", "old": old, "new": new,
                "purpose": "Fixture change for deterministic acceptance/rejection proof.", "pattern_ids": [payload["patterns"][0]["id"]],
                "rationale": "Exercise the software gate.", "expected_improvement": "Fixture score increase.",
                "regression_risks": "The second fixture proposal intentionally causes material harm.", "source_versions": parent["source_versions"]}
        elif request.role in {"generator", "challenger", "verifier"}:
            family = payload["family"]
            scope = Scope.model_validate(payload["scope"])
            if request.role == "challenger":
                value = {"status": "checked", "findings": ["Fixture family review; no legal truth claim."]}
            else:
                value = family_cases(scope, family["id"], family["split"])
                if request.role == "verifier":
                    value = {**value, "status": "accepted", "review_receipt": "fixture-separate-verifier"}
        else:
            raise AssertionError("unknown fixture role")
        if value is not None:
            text = json.dumps(value)
        return Response(text=text, parsed=value, fixture=True,
                        attempts=[{"id": request.call_id, "transport": "fixture", "visible_model_calls": 1}],
                        metrics={"input_tokens": None, "output_tokens": None, "cost_usd": None, "latency_ms": 0.0})
