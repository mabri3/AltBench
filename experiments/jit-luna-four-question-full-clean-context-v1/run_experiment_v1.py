"""Freeze and run one four-question JIT experiment with full clean authority."""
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
from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/jit-luna-four-question-prompt-accuracy-loop-v1/iterations/005/freeze-manifest-v1.json"
LOOP_RUNNER = ROOT / "experiments/jit-luna-four-question-prompt-accuracy-loop-v1/run_iteration_v1.py"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
LANE = "luna"

REG_B_DIR = ROOT / "experiments/answerable-now-verifier-aids-transfer-v1/sources-v1/clean"
FCRA_DIR = ROOT / "experiments/fcra-wave-1b-question-first-v5/forward-run-v1/clean"
FULL_SOURCES = (
    REG_B_DIR / "1002.2.txt",
    REG_B_DIR / "1002.9.txt",
    REG_B_DIR / "1002.12.txt",
    REG_B_DIR / "appendix-c.txt",
    FCRA_DIR / "usc-15-1681a.txt",
    FCRA_DIR / "usc-15-1681b.txt",
    FCRA_DIR / "usc-15-1681g.txt",
    FCRA_DIR / "usc-15-1681m.txt",
    FCRA_DIR / "ecfr-12-1022-70.txt",
    FCRA_DIR / "ecfr-12-1022-71.txt",
    FCRA_DIR / "ecfr-12-1022-72.txt",
    FCRA_DIR / "ecfr-12-1022-73.txt",
    FCRA_DIR / "ecfr-12-1022-74.txt",
)
BUNDLE = HERE / "full-clean-authority-v1.md"
FREEZE = HERE / "freeze-manifest-v1.json"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


loop = load_module("jit_full_clean_loop_base", LOOP_RUNNER)
loop.HERE = HERE
loop.iteration_dir = lambda _number: HERE
loop.base.HERE = HERE


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def record(path: Path) -> dict[str, Any]:
    path = path.resolve()
    text = path.read_text(encoding="utf-8")
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(text),
        "words": len(text.split()),
    }


def source_metadata(path: Path, index: int) -> dict[str, str]:
    name = path.stem
    if name.startswith("1002") or name == "appendix-c":
        family, authority = "Regulation B", "regulation_and_official_interpretation"
    elif name.startswith("usc-"):
        family, authority = "FCRA", "statute"
    else:
        family, authority = "Regulation V", "regulation"
    return {
        "id": f"FULL{index:02d}",
        "law_family": family,
        "authority_type": authority,
        "citation": f"Complete cleaned source: {name}",
        "locator": str(path.relative_to(ROOT)),
        "text": path.read_text(encoding="utf-8"),
    }


def build_bundle() -> str:
    sections = []
    for path in FULL_SOURCES:
        sections.append(
            f"# COMPLETE CLEANED SOURCE: {path.name}\n"
            f"Repository path: {path.relative_to(ROOT)}\n\n"
            f"{path.read_text(encoding='utf-8').rstrip()}"
        )
    return "\n\n".join(sections).rstrip() + "\n"


def prepare() -> None:
    if not PRIOR.exists() or any(not path.exists() for path in FULL_SOURCES):
        raise RuntimeError("required frozen source is missing")
    existing = json.loads(FREEZE.read_text()) if FREEZE.exists() else {}
    if existing.get("status") == "frozen":
        raise RuntimeError("experiment is already frozen")
    BUNDLE.write_text(build_bundle(), encoding="utf-8")
    prior = json.loads(PRIOR.read_text())
    sources = [source_metadata(path, index) for index, path in enumerate(FULL_SOURCES, 1)]
    resolved = copy.deepcopy(prior["resolved_inputs"])
    for qid in QUESTIONS:
        value = resolved[qid]["value"]
        value["sources"] = sources
        value["source_boundary"] = (
            "Use only the supplied complete cleaned Regulation B, FCRA, and Regulation V "
            "sources. Do not research or apply law outside this bundle."
        )
        resolved[qid]["request_sha256"] = text_digest(
            json.dumps(value, sort_keys=True, ensure_ascii=False)
        )
    prompts = {
        "map": record(ROOT / "prompts/jit-branch-map-v8.md"),
        "revision": record(ROOT / "prompts/jit-branch-map-revision-v19.md"),
        "core": prior["prompts"]["core"],
        "answer_schema": prior["prompts"]["answer_schema"],
    }
    bundle_record = record(BUNDLE)
    frozen = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "frozen_at": "2026-08-22",
        "authorization": "User authorized one four-question Luna JIT run and Sol scoring with full clean context.",
        "candidates": {LANE: prior["candidates"][LANE]},
        "judge": prior["judge"],
        "questions": prior["questions"],
        "packets": {qid: bundle_record for qid in QUESTIONS},
        "full_clean_sources": [record(path) for path in FULL_SOURCES],
        "drafts": prior["drafts"],
        "prompts": prompts,
        "component": prior["component"],
        "resolved_inputs": resolved,
        "required_items": prior["required_items"],
        "critical_guards": prior["critical_guards"],
        "expected_calls": {"map_successes": 4, "revision_successes": 4, "judge_successes": 4, "total_successes": 12},
        "execution": {"fresh_context_per_logical_call": True, "parallel_waves": [4, 4, 4]},
    }
    stable = [
        *FULL_SOURCES, BUNDLE, ROOT / prompts["map"]["path"],
        ROOT / prompts["revision"]["path"], ROOT / prompts["core"]["path"],
        ROOT / prompts["answer_schema"]["path"], ROOT / prior["component"]["path"],
        LOOP_RUNNER, HERE / "run_experiment_v1.py", HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        *[ROOT / prior["drafts"][qid]["path"] for qid in QUESTIONS],
    ]
    frozen["frozen_artifacts"] = {
        str(path.resolve().relative_to(ROOT)): digest(path) for path in stable
    }
    FREEZE.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "FROZEN", "sources": len(FULL_SOURCES), "bundle": bundle_record, "planned_calls": 12}, indent=2))


