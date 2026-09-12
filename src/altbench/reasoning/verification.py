"""One offline lifecycle proof and a nonrecursive full verification wrapper."""
from __future__ import annotations

import copy
import json
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

from legal_reasoning.authority import import_authority
from legal_reasoning.bundles import export_bundle
from legal_reasoning.contracts import IncompleteError, PublicCase, Scope, SetupError
from legal_reasoning.corpus import import_corpus
from legal_reasoning.evolution import final_test, run_baseline, run_evolution, wiki_check
from legal_reasoning.feedback import record_feedback, review_feedback, record_decision, record_change
from legal_reasoning.fixtures import FixtureRunner, authority_manifest, corpus_manifest
from legal_reasoning.operations import resume_run, solve_request
from legal_reasoning.planning import build_plan, freeze, LEARNERS, TEACHER, EVALUATOR, read_config
from legal_reasoning.runs import inspect_run, RecordedRunner
from legal_reasoning.skills import activate, get_skill, seed_from_directory
from legal_reasoning.storage import Store, base, digest, encode, uid
from .adapters import provider_audit


def fixture_setup(root: Path, output: Path):
    config = copy.deepcopy(read_config(root / "config/reasoning-fcra.toml"))
    config["workspace_id"] = "fixture-workspace"
    config["corpus"] = {"profile": "fixture-12", "target_cases": 12, "family_split": [1, 1, 1]}
    config["resolved"] = {"corpus_id": "fixture-corpus"}
    scope = Scope(workspace_id=config["workspace_id"], workflow_id=config["workflow_id"])
    store = Store(output / "store")
    workflow = root / "workflows" / scope.workflow_id
    prompts = {p.stem: p.read_text() for p in (workflow / "prompts").glob("*.md")}
    for lane in LEARNERS:
        seed_from_directory(store, scope, workflow / "skills" / config["skill_id"] / "v1", lane)
    authorities, corpus = authority_manifest(scope), corpus_manifest(scope)
    (output / "authority-fixture.json").write_bytes(encode(authorities))
    (output / "corpus-fixture-private.json").write_bytes(encode(corpus))
    import_authority(store, scope, authorities)
    import_corpus(store, scope, corpus)
    plan = freeze(store, scope, build_plan(store, scope, config, prompts, provider_audit()))
    (output / "frozen-plan.json").write_bytes(encode(plan))
    # A replayable config is saved alongside all fixture artifacts.
    (output / "config.toml").write_text(config_toml(config))
    return store, scope, plan


def config_toml(value: dict) -> str:
    def scalar(v):
        return json.dumps(v, ensure_ascii=False)
    lines = [f"{k} = {scalar(v)}" for k, v in value.items() if not isinstance(v, dict) and k != "learners"]
    for k, v in value.items():
        if isinstance(v, dict):
            lines += [f"\n[{k}]", *[f"{a} = {scalar(b)}" for a, b in v.items()]]
        if k == "learners":
            for row in v:
                lines += ["\n[[learners]]", *[f"{a} = {scalar(b)}" for a, b in row.items()]]
    return "\n".join(lines) + "\n"


