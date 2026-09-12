"""Headless argparse handlers. No app import, HTTP session, web or server startup."""
from __future__ import annotations

import argparse
import difflib
import json
from pathlib import Path
import sys

from legal_reasoning.authority import import_authority
from legal_reasoning.bundles import export_bundle, import_bundle
from legal_reasoning.contracts import IncompleteError, Scope, SetupError
from legal_reasoning.corpus import import_corpus, load_corpus
from legal_reasoning.evolution import final_test, run_baseline, run_evolution, wiki_check
from legal_reasoning.feedback import record_feedback, review_feedback, record_decision, impacted_decisions, record_change
from legal_reasoning.fixtures import FixtureRunner
from legal_reasoning.generation import generate_corpus, generation_plan
from legal_reasoning.operations import evaluate_run, resume_run, solve_request
from legal_reasoning.planning import build_plan, freeze, LEARNERS, read_config, verify_plan
from legal_reasoning.runs import inspect_run
from legal_reasoning.skills import activate, get_skill, seed_from_directory
from legal_reasoning.storage import Store, digest, encode
from .adapters import IsolatedModelRunner, provider_audit


ROOT = Path(__file__).resolve().parents[3]


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise SetupError(message)


def parser():
    root = Parser(prog="altbench reasoning", description="Portable prompt learning. All commands are headless.")
    commands = root.add_subparsers(dest="command", required=True)
    def common(p):
        p.add_argument("--config", type=Path, default=ROOT / "config/reasoning-fcra.toml")
        p.add_argument("--store", type=Path, default=ROOT / ".altbench/reasoning")
        p.add_argument("--workflow")
        p.add_argument("--workspace")
        p.add_argument("--parent-run")
        p.add_argument("--execute", action="store_true")
        p.add_argument("--require-accepted", action="store_true")
        return p
    def command(name):
        return common(commands.add_parser(name))
    p = command("test"); p.add_argument("--mode", choices=["fixture"], default="fixture"); p.add_argument("--suite", choices=["workflow", "full"], default="workflow")
    p = command("doctor"); p.add_argument("--offline", action="store_true"); p.add_argument("--probe-plan", type=Path)
    p = command("plan"); p.add_argument("--protocol", type=Path, required=True)
    p = command("freeze"); p.add_argument("--plan", type=Path, required=True)
    for name in ("baseline", "evolve", "final-test"):
        p = command(name); p.add_argument("--plan", type=Path, required=True)
        if name == "evolve": p.add_argument("--learner", choices=list(LEARNERS), required=True)
    for name in ("inspect", "resume", "evaluate"):
        p = command(name); p.add_argument("--run", required=True)
    p = command("solve"); p.add_argument("--request", type=Path, required=True)
    families = {"authority": ["import", "validate"], "corpus": ["import", "validate", "generate"],
                "skill": ["list", "diff", "activate", "rollback"], "wiki": ["check"],
                "feedback": ["record", "review"], "decision": ["record", "impacted-by"], "change": ["record"], "bundle": ["export", "import"]}
    for family, operations in families.items():
        p = commands.add_parser(family)
        sub = p.add_subparsers(dest="operation", required=True)
        for operation in operations:
            q = common(sub.add_parser(operation))
            if operation == "import": q.add_argument("--manifest", type=Path, required=True)
            if family == "corpus" and operation == "validate": q.add_argument("--corpus", required=True)
            if family == "authority" and operation == "validate": q.add_argument("--version", required=True)
            if operation == "generate":
                q.add_argument("--plan", type=Path, required=True); q.add_argument("--dry-run", action="store_true")
            if family == "skill":
                q.add_argument("--skill"); q.add_argument("--learner", choices=list(LEARNERS), default="luna-medium")
                if operation == "diff": q.add_argument("--from", dest="from_version", required=True); q.add_argument("--to", required=True)
                if operation in {"activate", "rollback"}: q.add_argument("--version", required=True)
            if family == "wiki": q.add_argument("--learner", choices=list(LEARNERS), required=True)
            if operation == "record": q.add_argument("--input", type=Path, required=True)
            if family == "feedback" and operation == "record": q.add_argument("--run", required=True)
            if family == "feedback" and operation == "review":
                q.add_argument("--event", required=True); q.add_argument("--decision", choices=["eligible", "rejected"], required=True)
            if operation == "impacted-by": q.add_argument("--dependency", required=True)
            if operation == "export": q.add_argument("--profile", choices=["runtime", "research"], default="runtime"); q.add_argument("--output", type=Path, required=True)
    return root


