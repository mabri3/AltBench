"""Explicit ad hoc solve/evaluate and resume, shared by hosts."""
from .authority import PinnedAuthority
from .contracts import PrivateKey, PublicCase, Scope, SetupError
from .evaluation import evaluate, evaluator_request
from .planning import EVALUATOR, LEARNERS, cell
from .runs import RecordedRunner, create_run, finish_run, inspect_run
from .runtime import learner_request, solve
from .skills import get_skill
from .storage import Store, base, digest


def solve_request(store: Store, scope: Scope, plan: dict, provider, *, resume_id=None):
    case = PublicCase.model_validate(plan["request_case"])
    lane = plan["lane"]
    if lane not in LEARNERS:
        raise SetupError("select an exact learner lane")
    sources = PinnedAuthority(store).read(scope, case.source_versions)
    if any(a.fixture != (provider.mode == "fixture") for a in sources):
        raise SetupError("fixture/legal runtime evidence mode mismatch")
    skill = get_skill(store, scope, plan["skill_version"], lane) if plan["skill_version"] else None
    snapshot_hash = digest({"case": case.model_dump(), "sources": [a.model_dump() for a in sources],
                            "skill": skill.model_dump() if skill else None})
    if plan.get("snapshot_hash") and plan["snapshot_hash"] != snapshot_hash:
        raise SetupError("ad hoc solve input drift")
    plan = {**plan, "snapshot_hash": snapshot_hash}
    request = learner_request(case, sources, skill, lane, LEARNERS[lane], plan["prompts"]["answer"],
                              "solve0", plan["limits"]["learner_chars"], plan["limits"]["input_chars"])
    schedule = [cell("solve0", "learner", LEARNERS[lane], plan["limits"]["learner_chars"])]
    manifest = store.get(scope, "runs", resume_id) if resume_id else create_run(store, scope, kind="solve", plan=plan, schedule=schedule, lane=lane)
    if manifest["plan_hash"] != digest(plan):
        raise SetupError("solve resume configuration mismatch")
    result = solve(RecordedRunner(store, scope, manifest, provider), request)
    identity = manifest["id"] + "-answer"
    store.put(scope, "answers", identity, {**base(scope, identity), "run_id": manifest["id"], "case_id": case.id,
              "skill_id": skill.id if skill else None, "learner_lane_id": lane, **result})
    return finish_run(store, scope, manifest["id"], {"status": "complete" if result["available"] else "no_answer",
             "answer": result["answer"], "answer_id": identity, "evidence_valid": result["evidence_valid"],
             "fixture": result["fixture"], "next_action": "evaluate explicitly if wanted; feedback cannot rewrite a skill"})


def evaluate_run(store: Store, scope: Scope, run_id: str, provider, *, resume_id=None):
    parent = store.get(scope, "runs", run_id)
    if parent["kind"] != "solve":
        result = inspect_run(store, scope, run_id)
        return {"status": "already_scheduled", "run_id": run_id, "summary": result["summary"]}
    plan = parent["plan"]
    case = PublicCase.model_validate(plan["request_case"])
    sources = PinnedAuthority(store).read(scope, case.source_versions)
    answer = store.get(scope, "answers", run_id + "-answer")
    if not answer["available"]:
        raise SetupError("no answer to evaluate")
    skill = get_skill(store, scope, plan["skill_version"], plan["lane"]) if plan["skill_version"] else None
    snapshot = digest({"case": case.model_dump(), "sources": [a.model_dump() for a in sources],
                       "skill": skill.model_dump() if skill else None})
    if snapshot != plan["snapshot_hash"] or digest(answer["raw_text"]) != answer["output_hash"]:
        raise SetupError("evaluation inputs differ from the frozen answer/source snapshot")
    plan = {**plan, "evaluation_answer_hash": digest(answer)}
    # Ad hoc evaluation is rubric-only. Private test keys cannot be discovered by ID.
    request, mapping = evaluator_request(case, None, sources, {"response": answer["answer"]}, EVALUATOR,
        plan["prompts"]["evaluator"], "evaluate0", plan["limits"]["evaluator_chars"], ["response"])
    schedule = [cell("evaluate0", "evaluator", EVALUATOR, plan["limits"]["evaluator_chars"])]
    manifest = store.get(scope, "runs", resume_id) if resume_id else create_run(store, scope, kind="evaluate", plan=plan, schedule=schedule, parent=run_id)
    if manifest["plan_hash"] != digest(plan):
        raise SetupError("evaluation resume inputs changed")
    judgment = evaluate(RecordedRunner(store, scope, manifest, provider), request, mapping, {"response": answer["answer"]}, None)
    return finish_run(store, scope, manifest["id"], {"status": "complete", "judgment": judgment,
        "next_action": "rubric-only evaluation cannot supply required-item acceptance evidence"})


def resume_run(store: Store, scope: Scope, run_id: str, provider):
    from .evolution import final_test, run_baseline, run_evolution
    from .generation import generate_corpus
    inspection = inspect_run(store, scope, run_id)
    manifest = inspection["manifest"]
    if inspection["summary"] is not None:
        return {"status": "already_complete", "run_id": run_id, "summary": inspection["summary"]}
    plan, kind = manifest["plan"], manifest["kind"]
    if kind == "baseline":
        return run_baseline(store, scope, plan, provider, resume_id=run_id)
    if kind == "evolution":
        return run_evolution(store, scope, plan, provider, manifest["learner_lane_id"], resume_id=run_id)
    if kind == "final":
        return final_test(store, scope, plan, provider, resume_id=run_id)
    if kind == "corpus":
        return generate_corpus(store, scope, plan, provider, resume_id=run_id)
    if kind == "solve":
        return solve_request(store, scope, plan, provider, resume_id=run_id)
    if kind == "evaluate":
        return evaluate_run(store, scope, manifest["parent"], provider, resume_id=run_id)
    raise SetupError("this run kind does not support resume")
