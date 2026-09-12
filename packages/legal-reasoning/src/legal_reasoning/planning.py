"""Call-free configuration validation and a fully enumerated, hash-pinned plan."""
from __future__ import annotations

from pathlib import Path
import tomllib
import random
import json

from .authority import PinnedAuthority
from .contracts import Model, Review, Scope, SetupError, identifier
from .corpus import load_corpus, validate_exposure
from .skills import get_skill
from .storage import Store, base, digest, encode, uid
from .runs import code_hash
from .evaluation import WEIGHTS


TEACHER = Model(provider="chatgpt", model="gpt-6-astra", effort="high")
LEARNERS = {"sol-medium": Model(provider="chatgpt", model="gpt-5.6-sol", effort="medium"),
            "luna-medium": Model(provider="chatgpt", model="gpt-5.6-luna", effort="medium")}
EVALUATOR = LEARNERS["sol-medium"]


def read_config(path: Path) -> dict:
    value = tomllib.loads(path.read_text())
    allowed = {"schema_version", "workflow_id", "skill_id", "workspace_id", "enabled", "teacher", "learners", "evaluator",
               "corpus", "evolution", "runtime", "execution", "resolved", "limits", "readiness"}
    if set(value) - allowed or value.get("schema_version") != 1:
        raise SetupError("unsupported reasoning configuration fields/version")
    section_fields = {
        "teacher": {"provider", "model", "effort"}, "evaluator": {"provider", "model", "effort", "source_mode"},
        "corpus": {"profile", "target_cases", "family_split"},
        "evolution": {"max_proposals_per_learner", "validation_repeats", "stop_after_consecutive_rejections", "failure_trace_sample", "success_trace_sample"},
        "runtime": {"source_mode", "learner_calls_per_answer", "wiki_access"},
        "execution": {"default_mode", "live_calls_enabled", "authorization_receipt", "max_transport_retries"},
        "resolved": {"corpus_id"}, "limits": {"input_chars", "learner_chars", "evaluator_chars", "teacher_chars", "max_calls", "wall_seconds"},
        "readiness": {"source_scope_review", "exposure_audit", "measurement_calibration", "provider_probe"},
    }
    for name, fields in section_fields.items():
        if not isinstance(value.get(name, {}), dict) or set(value.get(name, {})) - fields:
            raise SetupError(f"unknown {name} fields; credentials and commands are not configuration")
    if type(value.get("enabled")) is not bool or type(value["execution"].get("live_calls_enabled")) is not bool:
        raise SetupError("feature and execution flags must be booleans")
    Scope(workspace_id=value["workspace_id"], workflow_id=value["workflow_id"])
    identifier(value["skill_id"])
    if Model.model_validate(value["teacher"]) != TEACHER:
        raise SetupError("teacher must be chatgpt / gpt-6-astra / high")
    learners = {v["id"]: Model.model_validate({k: x for k, x in v.items() if k != "id"}) for v in value["learners"]}
    if learners != LEARNERS or len(value["learners"]) != 2:
        raise SetupError("both exact Sol Medium and Luna Medium lineages are required")
    evaluator = {k: v for k, v in value["evaluator"].items() if k != "source_mode"}
    if Model.model_validate(evaluator) != EVALUATOR or value["evaluator"].get("source_mode") != "frozen_only":
        raise SetupError("evaluator must be isolated Sol Medium with frozen sources")
    if value["runtime"] != {"source_mode": "frozen_packet", "learner_calls_per_answer": 1, "wiki_access": False}:
        raise SetupError("primary runtime requires one call, frozen packet, and no wiki")
    if value["execution"].get("default_mode") not in {"fixture", "live"}:
        raise SetupError("mode must be fixture or live")
    if type(value["execution"].get("max_transport_retries")) is not int or not 0 <= value["execution"]["max_transport_retries"] <= 1:
        raise SetupError("only zero or one predeclared transport retry is supported")
    for name in ("max_proposals_per_learner", "validation_repeats", "stop_after_consecutive_rejections", "failure_trace_sample", "success_trace_sample"):
        if type(value["evolution"].get(name)) is not int or value["evolution"][name] < 1:
            raise SetupError(f"evolution.{name} must be positive")
    if value["evolution"]["validation_repeats"] < 3:
        raise SetupError("at least three validation repetitions are required")
    counts = value["corpus"]["family_split"]
    if len(counts) != 3 or any(type(n) is not int or n < 1 for n in counts):
        raise SetupError("family_split requires three positive counts")
    if value["corpus"]["target_cases"] < sum(counts) * 2:
        raise SetupError("corpus must support material distinctions in each family")
    return value