def read_json(path):
    return json.loads(Path(path).read_bytes())


def environment(args):
    config = read_config(args.config)
    scope = Scope(workspace_id=args.workspace or config["workspace_id"], workflow_id=args.workflow or config["workflow_id"])
    store = Store(args.store)
    prompts_dir = ROOT / "workflows" / scope.workflow_id / "prompts"
    prompts = {p.stem: p.read_text() for p in sorted(prompts_dir.glob("*.md"))}
    seed = ROOT / "workflows" / scope.workflow_id / "skills" / config["skill_id"] / "v1"
    if seed.exists():
        for lane in LEARNERS:
            identity = f"{config['skill_id']}-{lane}-v1"
            if not (args.command == "bundle" and args.operation == "import") and not store.path(scope, "skills", identity + ".json").exists():
                seed_from_directory(store, scope, seed, lane)
    return config, scope, store, prompts


def runner_for(plan):
    if plan["mode"] == "fixture":
        return FixtureRunner()
    config = plan["config"]
    probe = config.get("readiness", {}).get("provider_probe")
    receipt = read_json(probe) if probe else None
    runner = IsolatedModelRunner(config["execution"], receipt)
    if plan["adapter_audit"]["adapter_hash"] != runner.audit["adapter_hash"]:
        raise SetupError("provider adapter changed after plan freeze")
    return runner


