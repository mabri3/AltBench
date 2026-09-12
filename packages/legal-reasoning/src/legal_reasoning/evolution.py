"""Sequential offline learning. Private validation never enters proposal payloads."""
from __future__ import annotations

from collections import defaultdict
import json

from .authority import PinnedAuthority, packet
from .contracts import IncompleteError, PrivateKey, PublicCase, Request, Scope, SetupError
from .corpus import load_corpus, validate_exposure
from .evaluation import evaluate, family_mean, gate, summarize_profiles
from .planning import EVALUATOR, LEARNERS, TEACHER, verify_plan
from .runs import RecordedRunner, create_run, finish_run, inspect_run
from .runtime import learner_request, solve
from .skills import apply_proposal, get_skill
from .storage import Store, base, digest, encode, uid


def run_phase(store: Store, scope: Scope, manifest: dict, runner: RecordedRunner, phase: str,
              lane: str, versions: dict[str, str | None]) -> list[dict]:
    plan = manifest["plan"]
    _, cases, keys = load_corpus(store, scope, plan["corpus_id"])
    bycase, bykey = {c.id: c for c in cases}, {k.case_id: k for k in keys}
    rows = []
    judges = [c for c in runner.schedule if c.get("phase") == phase and c.get("lane") == lane and c["role"] == "evaluator"]
    for cell in judges:
        case, key = bycase[cell["case_id"]], bykey[cell["case_id"]]
        prefix = cell["id"].removesuffix("-judge")
        sources = PinnedAuthority(store).read(scope, case.source_versions)
        answers, results = {}, {}
        for condition in cell["conditions"]:
            skill = get_skill(store, scope, versions[condition], lane) if versions[condition] else None
            request = learner_request(case, sources, skill, lane, LEARNERS[lane], plan["prompts"]["answer"],
                                      prefix + "-" + condition, plan["limits"]["learner_chars"], plan["limits"]["input_chars"])
            result = solve(runner, request)
            store.put(scope, "answers", manifest["id"] + "-" + request.call_id, {
                **base(scope, request.call_id), "run_id": manifest["id"], "case_id": case.id,
                "phase": phase, "learner_lane_id": lane, "condition": condition,
                "skill_id": skill.id if skill else None, **result})
            results[condition] = result
            if result["available"]:
                answers[condition] = result["answer"]
        if len(answers) != len(cell["conditions"]):
            raise IncompleteError("a scheduled answer is unavailable; no legal-quality zero was created")
        conditions = list(cell["conditions"])
        rotation = cell["rotation"]
        order = cell.get("label_order", conditions[rotation:] + conditions[:rotation])
        from .evaluation import evaluator_request
        request, mapping = evaluator_request(case, key, sources, answers, EVALUATOR, plan["prompts"]["evaluator"],
                                              cell["id"], plan["limits"]["evaluator_chars"], order)
        # Mapping is an operator-only artifact. It is not in the evaluator request.
        folder = store.path(scope, "run-files", manifest["id"])
        store.write_once(folder / (cell["id"] + "-mapping.json"), encode(mapping))
        judgment = evaluate(runner, request, mapping, answers, key)
        row = {"case_id": case.id, "family_id": key.family_id, "repeat": cell["repeat"],
               "slices": key.slices, "pair_id": key.pair_id, "pair_relation": key.pair_relation,
               "valid": all(r["evidence_valid"] for r in results.values()), "fixture": runner.mode == "fixture",
               "answer_ids": {c: manifest["id"] + "-" + prefix + "-" + c for c in conditions},
               **judgment["profiles"]}
        store.put(scope, "private-results", manifest["id"] + "-" + cell["id"], {
            **base(scope, cell["id"]), "run_id": manifest["id"], "phase": phase, "learner_lane_id": lane, **row})
        rows.append(row)
    return rows