def workflow_proof(root: Path, output: Path) -> dict:
    store, scope, plan = fixture_setup(root, output)
    runner = FixtureRunner()
    baseline = run_baseline(store, scope, plan, runner)
    seed = get_skill(store, scope, plan["seed_skills"]["luna-medium"])
    activate(store, scope, seed, LEARNERS["luna-medium"])
    sol = run_evolution(store, scope, plan, runner, "sol-medium")
    luna = run_evolution(store, scope, plan, runner, "luna-medium")
    assert sol["selected_experimental_incumbent"] == plan["seed_skills"]["sol-medium"]
    assert [g["disposition"] for g in luna["gates"]] == ["accepted_experimental", "rejected", "rejected"]
    assert all(g["observed_leader"] == "candidate" for g in luna["gates"])
    selected = get_skill(store, scope, luna["selected_experimental_incumbent"])
    activate(store, scope, selected, LEARNERS["luna-medium"])
    activate(store, scope, seed, LEARNERS["luna-medium"], rollback=True)
    assert store.pointer(scope, f"selected-{seed.skill_id}-luna-medium")["skill_id"] == seed.id
    activate(store, scope, selected, LEARNERS["luna-medium"])
    assert wiki_check(store, scope, "luna-medium")["patterns"] == 3
    final = final_test(store, scope, plan, runner)
    assert final["evolved_alias_of_seed"]["sol-medium"] and final["profiles"]["sol-medium"]["primary_delta"] == 0
    try:
        final_test(store, scope, plan, runner)
    except SetupError:
        pass
    else:
        raise AssertionError("private test reuse was accepted")
    try:
        run_evolution(store, scope, plan, runner, "luna-medium")
    except SetupError:
        pass
    else:
        raise AssertionError("selection continued after private test exposure")
    new_plan = build_plan(store, scope, plan["config"], plan["prompts"], provider_audit())
    assert any("exposed" in defect for defect in new_plan["defects"])
    try:
        freeze(store, scope, plan)
    except SetupError:
        pass
    else:
        raise AssertionError("an old plan was refrozen after its private test was exposed")
    fresh = PublicCase(**base(scope, "fresh"), matter_id="fresh", as_of="2026-09-12", question="FICTIONAL fresh token decision",
                       facts=["Token is blue.", "Waiver is absent."], source_versions=["fiction-v1"])
    adhoc = {**plan, "request_case": fresh.model_dump(), "lane": "luna-medium", "skill_version": selected.id}
    answer = solve_request(store, scope, adhoc, runner)
    feedback = record_feedback(store, scope, answer["id"], {"answer_id": answer["answer_id"], "type": "fact_correction",
        "correction": "Fixture waiver changed.", "author": "fixture operator", "review_status": "not_legal_review",
        "permission_scope": "this fictional workspace only", "matter_id": "fresh"})
    eligibility = review_feedback(store, scope, feedback["id"], "eligible")
    decision = record_decision(store, scope, {"id": "fiction-decision", "matter_id": "fresh", "recommendation": "Fixture recommendation",
        "product": "fiction", "facts": fresh.facts, "assumptions": [], "dependencies": ["authority-version:fiction-v1", "fact:waiver", "skill-version:" + selected.id],
        "approval_status": "not_approved", "approval_actor": None, "review_date": None, "supersedes": None})
    for index, dep in enumerate(("authority-version:fiction-v1", "fact:waiver")):
        change = record_change(store, scope, {"id": f"change{index}", "dependency": dep, "description": "Fixture change", "evidence": "Invented event"})
        assert change["affected_decisions"] == [decision["id"]]
    bundle = export_bundle(store, scope, output / "runtime-bundle")
    serialized = "".join(p.read_text() for p in (output / "runtime-bundle").rglob("*.json"))
    assert "PRIVATE_EXPECTED_" not in serialized and "hypothesized_cause" not in serialized and "Fixture waiver changed" not in serialized
    for request in runner.requests:
        serialized = encode(request).decode()
        if request.role in {"learner", "maintainer", "proposer"}:
            assert "PRIVATE_EXPECTED_" not in serialized and "PRIVATE_DECISIVE_" not in serialized
        if request.role in {"maintainer", "proposer"}:
            assert "family-1-c" not in serialized and "family-2-c" not in serialized
        assert not request.tools and not request.fallback and not request.automatic_repairs
    # A distinct workspace avoids final exposure and proves conservative resume.
    resume_dir = output / "resume-proof"; resume_dir.mkdir()
    other_store, other_scope, other_plan = fixture_setup(root, resume_dir)
    # A ceiling cannot be raised on resume. Inject a stop between completed
    # calls at the orchestration boundary, leaving no ambiguous provider attempt.
    original_run = RecordedRunner.run
    stopped = {"calls": 0}
    def stop_between(self, req):
        if stopped["calls"] == 1:
            raise KeyboardInterrupt()
        result = original_run(self, req); stopped["calls"] += 1; return result
    with patch.object(RecordedRunner, "run", stop_between):
        try: run_baseline(other_store, other_scope, other_plan, FixtureRunner())
        except KeyboardInterrupt: pass
    partial = other_store.list(other_scope, "runs")[-1]
    before = inspect_run(other_store, other_scope, partial["id"])
    assert before["counts"]["complete"] == 1
    after_runner = FixtureRunner()
    resumed = resume_run(other_store, other_scope, partial["id"], after_runner)
    assert resumed["status"] == "complete" and len(after_runner.requests) == len(before["cells"]) - 1
    assert runner.external_calls == after_runner.external_calls == 0
    return {"status": "passed", "fixture": True, "baseline": baseline["id"], "sol": sol["id"], "luna": luna["id"],
            "workflow_id": scope.workflow_id,
            "simulated_roles": {"teacher": TEACHER.model_dump(), "learners": {k: v.model_dump() for k, v in LEARNERS.items()},
                                "evaluator": EVALUATOR.model_dump()},
            "fixture_dispositions": {"sol-medium": [g["disposition"] for g in sol["gates"]],
                                     "luna-medium": [g["disposition"] for g in luna["gates"]]},
            "final": final["id"], "solve": answer["id"], "resume": resumed["id"], "bundle": bundle,
            "checks": ["source/corpus import", "sources and seed baseline", "training pattern and diff", "acceptance and harmful rejection",
                       "explicit activation and rollback", "private final consumption and seed alias", "selected solve", "feedback eligibility",
                       "source and fact dependency flags", "runtime export omissions", "role payload isolation", "resume skips completed call"],
            "external_calls": 0, "server_launches": 0, "browser_launches": 0,
            "simulated_requests": len(runner.requests) + len(after_runner.requests), "legal_quality_result": False}


