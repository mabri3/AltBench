"""Freeze, preflight, and run one full-clean Luna branch-prompt iteration."""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
from typing import Any, Mapping

from altbench.jit_branch_map import MAP_VERSION, branch_map_schema, render_branch_map_input

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
TEMPLATE = ROOT / "experiments/jit-luna-four-question-full-clean-context-v1/freeze-manifest-v1.json"
LOOP_RUNNER = ROOT / "experiments/jit-luna-four-question-prompt-accuracy-loop-v1/run_iteration_v1.py"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
LANE = "luna"
REVISION = ROOT / "prompts/jit-branch-map-revision-v19.md"
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


loop = load_module("jit_full_clean_prompt_loop_base", LOOP_RUNNER)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, Any]:
    path = path.resolve()
    text = path.read_text(encoding="utf-8")
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(text),
        "words": len(text.split()),
    }


def iteration_dir(number: int) -> Path:
    return HERE / "iterations" / f"{number:03d}"


loop.HERE = HERE
loop.iteration_dir = iteration_dir


def append_jsonl(path: Path, value: Mapping[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(value), sort_keys=True, ensure_ascii=False) + "\n")


def load_frozen(number: int) -> dict[str, Any]:
    return json.loads((iteration_dir(number) / "freeze-manifest-v1.json").read_text())


def prepare(number: int, map_prompt: Path, parent_iteration: int | None) -> None:
    target = iteration_dir(number)
    if target.exists() or not 1 <= number <= 100:
        raise RuntimeError("invalid or existing iteration")
    if number == 1 and parent_iteration is not None:
        raise RuntimeError("iteration 1 cannot have a parent")
    if number > 1 and (parent_iteration is None or not 1 <= parent_iteration < number):
        raise RuntimeError("later iterations require an earlier prompt-parent iteration")
    template = json.loads(TEMPLATE.read_text())
    frozen = copy.deepcopy(template)
    frozen.update({
        "experiment_id": HERE.name,
        "iteration": number,
        "status": "frozen",
        "frozen_at": "2026-08-22",
        "authorization": "User authorized a branch-map-prompt-only full-clean Luna loop.",
        "parent_iteration": parent_iteration,
        "expected_calls": {"map_successes": 4, "revision_successes": 4, "judge_successes": 4, "total_successes": 12},
        "stop_rule": {"every_legal_accuracy_strictly_greater_than": 95, "maximum_completed_iterations": 100},
        "execution": {"fresh_context_per_logical_call": True, "parallel_waves": [4, 4, 4]},
    })
    frozen["prompts"]["map"] = record(map_prompt)
    frozen["prompts"]["revision"] = record(REVISION)
    if parent_iteration is None:
        frozen["parent_prompt_hashes"] = None
    else:
        parent = load_frozen(parent_iteration)
        frozen["parent_prompt_hashes"] = {
            name: parent["prompts"][name]["sha256"] for name in ("map", "revision")
        }
    stable = [
        *[ROOT / row["path"] for row in frozen["full_clean_sources"]],
        ROOT / frozen["packets"][QUESTIONS[0]]["path"],
        map_prompt.resolve(), REVISION,
        ROOT / frozen["prompts"]["core"]["path"],
        ROOT / frozen["prompts"]["answer_schema"]["path"],
        ROOT / frozen["component"]["path"], LOOP_RUNNER,
        HERE / "run_iteration_v1.py", HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        *[ROOT / frozen["drafts"][qid]["path"] for qid in QUESTIONS],
    ]
    frozen["frozen_artifacts"] = {
        str(path.resolve().relative_to(ROOT)): digest(path) for path in stable
    }
    target.mkdir(parents=True)
    (target / "freeze-manifest-v1.json").write_text(
        json.dumps(frozen, indent=2, ensure_ascii=False) + "\n"
    )
    print(json.dumps({"status": "FROZEN", "iteration": number, "parent_iteration": parent_iteration, "map_prompt": frozen["prompts"]["map"], "revision_prompt": frozen["prompts"]["revision"], "planned_calls": 12}, indent=2))