def _campaign(store, scope, plan, kind, schedule, lane=None, resume_id=None):
    verify_plan(store, scope, plan)
    if plan["status"] != "frozen" or plan["defects"]:
        raise SetupError("execution requires a complete frozen plan")
    if kind != "final":
        validate_exposure(store, scope, load_corpus(store, scope, plan["corpus_id"])[2])
    if resume_id:
        manifest = store.get(scope, "runs", resume_id)
        if manifest["plan_hash"] != digest(plan) or manifest["kind"] != kind or manifest["learner_lane_id"] != lane:
            raise SetupError("resume plan, kind, or learner mismatch")
        return manifest
    return create_run(store, scope, kind=kind, plan=plan, schedule=schedule, lane=lane)


def run_baseline(store: Store, scope: Scope, plan: dict, provider, *, resume_id=None) -> dict:
    manifest = _campaign(store, scope, plan, "baseline", [c for c in plan["schedule"] if c.get("phase") == "baseline"], resume_id=resume_id)
    runner = RecordedRunner(store, scope, manifest, provider)
    profiles, details = {}, {}
    all_valid = True
    for lane in LEARNERS:
        rows = run_phase(store, scope, manifest, runner, "baseline", lane,
                         {"sources_only": None, "seed_skill": plan["seed_skills"][lane]})
        profiles[lane] = {a: family_mean(rows, lambda r: r[a]["aggregate"]) for a in ("sources_only", "seed_skill")}
        details[lane] = summarize_profiles(rows, ["sources_only", "seed_skill"])
        all_valid = all_valid and all(r["valid"] for r in rows)
        if all(r["valid"] for r in rows):
            skill = get_skill(store, scope, plan["seed_skills"][lane])
            receipt_id = f"{manifest['id']}-{lane}-seed"
            store.put(scope, "validation-receipts", receipt_id, {**base(scope, receipt_id), "skill_hash": skill.content_hash,
                "skill_id": skill.skill_id, "learner_lane_id": lane, "model": LEARNERS[lane].model_dump(),
                "disposition": "seed_validated", "source_hash": digest(plan["records"]["authority"]),
                "evaluation_hash": digest(plan["prompts"]["evaluator"]), "fixture": runner.mode == "fixture"})
    return finish_run(store, scope, manifest["id"], {"status": "complete" if all_valid else "invalid_setup", "profiles": profiles,
        "profile_details": details, "fixture": runner.mode == "fixture", "legal_quality_result": all_valid and runner.mode == "live", "next_action": "evolve each learner separately"})


def sample_training(store, scope, rows, lane, failure_limit, success_limit):
    failures, successes = [], []
    for row in rows:
        p = row["incumbent"]
        target = failures if any(i["state"] != "present" for i in p["items"].values()) or p["aggregate"] < 90 else successes
        target.append(row)
    def stratified(values, limit):
        families = defaultdict(list)
        for row in values:
            families[row["family_id"]].append(row)
        ordered = []
        while families and len(ordered) < limit:
            for family in list(families):
                if len(ordered) < limit:
                    ordered.append(families[family].pop(0))
                if not families[family]:
                    del families[family]
        return ordered
    selected = stratified(failures, failure_limit) + stratified(successes, success_limit)
    evidence = []
    for row in selected:
        answer_id = row["answer_ids"]["incumbent"]
        answer = store.get(scope, "answers", answer_id)
        key = PrivateKey.model_validate(store.get(scope, "private-keys", row["case_id"]))
        if key.split != "train" or answer["learner_lane_id"] != lane:
            raise SetupError("only same-lane training evidence may enter learning notes")
        public = PublicCase.model_validate(store.get(scope, "cases", row["case_id"]))
        evidence.append({"trace_id": answer_id, "question": public.question, "facts": public.facts,
                         "answer": answer["answer"], "judgment": row["incumbent"],
                         "sources": packet(PinnedAuthority(store).read(scope, public.source_versions))})
    return evidence


def teacher_request(role, plan, call_id, payload):
    return Request(role=role, model=TEACHER, call_id=call_id, output_chars=plan["limits"]["teacher_chars"],
                   messages=[{"role": "system", "content": plan["prompts"][role]},
                             {"role": "user", "content": json.dumps(payload)}])


