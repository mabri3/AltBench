"""Explicit eligibility and direct dependency review flags. No automatic rule edits."""
from .contracts import Scope, SetupError, identifier
from .storage import Store, base, uid


def record_feedback(store: Store, scope: Scope, run_id: str, value: dict) -> dict:
    store.get(scope, "runs", run_id)
    required = {"answer_id", "type", "correction", "author", "review_status", "permission_scope", "matter_id"}
    if set(value) != required or value["type"] not in {"format_edit", "fact_correction", "missing_issue", "source_correction", "conclusion_correction", "approval", "later_outcome"}:
        raise SetupError("invalid feedback fields/type")
    answer = store.get(scope, "answers", value["answer_id"])
    if answer["run_id"] != run_id:
        raise SetupError("feedback answer belongs to another run")
    identifier(value["matter_id"])
    result = {**base(scope, uid("feedback")), **value, "run_id": run_id, "skill_id": answer.get("skill_id"), "status": "pending"}
    store.put(scope, "feedback", result["id"], result)
    return result


def review_feedback(store: Store, scope: Scope, event_id: str, decision: str) -> dict:
    event = store.get(scope, "feedback", event_id)
    if decision not in {"eligible", "rejected"}:
        raise SetupError("feedback review must be eligible or rejected")
    with store.lock(scope, "feedback-" + event_id):
        value = {**base(scope, event_id), "decision": decision, "permission_scope": event["permission_scope"],
                 "matter_id": event["matter_id"], "derived_role": "format_regression" if event["type"] == "format_edit" else "regression_candidate",
                 "legal_truth": False, "source_event": event_id}
        store.put(scope, "feedback-reviews", event_id, value)
        if decision == "eligible":
            store.put(scope, "eligibility-queue", event_id, value)
        store.append(scope, {"type": "feedback_reviewed", "event_id": event_id, "decision": decision})
    return value


def dependency(value: str) -> str:
    try:
        kind, identity = value.split(":", 1)
    except ValueError as exc:
        raise SetupError("dependency must be authority-version:<id>, skill-version:<id>, or fact:<id>") from exc
    if kind not in {"authority-version", "skill-version", "fact"}:
        raise SetupError("unsupported direct dependency type")
    identifier(identity)
    return value


def record_decision(store: Store, scope: Scope, value: dict) -> dict:
    required = {"id", "matter_id", "recommendation", "product", "facts", "assumptions", "dependencies", "approval_status", "approval_actor", "review_date", "supersedes"}
    if set(value) != required or value["approval_status"] not in {"not_approved", "approved", "rejected"}:
        raise SetupError("invalid decision/approval record")
    identifier(value["matter_id"])
    if value["approval_status"] == "approved" and not value["approval_actor"]:
        raise SetupError("approval requires an actual recorded actor")
    for dep in value["dependencies"]:
        dependency(dep)
        kind, identity = dep.split(":", 1)
        if kind != "fact":
            store.get(scope, "authority" if kind == "authority-version" else "skills", identity)
    if value["supersedes"]:
        store.get(scope, "decisions", value["supersedes"])
    result = {**base(scope, value["id"]), **value}
    store.put(scope, "decisions", value["id"], result)
    return result


def impacted_decisions(store: Store, scope: Scope, changed: str) -> list[dict]:
    dependency(changed)
    return [d for d in store.list(scope, "decisions") if changed in d["dependencies"]]


def record_change(store: Store, scope: Scope, value: dict) -> dict:
    if set(value) != {"id", "dependency", "description", "evidence"} or not value["evidence"]:
        raise SetupError("change requires direct dependency and evidence")
    affected = impacted_decisions(store, scope, value["dependency"])
    result = {**base(scope, value["id"]), **value, "affected_decisions": [d["id"] for d in affected]}
    store.put(scope, "changes", value["id"], result)
    for d in affected:
        identity = value["id"] + "-" + d["id"]
        store.put(scope, "review-flags", identity, {**base(scope, identity), "decision_id": d["id"], "change_id": value["id"], "status": "needs_review"})
    return result