def check(number: int) -> None:
    target, frozen = iteration_dir(number), load_frozen(number)
    if frozen.get("status") != "frozen" or frozen.get("iteration") != number:
        raise RuntimeError("invalid iteration freeze")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if any((target / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "judge-manifest-sol-v1.jsonl")):
        raise RuntimeError("output already exists")
    if frozen["candidates"][LANE] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate identity changed")
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge identity changed")
    if frozen["prompts"]["revision"]["sha256"] != digest(REVISION):
        raise RuntimeError("revision prompt changed")
    if set(frozen["questions"]) != set(QUESTIONS) or frozen["expected_calls"]["total_successes"] != 12:
        raise RuntimeError("question or call schedule changed")
    if MAP_VERSION != "jit_branch_map.v3":
        raise RuntimeError("component version changed")
    json.dumps(branch_map_schema())
    changed = ["baseline"]
    if number == 1:
        if frozen["prompts"]["map"]["sha256"] != digest(ROOT / "prompts/jit-branch-map-v8.md"):
            raise RuntimeError("iteration 1 is not the map v8 baseline")
    else:
        parent = load_frozen(int(frozen["parent_iteration"]))
        if frozen["prompts"]["revision"]["sha256"] != parent["prompts"]["revision"]["sha256"]:
            raise RuntimeError("only the branch-map prompt may change")
        if frozen["prompts"]["map"]["sha256"] == parent["prompts"]["map"]["sha256"]:
            raise RuntimeError("branch-map prompt did not change")
        current = (ROOT / frozen["prompts"]["map"]["path"]).read_text()
        prior = (ROOT / parent["prompts"]["map"]["path"]).read_text()
        added = "\n".join(line for line in current.splitlines() if line not in prior.splitlines())
        forbidden = ("W1C", "RB-02", "FCRA-AN", "Regulation B", "Regulation V", "FCRA", "1681", "1022", "counteroffer", "overdraft", "Experian")
        if not added.strip() or any(value.casefold() in added.casefold() for value in forbidden):
            raise RuntimeError("prompt change is absent or question-specific")
        changed = ["map"]
    bundle = (ROOT / frozen["packets"][QUESTIONS[0]]["path"]).read_text()
    if len(frozen["full_clean_sources"]) != 13 or len(bundle) != 266237:
        raise RuntimeError("full-clean bundle composition changed")
    anchors = ("30 days after receiving a completed application", "The statement of reasons for adverse action", "counteroffer", "If any person takes any adverse action", "did not make the decision to take the adverse action", "Use of enquiries as a key factor", "materially less favorable", "Adverse action notice.")
    if any(anchor.casefold() not in bundle.casefold() for anchor in anchors):
        raise RuntimeError("material authority anchor absent")
    for qid in QUESTIONS:
        request = loop.base.request_for(frozen, qid)
        if len(request.sources) != 13:
            raise RuntimeError(f"full source set absent: {qid}")
        candidate_text = "\n".join((
            (ROOT / frozen["prompts"]["map"]["path"]).read_text(),
            render_branch_map_input(request),
            (ROOT / frozen["prompts"]["revision"]["path"]).read_text(),
            (ROOT / frozen["drafts"][qid]["path"]).read_text(), bundle,
        ))
        if any(value in candidate_text for value in frozen["required_items"][qid] + frozen["critical_guards"][qid]):
            raise RuntimeError(f"private controls leaked: {qid}")
    print(json.dumps({"status": "PASS", "iteration": number, "changed_prompt": changed, "sources": 13, "bundle_characters": len(bundle), "planned_calls": 12, "parallel_waves": [4, 4, 4], "private_controls_hidden": True}, indent=2))


def candidates(number: int) -> None:
    loop.candidates(number)


def score(number: int) -> None:
    results = loop.parallel([(number, qid) for qid in QUESTIONS], loop.run_judge)
    by_qid = {row["question"]: row for row in results}
    frozen = load_frozen(number)
    analysis = {
        "iteration": number,
        "status": "complete",
        "parent_iteration": frozen["parent_iteration"],
        "prompts": frozen["prompts"],
        "questions": {
            qid: {
                "aggregate": by_qid[qid]["aggregate"],
                "dimensions": {name: float(by_qid[qid]["profile"]["dimensions"][name]["score"]) for name in WEIGHTS},
                "required_items": by_qid[qid]["profile"]["required_items"],
                "critical_guards": by_qid[qid]["profile"]["critical_guards"],
                "material_legal_errors": by_qid[qid]["profile"]["material_legal_errors"],
                "material_omissions": by_qid[qid]["profile"]["material_omissions"],
                "citation_findings": by_qid[qid]["profile"]["citation_findings"],
                "invented_or_changed_facts": by_qid[qid]["profile"]["invented_or_changed_facts"],
                "overall_rationale": by_qid[qid]["profile"]["overall_rationale"],
            } for qid in QUESTIONS
        },
    }
    analysis["all_accuracy_over_95"] = all(
        analysis["questions"][qid]["dimensions"]["legal_accuracy"] > 95
        for qid in QUESTIONS
    )
    (iteration_dir(number) / "analysis-v1.json").write_text(
        json.dumps(analysis, indent=2, ensure_ascii=False) + "\n"
    )
    append_jsonl(HERE / "iteration-summary-v1.jsonl", {
        "iteration": number,
        "parent_iteration": frozen["parent_iteration"],
        "all_accuracy_over_95": analysis["all_accuracy_over_95"],
        "questions": {qid: {"aggregate": analysis["questions"][qid]["aggregate"], **analysis["questions"][qid]["dimensions"]} for qid in QUESTIONS},
        "prompt_hashes": {name: analysis["prompts"][name]["sha256"] for name in ("map", "revision")},
    })
    print("ITERATION_DONE " + json.dumps(analysis, sort_keys=True), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "check", "candidates", "score"))
    parser.add_argument("--iteration", type=int, required=True)
    parser.add_argument("--map-prompt", type=Path)
    parser.add_argument("--parent-iteration", type=int)
    args = parser.parse_args()
    if args.phase == "prepare":
        if args.map_prompt is None:
            raise RuntimeError("map prompt path is required")
        prepare(args.iteration, args.map_prompt, args.parent_iteration)
    else:
        {"check": check, "candidates": candidates, "score": score}[args.phase](args.iteration)


if __name__ == "__main__":
    main()