def teacher_json(runner, request):
    response = runner.run(request)
    if response.diagnostics or len(response.attempts) != 1 or len(response.text) > request.output_chars:
        raise SetupError("teacher execution evidence is invalid")
    try:
        value = response.parsed if response.parsed is not None else json.loads(response.text)
    except ValueError as exc:
        raise SetupError("teacher JSON invalid; raw response retained") from exc
    if not isinstance(value, dict):
        raise SetupError("teacher response must be an object")
    return value


def wiki_check(store: Store, scope: Scope, lane: str) -> dict:
    patterns = [p for p in store.list(scope, "patterns") if p["learner_lane_id"] == lane]
    seen, duplicates, stale, contradictions = {}, [], [], []
    authorities = {a["id"] for a in store.list(scope, "authority")}
    for p in patterns:
        fingerprint = digest(p["observation"].strip().lower())
        if fingerprint in seen:
            duplicates.append([seen[fingerprint], p["id"]])
        seen[fingerprint] = p["id"]
        if not set(p["source_versions"]) <= authorities:
            stale.append(p["id"])
        if p["contradictions"]:
            contradictions.append({"id": p["id"], "links": p["contradictions"]})
    return {"patterns": len(patterns), "duplicate_candidates": duplicates, "stale_sources": stale,
            "contradictions": contradictions, "action": "operator reviews flags; no automatic deletion or rewrite"}


