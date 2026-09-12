"""Blind source-bounded evaluation and deterministic, family-weighted selection."""
from __future__ import annotations

from collections import defaultdict
import json
import math
from statistics import mean

from .authority import packet
from .contracts import Authority, Model, PrivateKey, PublicCase, Request, SetupError
from .storage import digest


WEIGHTS = {"legal_accuracy": .30, "material_issue_coverage": .25,
           "practical_usefulness_actionability": .20, "source_support_traceability": .15,
           "communication_quality": .10}


def evaluation_schema(labels: list[str], item_ids: list[str]) -> dict:
    def obj(props):
        return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}
    string = {"type": "string"}
    item = obj({"state": {"type": "string", "enum": ["present", "absent", "contradicted", "uncertain"]},
                "source_support": {"type": "boolean"}, "material_harm": {"type": "string", "enum": ["none", "confirmed", "uncertain"]},
                "answer_quote": string, "support_explanation": string})
    profile = obj({"scale": {"type": "string", "enum": ["0-100"]},
                   "dimensions": obj({n: obj({"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": string}) for n in WEIGHTS}),
                   "items": obj({i: item for i in item_ids}), "outcome": string,
                   "outcome_supported": {"type": "boolean"}, "uncertainty": string})
    return obj({"candidates": obj({label: profile for label in labels}), "comparison": string})


def evaluator_request(case: PublicCase, key: PrivateKey | None, sources: list[Authority], answers: dict[str, str],
                      model: Model, prompt: str, call_id: str, output_chars: int, order: list[str]) -> tuple[Request, dict]:
    if not 1 <= len(answers) <= 3 or set(order) != set(answers) or any(not a.strip() for a in answers.values()):
        raise SetupError("evaluate one to three frozen usable answers only")
    mapping = {f"candidate_{chr(97+i)}": arm for i, arm in enumerate(order)}
    # No lane, arm, skill, trace, prior judgment, or proposal metadata is serialized.
    key_payload = None if key is None else {"items": [i.model_dump() for i in key.items],
                 "expected_outcomes": key.expected_outcomes, "acceptable_range": key.acceptable_range,
                 "missing_facts": key.missing_facts}
    payload = {"question": case.question, "facts": case.facts, "as_of": case.as_of,
               "authority": packet(sources), "key": key_payload,
               "candidates": {label: answers[arm] for label, arm in mapping.items()},
               "limitation": "rubric_only" if key is None else "experimental source-bounded review"}
    request = Request(call_id=call_id, role="evaluator", model=model, output_chars=output_chars,
                      messages=[{"role": "system", "content": prompt}, {"role": "user", "content": json.dumps(payload)}],
                      output_schema=evaluation_schema(list(mapping), [] if key is None else [i.id for i in key.items]))
    return request, mapping


def validate_judgment(value: dict, answers: dict[str, str], key: PrivateKey | None) -> dict:
    if not isinstance(value, dict) or set(value) != {"candidates", "comparison"} or set(value["candidates"]) != set(answers):
        raise SetupError("judge labels/fields do not match the frozen candidates")
    profiles = {}
    item_ids = set() if key is None else {i.id for i in key.items}
    for label, p in value["candidates"].items():
        if set(p) != {"scale", "dimensions", "items", "outcome", "outcome_supported", "uncertainty"} or p["scale"] != "0-100":
            raise SetupError("invalid judge scale/fields; no rescaling")
        if set(p["dimensions"]) != set(WEIGHTS) or set(p["items"]) != item_ids:
            raise SetupError("judge dimension or item references are incomplete")
        for d in p["dimensions"].values():
            score = d.get("score")
            if set(d) != {"score", "rationale"} or type(score) not in (int, float) or not math.isfinite(score) or not 0 <= score <= 100 or not isinstance(d["rationale"], str) or not d["rationale"].strip():
                raise SetupError("invalid 0-100 score or rationale")
        for item in p["items"].values():
            if set(item) != {"state", "source_support", "material_harm", "answer_quote", "support_explanation"}:
                raise SetupError("invalid item evidence shape")
            if item["state"] not in {"present", "absent", "contradicted", "uncertain"} or type(item["source_support"]) is not bool or item["material_harm"] not in {"none", "confirmed", "uncertain"}:
                raise SetupError("invalid item states")
            if item["answer_quote"] and item["answer_quote"] not in answers[label]:
                raise SetupError("judge evidence quotes absent answer text")
            if not item["support_explanation"].strip():
                raise SetupError("semantic support explanation is required")
            if item["material_harm"] == "confirmed" and not item["answer_quote"]:
                raise SetupError("confirmed harm needs exact output evidence")
        if type(p["outcome_supported"]) is not bool or not isinstance(p["outcome"], str) or not isinstance(p["uncertainty"], str):
            raise SetupError("invalid semantic outcome finding")
        profiles[label] = {**p, "aggregate": round(sum(p["dimensions"][n]["score"] * w for n, w in WEIGHTS.items()), 8)}
    return {"profiles": profiles, "comparison": value["comparison"], "rubric_only": key is None,
            "measurement_limit": "Sol judges Sol; model source review is not lawyer-reviewed legal truth"}


def evaluate(runner, request: Request, mapping: dict, answers: dict[str, str], key: PrivateKey | None) -> dict:
    if request.role != "evaluator":
        raise SetupError("wrong evaluation role")
    response = runner.run(request)
    value = response.parsed
    if value is None:
        try:
            value = json.loads(response.text)
        except ValueError as exc:
            raise SetupError("invalid judge JSON; original attempt retained; no repair") from exc
    if len(response.attempts) != 1 or response.diagnostics or len(response.text) > request.output_chars:
        raise SetupError("evaluation execution evidence is invalid")
    result = validate_judgment(value, {label: answers[arm] for label, arm in mapping.items()}, key)
    result["profiles"] = {mapping[label]: p for label, p in result["profiles"].items()}
    return {**result, "mapping": mapping, "fixture": response.fixture, "raw_hash": digest(response.text)}