def cell(identity: str, role: str, model: Model, ceiling: int, **metadata) -> dict:
    return {"id": identifier(identity), "role": role, "model": model.model_dump(), "output_chars": ceiling, **metadata}


def phase_schedule(phase: str, cases, lanes: list[str], conditions: list[str], repeats: int, limits: dict) -> list[dict]:
    result = []
    for lane in lanes:
        base_order = list(conditions)
        random.SystemRandom().shuffle(base_order)
        for rep in range(repeats):
            for index, case in enumerate(cases):
                prefix = f"{phase}-{lane}-r{rep}-{case.id}"
                for condition in conditions:
                    result.append(cell(prefix + "-" + condition, "learner", LEARNERS[lane], limits["learner_chars"],
                                       case_id=case.id, lane=lane, repeat=rep, condition=condition, phase=phase))
                result.append(cell(prefix + "-judge", "evaluator", EVALUATOR, limits["evaluator_chars"],
                                   case_id=case.id, lane=lane, repeat=rep, conditions=conditions,
                                   # Balanced order varies by case and repetition, fixed before any output.
                                   rotation=(index + rep) % len(conditions),
                                   label_order=base_order[(index + rep) % len(conditions):] + base_order[:(index + rep) % len(conditions)], phase=phase))
    return result


def build_plan(store: Store, scope: Scope, config: dict, prompts: dict, adapter_audit: dict, *, parent_run: str | None = None) -> dict:
    if parent_run:
        store.get(scope, "runs", parent_run)
    identity = uid("plan")
    mode = config["execution"]["default_mode"]
    limits = {"input_chars": 200000, "learner_chars": 12000, "evaluator_chars": 24000, "teacher_chars": 30000,
              **config.get("limits", {})}
    if any(type(v) is not int or v < 1 for v in limits.values()):
        raise SetupError("limits must be positive integer ceilings")
    defects, records, schedules = [], {}, []
    corpus = None
    cases, keys = [], []
    try:
        corpus, cases, keys = load_corpus(store, scope, config.get("resolved", {}).get("corpus_id", "missing"))
        validate_exposure(store, scope, keys)
        if corpus["fixture"] != (mode == "fixture"):
            defects.append("fixture/legal corpus mode mismatch")
        records["corpora"] = {corpus["id"]: digest(corpus)}
        records["cases"] = {c.id: digest(c) for c in cases}
        records["private-keys"] = {k.case_id: digest(k) for k in keys}
        sources = PinnedAuthority(store).read(scope, cases[0].source_versions)
        records["authority"] = {a.id: digest(a) for a in sources}
        families = [len({k.family_id for k in keys if k.split == split}) for split in ("train", "validation", "test")]
        if families != config["corpus"]["family_split"] or len(cases) != config["corpus"]["target_cases"]:
            defects.append("actual corpus does not match declared counts/family split")
        if any(len(a.text) > limits["input_chars"] for a in sources) or sum(len(a.text) for a in sources) * 2 > limits["input_chars"]:
            defects.append("whole packet exceeds shared input ceiling")
    except (FileNotFoundError, ValueError) as exc:
        defects.append(f"corpus/source preflight: {exc}")
    seeds = {}
    for lane in LEARNERS:
        try:
            skill = get_skill(store, scope, f"{config['skill_id']}-{lane}-v1", lane)
            seeds[lane] = skill.id
            records.setdefault("skills", {})[skill.id] = digest(skill)
        except (FileNotFoundError, ValueError) as exc:
            defects.append(f"seed {lane}: {exc}")
    if len(seeds) == 2 and len({get_skill(store, scope, i).core for i in seeds.values()}) != 1:
        defects.append("learners do not start with identical seed cores")
    readiness_receipts = {}
    review_targets = {"source_scope_review": digest(records.get("authority", {})),
                      "exposure_audit": corpus["public_hash"] if corpus else None,
                      "measurement_calibration": digest({"model": EVALUATOR.model_dump(), "prompt": prompts.get("evaluator"), "weights": WEIGHTS})}
    if mode == "live":
        if not config["execution"].get("live_calls_enabled") or not config["execution"].get("authorization_receipt"):
            defects.append("live execution is not authorized/enabled")
        for key in ("source_scope_review", "exposure_audit", "measurement_calibration", "provider_probe"):
            if not config.get("readiness", {}).get(key):
                defects.append(f"missing {key} receipt")
        for name, target in review_targets.items():
            try:
                receipt = Review.model_validate_json(Path(config.get("readiness", {})[name]).read_bytes())
                if receipt.status not in {"model_source_checked", "human_reviewed"} or receipt.reviewed_hash != target:
                    raise SetupError("receipt must review the exact frozen content")
                readiness_receipts[name] = receipt.model_dump()
            except (KeyError, TypeError, OSError, ValueError) as exc:
                defects.append(f"{name}: {exc}")
        if adapter_audit.get("status") != "verified" or adapter_audit.get("live_probe") != "passed":
            defects.append("exact provider isolation/schema/effort/output probe is not_probed")
    if cases:
        keyed = {k.case_id: k for k in keys}
        train = [c for c in cases if keyed[c.id].split == "train"]
        validation = [c for c in cases if keyed[c.id].split == "validation"]
        test = [c for c in cases if keyed[c.id].split == "test"]
        lanes = list(LEARNERS)
        schedules += phase_schedule("baseline", train, lanes, ["sources_only", "seed_skill"], 1, limits)
        for lane in lanes:
            for p in range(config["evolution"]["max_proposals_per_learner"]):
                phase = f"p{p}"
                schedules += phase_schedule(phase + "-train", train, [lane], ["incumbent"], 1, limits)
                for role in ("maintainer", "proposer"):
                    schedules.append(cell(f"{phase}-{lane}-{role}", role, TEACHER, limits["teacher_chars"], lane=lane, proposal=p, phase=phase))
                schedules += phase_schedule(phase + "-validation", validation, [lane], ["incumbent", "candidate"], config["evolution"]["validation_repeats"], limits)
        schedules += phase_schedule("final", test, lanes, ["sources_only", "seed_skill", "evolved_skill"], config["evolution"]["validation_repeats"], limits)
    result = {**base(scope, identity), "status": "planned", "mode": mode, "config": config, "config_hash": digest(config),
              "prompts": prompts, "records": records, "seed_skills": seeds, "code_hash": code_hash(),
              "adapter_audit": adapter_audit, "readiness_receipts": readiness_receipts, "review_targets": review_targets,
              "limits": limits, "schedule": schedules,
              "max_transport_retries": config["execution"]["max_transport_retries"], "defects": defects, "parent_run_id": parent_run,
              "call_estimate": {"scheduled_upper_bound": len(schedules), "retry_upper_bound": len(schedules) * config["execution"]["max_transport_retries"],
                                "final_seed_alias_removed_after_lock": True}, "corpus_id": corpus["id"] if corpus else None}
    store.put(scope, "plans", identity, result)
    return result


def verify_plan(store: Store, scope: Scope, plan: dict) -> None:
    if plan["code_hash"] != code_hash() or plan["config_hash"] != digest(plan["config"]):
        raise SetupError("code or configuration drift requires a new plan")
    if (plan["workspace_id"], plan["workflow_id"]) != (scope.workspace_id, scope.workflow_id):
        raise SetupError("cross-workflow plan")
    for area, entries in plan["records"].items():
        for identity, sha in entries.items():
            if digest(store.get(scope, area, identity)) != sha:
                raise SetupError(f"frozen {area} record changed")
    for name, receipt in plan.get("readiness_receipts", {}).items():
        if json.loads(Path(plan["config"]["readiness"][name]).read_bytes()) != receipt:
            raise SetupError("frozen review receipt changed")


def freeze(store: Store, scope: Scope, plan: dict) -> dict:
    verify_plan(store, scope, plan)
    if plan["defects"] or not plan["schedule"]:
        raise SetupError("plan cannot freeze: " + "; ".join(plan["defects"]))
    validate_exposure(store, scope, load_corpus(store, scope, plan["corpus_id"])[2])
    frozen = {**plan, "status": "frozen"}
    store.put(scope, "frozen-plans", plan["id"], frozen)
    return frozen