def run_evolution(store: Store, scope: Scope, plan: dict, provider, lane: str, *, resume_id=None) -> dict:
    if lane not in LEARNERS:
        raise SetupError("unknown learner")
    corpus = store.get(scope, "corpora", plan["corpus_id"])
    if store.path(scope, "final-consumption", corpus["private_hash"] + ".json").exists():
        raise SetupError("final set has been exposed; further selection with it is forbidden")
    lock_id = plan["id"] + "-" + lane
    if not resume_id and store.path(scope, "lineage-locks", lock_id + ".json").exists():
        raise SetupError("this learner lineage is already locked")
    schedule = [c for c in plan["schedule"] if c.get("lane") == lane and c.get("phase", "").startswith("p")]
    manifest = _campaign(store, scope, plan, "evolution", schedule, lane, resume_id)
    runner = RecordedRunner(store, scope, manifest, provider)
    incumbent = get_skill(store, scope, plan["seed_skills"][lane], lane)
    history, gates, rejected = [], [], 0
    config = plan["config"]["evolution"]
    for p in range(config["max_proposals_per_learner"]):
        rows = run_phase(store, scope, manifest, runner, f"p{p}-train", lane, {"incumbent": incumbent.id})
        if not all(r["valid"] for r in rows):
            raise SetupError("training evidence is invalid")
        evidence = sample_training(store, scope, rows, lane, config["failure_trace_sample"], config["success_trace_sample"])
        sample_id = f"{manifest['id']}-p{p}-sample"
        store.put(scope, "training-samples", sample_id, {**base(scope, sample_id), "learner_lane_id": lane,
                                                      "trace_ids": [e["trace_id"] for e in evidence]})
        payload = {"training": evidence, "incumbent_core": incumbent.core, "learner_lane_id": lane,
                   "skill_id": incumbent.skill_id, "sanitized_gate_history": history}
        notes = teacher_json(runner, teacher_request("maintainer", plan, f"p{p}-{lane}-maintainer", payload))
        if set(notes) != {"patterns"} or not 1 <= len(notes["patterns"]) <= 8:
            raise SetupError("maintainer must return one to eight supported patterns")
        patterns = []
        for index, pattern in enumerate(notes["patterns"]):
            required = {"observation", "hypothesized_cause", "confidence", "trace_ids", "successful_comparison",
                        "corrective_procedure", "limits", "source_versions", "contradictions", "status"}
            if set(pattern) != required or not pattern["trace_ids"] or not set(pattern["trace_ids"]) <= {e["trace_id"] for e in evidence}:
                raise SetupError("pattern must cite this sampled training evidence")
            if pattern["confidence"] not in {"low", "medium", "high"} or not set(pattern["source_versions"]) <= set(plan["records"]["authority"]):
                raise SetupError("invalid pattern confidence/source scope")
            identity = f"{manifest['id']}-p{p}-pattern{index}"
            record = {**base(scope, identity), "learner_lane_id": lane, "skill_id": incumbent.skill_id,
                      "first_observation": sample_id, "last_observation": sample_id, "last_reviewed": sample_id, **pattern}
            store.put(scope, "patterns", identity, record)
            patterns.append(record)
        proposal_payload = {"patterns": patterns, "incumbent": incumbent.model_dump(), "sanitized_gate_history": history,
                            "proposal_id": f"{manifest['id']}-p{p}", "allowed_files": ["CORE.md", f"adapters/{lane}.md"]}
        proposal = teacher_json(runner, teacher_request("proposer", plan, f"p{p}-{lane}-proposer", proposal_payload))
        if not proposal.get("old") and not proposal.get("new") and proposal.get("rationale"):
            if proposal.get("parent_hash") != incumbent.content_hash or proposal.get("learner_lane_id") != lane:
                raise SetupError("stop proposal has a different parent or lane")
            store.put(scope, "proposals", proposal["id"], {**base(scope, proposal["id"]), **proposal,
                      "disposition": "no_admissible_hypothesis"})
            gates.append({"proposal_id": proposal["id"], "disposition": "no_admissible_hypothesis", "reason_categories": []})
            break
        candidate = apply_proposal(store, scope, incumbent, proposal)
        validation = run_phase(store, scope, manifest, runner, f"p{p}-validation", lane,
                               {"incumbent": incumbent.id, "candidate": candidate.id})
        _, _, keys = load_corpus(store, scope, plan["corpus_id"])
        decision = gate(validation, repeats=config["validation_repeats"], expected_cases={k.case_id for k in keys if k.split == "validation"})
        if proposal["target"].startswith("adapters/") and decision["disposition"] == "accepted_experimental":
            decision["disposition"] = "needs_review"
            decision["reasons"].append("adapter_legal_meaning_review_required")
        gate_id = f"{manifest['id']}-p{p}-gate"
        store.put(scope, "private-gates", gate_id, {**base(scope, gate_id), "learner_lane_id": lane,
                  "candidate_id": candidate.id, "incumbent_id": incumbent.id, **decision})
        disposition = {"proposal_id": proposal["id"], "disposition": decision["disposition"], "reason_categories": decision["reasons"]}
        # Only this coarse projection is reused in a later teacher session.
        history.append(disposition)
        gates.append({**disposition, "gate_id": gate_id, "observed_leader": decision["observed_leader"]})
        if decision["disposition"] == "accepted_experimental":
            with store.lock(scope, "lineage-" + lock_id):
                receipt = {**base(scope, gate_id), "skill_id": candidate.skill_id, "skill_hash": candidate.content_hash,
                    "learner_lane_id": lane, "model": LEARNERS[lane].model_dump(), "disposition": decision["disposition"],
                    "source_hash": digest(plan["records"]["authority"]), "evaluation_hash": digest(plan["prompts"]["evaluator"]),
                    "fixture": runner.mode == "fixture"}
                store.put(scope, "validation-receipts", gate_id, receipt)
                store.pointer(scope, "incumbent-" + lock_id, {"skill_id": candidate.id, "receipt": gate_id})
            incumbent, rejected = candidate, 0
        else:
            rejected += 1
        if decision["disposition"] in {"invalid_setup", "needs_review"} or rejected >= config["stop_after_consecutive_rejections"]:
            break
    unresolved = next((g["disposition"] for g in gates if g["disposition"] in {"needs_review", "invalid_setup"}), None)
    locked = {**base(scope, lock_id), "plan_hash": digest(plan), "learner_lane_id": lane,
              "skill_id": incumbent.id, "skill_hash": incumbent.content_hash, "run_id": manifest["id"]}
    if not unresolved:
        store.put(scope, "lineage-locks", lock_id, locked)
    return finish_run(store, scope, manifest["id"], {"status": unresolved or "complete", "gates": gates,
        "selected_experimental_incumbent": incumbent.id, "fixture": runner.mode == "fixture",
        "next_action": "lock both learners, then run the sealed final campaign; activation remains explicit"})