def run_command(args):
    if args.command == "test":
        from .verification import verify
        return verify(ROOT, suite=args.suite)
    config, scope, store, prompts = environment(args)
    command, op = args.command, getattr(args, "operation", None)
    if command == "doctor":
        from .probes import probe_schedule, run_probe
        if args.execute:
            if args.offline or args.probe_plan is None:
                raise SetupError("live doctor requires --execute --probe-plan and cannot use --offline")
            return run_probe(store, scope, config, read_json(args.probe_plan))
        audit = provider_audit()
        return {"status": "offline_check_complete", "model_calls": 0, "scope": scope.model_dump(), "enabled_in_chat": config["enabled"],
                "adapter": audit, "source_status": "not_frozen" if not store.list(scope, "corpora") else "imported; inspect corpus review",
                "live_ready": False, "probe_schedule": probe_schedule(), "next_action": audit["next_probe"]}
    if command in {"baseline", "evolve", "final-test", "solve", "evaluate", "resume"} and not args.execute:
        raise SetupError("use --execute for an explicitly authorized execution")
    if command == "plan":
        probe = config.get("readiness", {}).get("provider_probe")
        plan = build_plan(store, scope, config, prompts, provider_audit(read_json(probe) if probe else None), parent_run=args.parent_run)
        args.protocol.mkdir(parents=True, exist_ok=True)
        path = args.protocol / (plan["id"] + ".json")
        if path.exists(): raise SetupError("plan output already exists")
        path.write_bytes(encode(plan))
        return {"status": "planned", "plan": str(path), "defects": plan["defects"], "call_estimate": plan["call_estimate"]}
    if command == "freeze":
        value = freeze(store, scope, read_json(args.plan))
        path = args.plan.with_name(args.plan.stem + "-frozen.json")
        data = encode(value)
        if path.exists() and path.read_bytes() != data: raise SetupError("frozen plan would be overwritten")
        if not path.exists(): path.write_bytes(data)
        return {"status": "frozen", "plan": str(path)}
    if command in {"baseline", "evolve", "final-test"}:
        plan = read_json(args.plan)
        if digest(config) != plan["config_hash"]: raise SetupError("config differs from frozen plan")
        verify_plan(store, scope, plan)
        runner = runner_for(plan)
        if command == "baseline": return run_baseline(store, scope, plan, runner)
        if command == "evolve": return run_evolution(store, scope, plan, runner, args.learner)
        return final_test(store, scope, plan, runner)
    if command == "inspect": return inspect_run(store, scope, args.run)
    if command in {"evaluate", "resume"}:
        manifest = store.get(scope, "runs", args.run)
        plan = manifest["plan"]
        if plan.get("config_hash") != digest(config): raise SetupError("resume config differs from saved run")
        if manifest["kind"] == "provider-probe":
            if command != "resume": raise SetupError("provider probes have no legal answer to evaluate")
            completed = inspect_run(store, scope, args.run)["summary"]
            if completed is not None: return {"status": "already_complete", "summary": completed}
            from .probes import run_probe
            return run_probe(store, scope, config, plan["approval"], resume_id=args.run)
        if plan["prompts"] != prompts: raise SetupError("prompt drift requires a new run")
        runner = runner_for(plan)
        return resume_run(store, scope, args.run, runner) if command == "resume" else evaluate_run(store, scope, args.run, runner)
    if command == "solve":
        if args.parent_run: store.get(scope, "runs", args.parent_run)
        value = read_json(args.request)
        if set(value) != {"case", "learner", "version"}: raise SetupError("request requires only public case, learner, and explicit version")
        plan = {"mode": config["execution"]["default_mode"], "config": config, "config_hash": digest(config),
                "prompts": prompts, "request_case": value["case"], "lane": value["learner"], "skill_version": value["version"],
                "limits": {"input_chars": 200000, "learner_chars": 12000, "evaluator_chars": 24000, **config.get("limits", {})},
                "max_transport_retries": config["execution"]["max_transport_retries"], "adapter_audit": provider_audit(), "parent_run_id": args.parent_run}
        return solve_request(store, scope, plan, runner_for(plan))
    if command == "authority":
        if op == "import": return {"status": "imported", "versions": import_authority(store, scope, read_json(args.manifest))}
        from legal_reasoning.authority import PinnedAuthority
        return {"status": "valid", "versions": [a.id for a in PinnedAuthority(store).read(scope, [args.version])]}
    if command == "corpus":
        if op == "import": return import_corpus(store, scope, read_json(args.manifest))
        if op == "validate": return load_corpus(store, scope, args.corpus)[0]
        probe = config.get("readiness", {}).get("provider_probe")
        plan = generation_plan(store, scope, config, read_json(args.plan), prompts, provider_audit(read_json(probe) if probe else None), parent_run=args.parent_run)
        if args.dry_run:
            return {"status": "planned", "model_calls": 0, "schedule": plan["schedule"], "defects": plan["defects"]}
        if not args.execute: raise SetupError("corpus generation requires --dry-run or --execute")
        return generate_corpus(store, scope, plan, runner_for(plan))
    if command == "skill":
        if op == "list": return {"skills": store.list(scope, "skills"), "pointers": store.list(scope, "pointers")}
        def selected(version):
            rows = [r for r in store.list(scope, "skills") if (r["id"] == version or r["version"] == version)
                    and r["learner_lane_id"] == args.learner and r["skill_id"] == (args.skill or config["skill_id"])]
            if len(rows) != 1: raise SetupError("version selection must resolve exactly one skill")
            return get_skill(store, scope, rows[0]["id"], args.learner)
        if op == "diff":
            old, new = selected(args.from_version), selected(args.to)
            return {"diff": "".join(difflib.unified_diff(old.core.splitlines(True), new.core.splitlines(True), fromfile=old.id, tofile=new.id)),
                    "adapter_changed": old.adapters != new.adapters}
        return activate(store, scope, selected(args.version), LEARNERS[args.learner], rollback=op == "rollback")
    if command == "wiki": return wiki_check(store, scope, args.learner)
    if command == "feedback":
        return record_feedback(store, scope, args.run, read_json(args.input)) if op == "record" else review_feedback(store, scope, args.event, args.decision)
    if command == "decision":
        return record_decision(store, scope, read_json(args.input)) if op == "record" else {"decisions": impacted_decisions(store, scope, args.dependency)}
    if command == "change": return record_change(store, scope, read_json(args.input))
    if command == "bundle":
        return export_bundle(store, scope, args.output, args.profile) if op == "export" else import_bundle(store, args.manifest, args.workspace or scope.workspace_id)
    raise SetupError("unknown operation")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    json_mode = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    code = 0
    try:
        args = parser().parse_args(argv)
        result = run_command(args)
        if args.require_accepted and not any(g["disposition"] == "accepted_experimental" for g in result.get("gates", [])):
            code = 3
        if result.get("status") == "failed": code = 1
        if result.get("status") == "invalid_setup": code = 2
        if result.get("status") in {"needs_review", "no_answer"}: code = 4
    except KeyboardInterrupt:
        code, result = 130, {"status": "cancelled", "next_action": "inspect the saved attempt before resume"}
    except IncompleteError as exc:
        code, result = 4, {"status": "incomplete", "error": str(exc), "next_action": "inspect saved run; do not repeat uncertain calls"}
    except (ValueError, FileNotFoundError, KeyError) as exc:
        code, result = 2, {"status": "invalid_input_or_preflight", "error": str(exc)}
    except Exception as exc:
        code, result = 1, {"status": "software_error", "error": f"{type(exc).__name__}: {exc}"}
    if json_mode:
        print(json.dumps({**result, "exit_code": code}, ensure_ascii=False, allow_nan=False))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return code