def load_frozen() -> dict[str, Any]:
    return json.loads(FREEZE.read_text())


def check() -> None:
    frozen = load_frozen()
    if frozen.get("status") != "frozen" or frozen["expected_calls"]["total_successes"] != 12:
        raise RuntimeError("invalid freeze or call schedule")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if frozen["candidates"][LANE] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate identity changed")
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge identity changed")
    if MAP_VERSION != "jit_branch_map.v3":
        raise RuntimeError("component version changed")
    json.dumps(branch_map_schema())
    bundle = BUNDLE.read_text(encoding="utf-8")
    if len(frozen["full_clean_sources"]) != 13 or len(bundle) != frozen["packets"][QUESTIONS[0]]["characters"]:
        raise RuntimeError("full-clean bundle composition changed")
    anchors = (
        "30 days after receiving a completed application",
        "The statement of reasons for adverse action",
        "counteroffer",
        "If any person takes any adverse action",
        "did not make the decision to take the adverse action",
        "Use of enquiries as a key factor",
        "materially less favorable",
        "Adverse action notice.",
    )
    if any(anchor.casefold() not in bundle.casefold() for anchor in anchors):
        raise RuntimeError("material authority anchor absent")
    for qid in QUESTIONS:
        request = loop.base.request_for(frozen, qid)
        if len(request.sources) != 13:
            raise RuntimeError(f"full source set absent: {qid}")
        candidate_text = "\n".join((
            loop.read_record(frozen["prompts"]["map"]),
            render_branch_map_input(request),
            loop.read_record(frozen["prompts"]["revision"]),
            loop.read_record(frozen["drafts"][qid]),
            bundle,
        ))
        if any(value in candidate_text for value in frozen["required_items"][qid] + frozen["critical_guards"][qid]):
            raise RuntimeError(f"private controls leaked: {qid}")
    if any((HERE / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "judge-manifest-sol-v1.jsonl")):
        raise RuntimeError("output path is not clean")
    print(json.dumps({"status": "PASS", "sources": 13, "bundle_characters": len(bundle), "parallel_waves": [4, 4, 4], "private_controls_hidden": True}, indent=2))


def candidates() -> None:
    frozen = load_frozen()
    loop.base.HERE = HERE
    load_playmaker_provider_env()
    maps = loop.parallel([(frozen, LANE, qid) for qid in QUESTIONS], loop.base.run_map)
    by_qid = {row["question"]: row for row in maps}
    if any(row["status"] not in {"compiled", "invalid_map"} for row in maps):
        raise RuntimeError("map wave incomplete")
    revisions = loop.parallel(
        [(frozen, LANE, qid, by_qid[qid]) for qid in QUESTIONS], loop.base.run_revision
    )
    if any(row["status"] != "answered" for row in revisions):
        raise RuntimeError("revision wave incomplete")


def score() -> None:
    loop.score(1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "check", "candidates", "score"))
    args = parser.parse_args()
    {"prepare": prepare, "check": check, "candidates": candidates, "score": score}[args.phase]()


if __name__ == "__main__":
    main()