def final_test(store: Store, scope: Scope, plan: dict, provider, *, resume_id=None) -> dict:
    verify_plan(store, scope, plan)
    locks = {lane: store.get(scope, "lineage-locks", plan["id"] + "-" + lane) for lane in LEARNERS}
    if any(v["plan_hash"] != digest(plan) for v in locks.values()):
        raise SetupError("both learners must be locked against this plan")
    aliases = {lane: locks[lane]["skill_hash"] == get_skill(store, scope, plan["seed_skills"][lane]).content_hash for lane in LEARNERS}
    schedule = []
    alias_indices = {lane: 0 for lane in LEARNERS}
    for original in plan["schedule"]:
        if original.get("phase") != "final":
            continue
        cell = dict(original)
        if aliases[cell["lane"]]:
            if cell.get("condition") == "evolved_skill":
                continue
            if cell["role"] == "evaluator":
                cell["conditions"] = ["sources_only", "seed_skill"]
                # Rebalance the resolved two-condition schedule before exposure.
                lane = cell["lane"]
                rotation = (alias_indices[lane] + int(digest(plan["id"] + lane)[0], 16)) % 2
                alias_indices[lane] += 1
                cell["rotation"] = rotation
                cell["label_order"] = cell["conditions"][rotation:] + cell["conditions"][:rotation]
        schedule.append(cell)
    corpus = store.get(scope, "corpora", plan["corpus_id"])
    consumed_path = store.path(scope, "final-consumption", corpus["private_hash"] + ".json")
    with store.lock(scope, "final-selection"):
        if consumed_path.exists():
            consumed = json.loads(consumed_path.read_bytes())
            if resume_id != consumed["run_id"] or consumed["plan_hash"] != digest(plan):
                raise SetupError("private final test is consumed; only its exact incomplete campaign may resume")
            if inspect_run(store, scope, resume_id)["summary"] is not None:
                raise SetupError("completed final campaign cannot run again")
        else:
            validate_exposure(store, scope, load_corpus(store, scope, plan["corpus_id"])[2])
        manifest = _campaign(store, scope, plan, "final", schedule, resume_id=resume_id)
        store.put(scope, "final-consumption", corpus["private_hash"], {**base(scope, corpus["private_hash"]),
            "run_id": manifest["id"], "plan_hash": digest(plan), "aliases": aliases, "status": "exposed"})
        _, _, keys = load_corpus(store, scope, plan["corpus_id"])
        for key in keys:
            if key.split == "test":
                store.put(scope, "exposures", "final-" + key.fingerprint, {**base(scope, key.case_id),
                    "fingerprint": key.fingerprint, "family_id": key.family_id, "origin_id": key.origin_id,
                    "split": "test", "retired": True, "run_id": manifest["id"]})
    runner = RecordedRunner(store, scope, manifest, provider)
    results, details = {}, {}
    all_valid = True
    for lane in LEARNERS:
        rows = run_phase(store, scope, manifest, runner, "final", lane,
                         {"sources_only": None, "seed_skill": plan["seed_skills"][lane], "evolved_skill": locks[lane]["skill_id"]})
        arms = ["sources_only", "seed_skill"] + ([] if aliases[lane] else ["evolved_skill"])
        all_valid = all_valid and all(r["valid"] for r in rows)
        results[lane] = {a: family_mean(rows, lambda r: r[a]["aggregate"]) for a in arms}
        details[lane] = summarize_profiles(rows, arms)
        if aliases[lane]:
            results[lane]["evolved_skill"] = results[lane]["seed_skill"]
            details[lane]["evolved_skill"] = {**details[lane]["seed_skill"], "alias_of": "seed_skill"}
        results[lane]["primary_delta"] = results[lane]["evolved_skill"] - results[lane]["seed_skill"]
        results[lane]["secondary_delta"] = results[lane]["evolved_skill"] - results[lane]["sources_only"]
    return finish_run(store, scope, manifest["id"], {"status": "complete" if all_valid else "invalid_setup", "profiles": results,
        "profile_details": details, "evolved_alias_of_seed": aliases, "fixture": runner.mode == "fixture", "test_consumed": True,
        "next_action": "operator review only; no more skill proposals may use this test set"})
