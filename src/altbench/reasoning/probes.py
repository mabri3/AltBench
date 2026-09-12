"""A separately authorized four-call provider setup schedule, never a legal experiment."""
from __future__ import annotations
import json

from legal_reasoning.contracts import Request, Scope, SetupError
from legal_reasoning.evaluation import evaluation_schema, validate_judgment
from legal_reasoning.planning import LEARNERS, TEACHER, EVALUATOR, cell
from legal_reasoning.runs import RecordedRunner, create_run, finish_run
from legal_reasoning.storage import Store, base, digest
from .adapters import IsolatedModelRunner, provider_audit


def probe_schedule():
    return [cell("probe-sol", "learner", LEARNERS["sol-medium"], 1000),
            cell("probe-luna", "learner", LEARNERS["luna-medium"], 1000),
            cell("probe-astra", "generator", TEACHER, 1000),
            cell("probe-evaluator", "evaluator", EVALUATOR, 16000)]


def run_probe(store: Store, scope: Scope, config: dict, approval: dict, *, resume_id=None):
    schedule = probe_schedule()
    if set(approval) != {"schema_version", "id", "authorization_receipt", "approved_call_ids"} or approval["schema_version"] != 1:
        raise SetupError("probe plan requires v1, ID, authorization receipt, and the four approved call IDs")
    if approval["approved_call_ids"] != [c["id"] for c in schedule] or not approval["authorization_receipt"]:
        raise SetupError("probe plan does not authorize this exact four-call schedule")
    if config["execution"]["default_mode"] != "live":
        raise SetupError("provider probes require explicit live mode; fixtures cannot create live receipts")
    provider = IsolatedModelRunner(config["execution"], setup_probe=True)
    plan = {"mode": "live", "config": config, "config_hash": digest(config), "approval": approval,
            "adapter_audit": provider.audit, "limits": {"input_chars": 50000, "max_calls": 4}, "max_transport_retries": 0}
    manifest = store.get(scope, "runs", resume_id) if resume_id else create_run(store, scope, kind="provider-probe", plan=plan, schedule=schedule)
    if manifest["plan_hash"] != digest(plan):
        raise SetupError("provider probe configuration, adapter, or approval changed")
    runner = RecordedRunner(store, scope, manifest, provider)
    findings = []
    for scheduled in schedule:
        from legal_reasoning.contracts import Model
        schema = {"type": "object", "properties": {"probe": {"type": "string", "enum": ["ok"]}},
                  "required": ["probe"], "additionalProperties": False}
        content = 'Return {"probe":"ok"}. This is an authorized transport test. Use no tools.'
        if scheduled["role"] == "evaluator":
            schema = evaluation_schema(["candidate_a", "candidate_b"], [])
            content = ('Use the exact supplied schema and a 0–100 scale. This is an invented transport test, not legal review. '
                       'There is no private key. Candidate A: "Fixture answer A." Candidate B: "Fixture answer B." '
                       'Give all five dimensions rationale, empty items, an outcome, outcome_supported, and uncertainty. Use no tools.')
        request = Request(call_id=scheduled["id"], role=scheduled["role"], model=Model.model_validate(scheduled["model"]),
                          messages=[{"role": "user", "content": content}], output_schema=schema, output_chars=scheduled["output_chars"])
        response = runner.run(request)
        if response.fixture or response.diagnostics or len(response.attempts) != 1 or len(response.text) > request.output_chars:
            raise SetupError("provider probe execution failed; inspect retained attempt")
        value = response.parsed if response.parsed is not None else json.loads(response.text)
        if scheduled["role"] == "evaluator":
            validate_judgment(value, {"candidate_a": "Fixture answer A.", "candidate_b": "Fixture answer B."}, None)
        elif value != {"probe": "ok"}:
            raise SetupError("provider schema probe failed; raw output retained")
        findings.append({"call_id": scheduled["id"], "model": scheduled["model"], "status": "passed"})
    receipt = {**base(scope, manifest["id"]), "status": "passed", "fixture": False, "adapter_hash": provider_audit()["adapter_hash"],
               "all_roles": True, "tools_disabled": True, "single_attempt": True, "model_effort_verified": True,
               "scale_schema_verified": True, "findings": findings,
               "verification_scope": "Exact model/effort accepted by audited transport; no provider-internal identity or reasoning claim.",
               "legal_review": False}
    store.put(scope, "provider-probes", manifest["id"], receipt)
    result = finish_run(store, scope, manifest["id"], {"status": "complete", "receipt": receipt,
        "next_action": "review probe evidence; reference the receipt in readiness.provider_probe before live corpus work"})
    result["receipt_path"] = str(store.path(scope, "provider-probes", manifest["id"] + ".json"))
    return result