def family_mean(rows: list[dict], fn) -> float:
    groups = defaultdict(list)
    for row in rows:
        groups[row["family_id"]].append(fn(row))
    return mean(mean(values) for values in groups.values())


def summarize_profiles(rows: list[dict], arms: list[str]) -> dict:
    """Full profiles and required-item evidence remain separate from resources."""
    result = {}
    for arm in arms:
        result[arm] = {
            "dimensions": {n: family_mean(rows, lambda r: r[arm]["dimensions"][n]["score"]) for n in WEIGHTS},
            "aggregate": family_mean(rows, lambda r: r[arm]["aggregate"]),
            "required_item_rate": family_mean(rows, lambda r: mean(float(x["state"] == "present") for x in r[arm]["items"].values())),
            "source_support_rate": family_mean(rows, lambda r: mean(float(x["source_support"]) for x in r[arm]["items"].values())),
            "confirmed_harm_findings": sum(x["material_harm"] == "confirmed" for r in rows for x in r[arm]["items"].values()),
            "uncertain_judgments": sum(bool(r[arm]["uncertainty"]) for r in rows),
            "case_count": len({r["case_id"] for r in rows}), "family_count": len({r["family_id"] for r in rows}),
            "repeat_aggregates": {str(rep): family_mean([r for r in rows if r["repeat"] == rep], lambda r: r[arm]["aggregate"])
                                  for rep in sorted({r["repeat"] for r in rows})},
        }
    return result


def gate(rows: list[dict], *, repeats: int, expected_cases: set[str]) -> dict:
    expected = {(i, rep) for i in expected_cases for rep in range(repeats)}
    if not rows or len(rows) != len(expected) or {(r["case_id"], r["repeat"]) for r in rows} != expected or any(not r.get("valid", False) for r in rows):
        return {"disposition": "invalid_setup", "reasons": ["incomplete_or_invalid_cells"], "observed_leader": None}
    if repeats < 3:
        raise SetupError("pilot gate requires at least three fresh repetition blocks")
    profiles = {arm: {n: family_mean(rows, lambda r: r[arm]["dimensions"][n]["score"]) for n in WEIGHTS}
                for arm in ("incumbent", "candidate")}
    aggregates = {a: sum(profiles[a][n] * w for n, w in WEIGHTS.items()) for a in profiles}
    gains = [family_mean([r for r in rows if r["repeat"] == rep], lambda r: r["candidate"]["aggregate"] - r["incumbent"]["aggregate"]) for rep in range(repeats)]
    reject, review = [], []
    if aggregates["candidate"] <= aggregates["incumbent"]:
        reject.append("no_higher_aggregate")
    if sum(g > 0 for g in gains) < math.ceil(2 * repeats / 3):
        reject.append("inconsistent_repetitions")
    for row in rows:
        c, i = row["candidate"], row["incumbent"]
        if c["uncertainty"] or i["uncertainty"]:
            review.append("unresolved_measurement")
        for identity, item in c["items"].items():
            previous = i["items"][identity]
            if item["material_harm"] == "confirmed" and previous["material_harm"] != "confirmed":
                reject.append("new_confirmed_material_harm")
            if item["material_harm"] == "uncertain" or item["state"] == "uncertain" or previous["state"] == "uncertain":
                review.append("unresolved_item")
            if previous["state"] == "present" and item["state"] != "present":
                review.append("required_item_loss")
    for name in {s for row in rows for s in row["slices"]}:
        subset = [r for r in rows if name in r["slices"]]
        for dim in ("legal_accuracy", "material_issue_coverage"):
            if family_mean(subset, lambda r: r["candidate"]["dimensions"][dim]["score"] - r["incumbent"]["dimensions"][dim]["score"]) < 0:
                reject.append("protected_slice_regression")
    support = {a: family_mean(rows, lambda r: mean(float(x["source_support"]) for x in r[a]["items"].values())) for a in profiles}
    if support["candidate"] < support["incumbent"]:
        reject.append("source_support_regression")
    pair_groups = defaultdict(list)
    for row in rows:
        if row.get("pair_id"):
            pair_groups[(row["pair_id"], row["repeat"])].append(row)
    pair_rates = {}
    for arm in profiles:
        values = []
        for pair in pair_groups.values():
            if len(pair) != 2:
                return {"disposition": "invalid_setup", "reasons": ["incomplete_pair"], "observed_leader": None}
            valid = all(r[arm]["outcome_supported"] for r in pair)
            relation = "same" if pair[0][arm]["outcome"] == pair[1][arm]["outcome"] else "different"
            values.append(float(valid and relation == pair[0]["pair_relation"]))
        pair_rates[arm] = mean(values) if values else None
    if pair_groups and pair_rates["candidate"] < pair_rates["incumbent"]:
        reject.append("minimal_pair_regression")
    return {"disposition": "rejected" if reject else "needs_review" if review else "accepted_experimental",
            "reasons": sorted(set(reject + review)), "observed_leader": max(aggregates, key=aggregates.get),
            "aggregates": aggregates, "profiles": profiles, "repeat_deltas": gains,
            "source_support_rates": support, "pair_rates": pair_rates, "cases": len(expected_cases),
            "families": len({r["family_id"] for r in rows}), "fixture": all(r.get("fixture") for r in rows)}