def run_check(output: Path, name: str, command: list[str], *, cwd: Path, env=None) -> dict:
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, env=env, check=False)
    (output / (name + "-stdout.txt")).write_text(result.stdout)
    (output / (name + "-stderr.txt")).write_text(result.stderr)
    return {"name": name, "command": command, "status": "passed" if result.returncode == 0 else "failed",
            "returncode": result.returncode, "stdout": str(output / (name + "-stdout.txt")), "stderr": str(output / (name + "-stderr.txt"))}


def portability(root, output, bundle):
    checks = []
    wheels = output / "wheels"
    checks.append(run_check(output, "wheel-build", ["uv", "build", str(root / "packages/legal-reasoning"), "--wheel", "--out-dir", str(wheels), "--offline"], cwd=root))
    if checks[-1]["returncode"]: return checks
    envdir = output / "standalone-env"
    checks.append(run_check(output, "standalone-env", ["uv", "venv", str(envdir), "--python", sys.executable, "--offline"], cwd=output))
    if checks[-1]["returncode"]: return checks
    python = envdir / "bin/python"
    checks.append(run_check(output, "wheel-install", ["uv", "pip", "install", "--python", str(python), "--offline", str(next(wheels.glob("*.whl")))], cwd=output))
    if checks[-1]["returncode"]: return checks
    clean_env = {k: v for k, v in os.environ.items() if k not in {"PYTHONPATH", "VIRTUAL_ENV"}}
    checks.append(run_check(output, "standalone-host", [str(python), str(root / "packages/legal-reasoning/examples/standalone_host.py"),
        "--manifest", bundle["manifest"], "--store", str(output / "standalone-store")], cwd=output, env=clean_env))
    return checks


def verify(root: Path, *, suite: str) -> dict:
    identity = uid("check")
    output = root / ".altbench/reasoning-checks" / identity
    output.mkdir(parents=True)
    checks = []
    print("Run the fixture lifecycle. All model responses are invented fixtures.", file=sys.stderr)
    try:
        with patch("socket.socket.connect", side_effect=AssertionError("external socket call forbidden")), \
             patch("webbrowser.open", side_effect=AssertionError("browser launch forbidden")), \
             patch("altbench.cli._wait_for_port", side_effect=AssertionError("server launch forbidden")):
            result = workflow_proof(root, output)
        checks.append({"name": "workflow", "status": "passed", "result": result})
        print("Verify the installed wheel in an independent fixture host.", file=sys.stderr)
        checks.extend(portability(root, output, result["bundle"]))
    except Exception as exc:
        import traceback
        (output / "workflow-error.txt").write_text(traceback.format_exc())
        checks.append({"name": "workflow", "status": "failed", "error": f"{type(exc).__name__}: {exc}"})
    if suite == "full":
        print("Run repository pytest and the web production build. No browser is needed.", file=sys.stderr)
        checks.append(run_check(output, "pytest", ["uv", "run", "pytest", "-q"], cwd=root))
        from altbench.cli import _npm_command
        checks.append(run_check(output, "web-build", [*_npm_command(), "--prefix", "web", "run", "build"], cwd=root))
    summary = {"run_id": identity, "status": "passed" if all(c["status"] == "passed" for c in checks) else "failed",
               "suite": suite, "fixture": True, "checks": checks, "artifact_path": str(output),
               "summary": str(output / "summary.md"), "external_model_calls": 0,
               "live_probe": "not_probed", "legal_corpus": "not_generated_or_reviewed", "legal_quality_result": False}
    (output / "summary.json").write_bytes(encode(summary))
    (output / "summary.md").write_text("# Local legal skill verification\n\nStatus: " + summary["status"] + "\n\n"
        + "Fixtures prove software behavior only. No live legal result or lawyer review is claimed.\n\n"
        + "\n".join(f"- {c['name']}: {c['status']}" for c in checks) + "\n\n```json\n" + encode(summary).decode() + "```\n")
    return summary
