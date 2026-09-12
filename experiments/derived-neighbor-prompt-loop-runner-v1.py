#!/usr/bin/env python3
"""Run one source-bounded derived-neighbor prompt loop from a seed config.

This is an experiment helper, not product routing. Each invocation owns one
new experiment directory and uses fresh candidate and judge calls.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from typing import Any, Mapping

from altbench.providers import load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/jit-v24-clean-new-questions-luna-v1/run_experiment_v1.py"
TEMPLATE_ROOT = ROOT / "experiments/cx17-derived-neighbor-prompt-loop-v1/input"
GENERATOR_TEMPLATE_ROOT = ROOT / "experiments/derived-neighbor-prompt-loop-templates-v1"
CANDIDATE = {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
GENERATOR = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"}
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}
LOCK = threading.Lock()


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


base = load_module("derived_neighbor_base", BASE_PATH)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dict(value), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def append_jsonl(path: Path, value: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with LOCK:
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(dict(value), sort_keys=True, ensure_ascii=False) + "\n")


def record(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path), "characters": len(text), "words": len(text.split())}


def parallel(calls: list[tuple[Any, ...]], function: Any, workers: int) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(function, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


class Loop:
    def __init__(self, target: Path):
        self.target = target
        self.config_path = target / "input/seed-config-v1.json"
        self.config = read_json(self.config_path)
        self.seed_id = self.config["seed_id"]
        self.prefix = self.seed_id.replace("-", "")
        self.derived = tuple(f"{self.prefix}-N{number}" for number in range(1, 6))
        self.adaptive = (self.seed_id, *self.derived[:3])
        self.holdout = self.derived[3:]
        self.root_freeze = target / "loop-freeze-manifest-v1.json"
        self.summary = target / "iteration-summary-v1.jsonl"

    def seed_question(self) -> dict[str, Any]:
        return self.configured("seed_question")

    def seed_controls(self) -> dict[str, Any]:
        return self.configured("seed_controls")

    def seed_sources(self) -> list[dict[str, Any]]:
        return self.configured("map_sources")

    def packet_path(self) -> Path:
        return ROOT / self.configured("packet")["path"]

    def seed_draft(self) -> dict[str, Any]:
        return self.configured("seed_draft")

    def prompts(self) -> dict[str, Any]:
        return self.configured("prompts")

    def component(self) -> dict[str, Any]:
        return self.configured("component")

    def configured(self, name: str) -> Any:
        if name in self.config:
            return self.config[name]
        source = self.config[f"{name}_source"]
        value: Any = read_json(ROOT / source["path"])
        for key in source["keys"]:
            value = value[key]
        return value

    def authority_units(self) -> list[dict[str, Any]]:
        if "authority_units" in self.config:
            return self.config["authority_units"]
        map_config = self.config["authority_map"]
        source = ROOT / map_config["path"]
        value = read_json(source)
        units = value.get("units", value)
        if "ids" in map_config:
            wanted = set(map_config["ids"])
            selected = [row for row in units if row["id"] in wanted]
        else:
            prefixes = map_config.get("id_prefixes") or [map_config["id_prefix"]]
            selected = [row for row in units if any(row["id"].startswith(prefix) for prefix in prefixes)]
            wanted = {row["id"] for row in selected}
        if {row["id"] for row in selected} != wanted:
            missing = sorted(wanted - {row["id"] for row in selected})
            raise RuntimeError(f"authority-map IDs are missing: {missing}")
        return selected

    def iteration_dir(self, number: int) -> Path:
        return self.target / "iterations" / f"{number:03d}"

    def question_block(self, question: Mapping[str, Any]) -> str:
        facts = "\n".join(f"- {fact}" for fact in question["fixed_facts"])
        return f"QUESTION\n{question['matter']}\n\nFIXED FACTS\n{facts}\n\nDECISION REQUESTED\n{question['decision_requested']}"

    def bootstrap(self) -> None:
        if self.config.get("status") != "ready":
            raise RuntimeError("seed config is not ready")
        for name in (
            "question-generator-prompt-v1.md",
            "question-generator-schema-v1.json",
            "reference-builder-prompt-v1.md",
            "reference-builder-schema-v1.json",
        ):
            source_root = GENERATOR_TEMPLATE_ROOT if name.endswith(".md") else TEMPLATE_ROOT
            source, destination = source_root / name, self.target / "input" / name
            if not destination.exists():
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, destination)
        schema = self.target / "input/question-generator-schema-v1.json"
        value = read_json(schema)
        value["properties"]["questions"]["items"]["properties"]["id"]["enum"] = list(self.derived)
        write_json(schema, value)
        required = [self.packet_path(), *(ROOT / row["path"] for row in self.seed_sources())]
        if not all(path.exists() for path in required):
            raise RuntimeError("seed packet or source is absent")
        print(json.dumps({"status": "BOOTSTRAPPED", "seed": self.seed_id, "derived_ids": self.derived}, indent=2))

    def corpus_freeze(self) -> None:
        target = self.target / "corpus-build-freeze-v5.json"
        if target.exists():
            raise RuntimeError("corpus is already frozen")
        paths = [
            self.config_path,
            self.target / "origin-v1.md",
            self.target / "test-protocol-v1.md",
            self.target / "input/question-generator-prompt-v1.md",
            self.target / "input/question-generator-schema-v1.json",
            self.target / "input/reference-builder-prompt-v1.md",
            self.target / "input/reference-builder-schema-v1.json",
            Path(__file__),
            self.packet_path(),
            *((ROOT / self.config["authority_map"]["path"],) if "authority_map" in self.config else ()),
            *(ROOT / row["path"] for row in self.seed_sources()),
        ]
        paths.extend(
            ROOT / value["path"]
            for key, value in self.config.items()
            if key.endswith("_source") and isinstance(value, dict) and "path" in value
        )
        value = {
            "schema_version": 1,
            "status": "frozen",
            "seed_question_id": self.seed_id,
            "seed_review_status": self.config["seed_review_status"],
            "reasoning_pattern": self.config["reasoning_pattern"],
            "question_generator": GENERATOR,
            "reference_builder": GENERATOR,
            "expected_question_ids": list(self.derived),
            "expected_splits": {self.derived[0]: "train", self.derived[1]: "train", self.derived[2]: "negative_control", self.derived[3]: "holdout", self.derived[4]: "holdout"},
            "expected_calls": {"question_generator": 1, "reference_builder": 5, "total": 6},
            "seed_question": self.seed_question(),
            "seed_controls": self.seed_controls(),
            "authority_unit_ids": [row["id"] for row in self.authority_units()],
            "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
        }
        write_json(target, value)

    def check_corpus(self) -> dict[str, Any]:
        frozen = read_json(self.target / "corpus-build-freeze-v5.json")
        checks = [{"name": f"hash:{path}", "passed": digest(ROOT / path) == expected} for path, expected in frozen["frozen_artifacts"].items()]
        checks.extend([
            {"name": "derived_split", "passed": frozen["expected_question_ids"] == list(self.derived)},
            {"name": "source_units", "passed": bool(frozen["authority_unit_ids"])},
            {"name": "review_limit", "passed": "lawyer" in frozen["seed_review_status"].casefold()},
        ])
        result = {"status": "pass" if all(row["passed"] for row in checks) else "fail", "checks": checks}
        write_json(self.target / "validation/corpus-build-preflight-v1.json", result)
        if result["status"] != "pass":
            raise RuntimeError("corpus preflight failed")
        return frozen

    def codex_call(self, cell: str, prompt: str, schema: Path, root: Path) -> dict[str, Any]:
        log = self.target / "corpus-build-calls-v1.jsonl"
        for attempt in range(1, 4):
            artifact = root / f"attempt-{attempt}"
            artifact.mkdir(parents=True, exist_ok=False)
            output = artifact / "output.json"
            (artifact / "input.txt").write_text(prompt, encoding="utf-8")
            command = ["codex", "exec", "--model", GENERATOR["model"], "-c", f'model_reasoning_effort="{GENERATOR["effort"]}"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema.resolve()), "--output-last-message", str(output.resolve()), "-"]
            began = time.monotonic()
            with tempfile.TemporaryDirectory(prefix="altbench-derived-neighbor-") as temporary:
                completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
            (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
            (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
            row = {"cell_key": cell, "attempt": attempt, "returncode": completed.returncode, "prompt_sha256": text_digest(prompt), "latency_ms": round((time.monotonic() - began) * 1000, 3), **GENERATOR, "artifact_dir": str(artifact.relative_to(ROOT))}
            if completed.returncode == 0 and output.exists() and output.read_text(encoding="utf-8").strip():
                row.update({"status": "complete", "output_sha256": digest(output)})
                append_jsonl(log, row)
                return {"row": row, "value": read_json(output)}
            row.update({"status": "error", "error": completed.stderr[-1600:]})
            append_jsonl(log, row)
            if attempt < 3 and any(token in completed.stderr.casefold() for token in ("timeout", "429", "502", "503", "504", "unavailable", "rate limit")):
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"{cell} failed: {completed.stderr[-800:]}")
        raise AssertionError("unreachable")

    def generate(self) -> None:
        frozen = self.check_corpus()
        prompt = "\n\n".join([
            (self.target / "input/question-generator-prompt-v1.md").read_text(encoding="utf-8").strip(),
            "FROZEN QUESTION ID AND SPLIT SCHEDULE\n" + json.dumps(frozen["expected_splits"], indent=2),
            "FROZEN SEED QUESTION\n" + json.dumps(self.seed_question(), indent=2, ensure_ascii=False),
            "PRIVATE SEED CONTROLS\n" + json.dumps(self.seed_controls(), indent=2, ensure_ascii=False),
            "ALLOWED AUTHORITY UNITS\n" + json.dumps(self.authority_units(), indent=2, ensure_ascii=False),
            "COMPLETE CANDIDATE-VISIBLE SOURCE PACKET\n" + self.packet_path().read_text(encoding="utf-8"),
        ])
        result = self.codex_call("question_generator", prompt, self.target / "input/question-generator-schema-v1.json", self.target / "corpus-build/question-generator")
        rows = result["value"]["questions"]
        expected_splits = frozen["expected_splits"]
        if [row["id"] for row in rows] != list(self.derived) or {row["id"]: row["split"] for row in rows} != expected_splits:
            raise RuntimeError("generator changed frozen IDs or split")
        allowed = set(frozen["authority_unit_ids"])
        if any(not set(row["authority_ids"]).issubset(allowed) for row in rows):
            raise RuntimeError("generator selected authority outside the seed packet")
        public = {"schema_version": 1, "seed_question_id": self.seed_id, "questions": [{key: row[key] for key in ("id", "question", "facts", "assumptions", "decision_requested")} for row in rows]}
        private = {"schema_version": 1, "status": "draft", "seed_question_id": self.seed_id, "reasoning_pattern": frozen["reasoning_pattern"], "generator": {**GENERATOR, "prompt_sha256": result["row"]["prompt_sha256"], "output_sha256": result["row"]["output_sha256"]}, "questions": [{key: row[key] for key in ("id", "split", "relationship", "preserved_features", "changed_facts", "authority_ids", "review_status")} for row in rows]}
        write_json(self.target / "input/questions.json", public)
        write_json(self.target / "private/derivation-manifest.json", private)
        subprocess.run(["uv", "run", "python", str(ROOT / ".agents/skills/build-neighbor-question-set/scripts/validate_neighbor_set.py"), "--questions", str(self.target / "input/questions.json"), "--derivations", str(self.target / "private/derivation-manifest.json")], cwd=ROOT, check=True)

    def reference_prompt(self, question: dict[str, Any], derivation: dict[str, Any]) -> str:
        return "\n\n".join([
            (self.target / "input/reference-builder-prompt-v1.md").read_text(encoding="utf-8").strip(),
            "DERIVED QUESTION\n" + json.dumps(question, indent=2, ensure_ascii=False),
            "PRIVATE DERIVATION RECORD\n" + json.dumps(derivation, indent=2, ensure_ascii=False),
            "ALLOWED AUTHORITY UNITS\n" + json.dumps(self.authority_units(), indent=2, ensure_ascii=False),
            "COMPLETE CANDIDATE-VISIBLE SOURCE PACKET\n" + self.packet_path().read_text(encoding="utf-8"),
            "SEED CONTROL SHAPE EXAMPLE\n" + json.dumps(self.seed_controls(), indent=2, ensure_ascii=False),
        ])

    def references(self) -> None:
        self.check_corpus()
        questions = read_json(self.target / "input/questions.json")["questions"]
        derivations = {row["id"]: row for row in read_json(self.target / "private/derivation-manifest.json")["questions"]}
        def one(question: dict[str, Any]) -> None:
            qid = question["id"]
            result = self.codex_call(f"reference_builder:{qid}", self.reference_prompt(question, derivations[qid]), self.target / "input/reference-builder-schema-v1.json", self.target / "corpus-build/reference-builder" / qid)
            value = result["value"]
            if value["question_id"] != qid or value["review_status"] != "experimental_coverage_only":
                raise RuntimeError(f"reference identity or review state changed: {qid}")
            write_json(self.target / "private/reference-records" / f"{qid}.json", {**value, "generation": result["row"]})
        parallel([(question,) for question in questions], one, 5)

    def validate(self) -> None:
        frozen = self.check_corpus()
        subprocess.run(["uv", "run", "python", str(ROOT / ".agents/skills/build-neighbor-question-set/scripts/validate_neighbor_set.py"), "--questions", str(self.target / "input/questions.json"), "--derivations", str(self.target / "private/derivation-manifest.json")], cwd=ROOT, check=True)
        allowed = set(frozen["authority_unit_ids"])
        checks, lines = [], [f"# {self.seed_id} Derived-Neighbor Prompt Loop — Source Coverage", "", "Status: **experimental coverage-only pass**", "", "| Matter | Control | Authority units | Complete? |", "|---|---|---|---|"]
        for qid in self.derived:
            value = read_json(self.target / "private/reference-records" / f"{qid}.json")
            controls = [*value["items"], *value["guards"]]
            ids = [row["id"] for row in controls]
            coverage_ids = [row["control_id"] for row in value["source_coverage"]]
            resolved = all(set(row["authority_ids"]).issubset(allowed) for row in [*controls, *value["source_coverage"]])
            complete = set(ids) == set(coverage_ids)
            checks.append({"question_id": qid, "identity": value["question_id"] == qid, "unique_controls": len(ids) == len(set(ids)), "authority_ids_resolve": resolved, "coverage_complete": complete, "reference_nonempty": bool(value["reference_answer"].strip()), "review_status": value["review_status"]})
            for row in controls:
                lines.append(f"| {qid} | {row['id']} | {', '.join(row['authority_ids'])} | yes |")
        passed = all(row["identity"] and row["unique_controls"] and row["authority_ids_resolve"] and row["coverage_complete"] and row["reference_nonempty"] and row["review_status"] == "experimental_coverage_only" for row in checks)
        result = {"status": "pass" if passed else "fail", "questions": checks, "claim_boundary": "process probe only; no derived Opus or lawyer review"}
        write_json(self.target / "validation/derived-coverage-check-v1.json", result)
        (self.target / "source-coverage-v1.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        if not passed:
            raise RuntimeError("derived coverage validation failed")
        manifest = read_json(self.target / "private/derivation-manifest.json")
        manifest["status"] = "frozen"
        write_json(self.target / "private/derivation-manifest.json", manifest)

    def questions(self) -> dict[str, dict[str, Any]]:
        result = {self.seed_id: self.seed_question()}
        for row in read_json(self.target / "input/questions.json")["questions"]:
            result[row["id"]] = {"id": row["id"], "title": row["id"], "matter": row["question"], "fixed_facts": [*row["facts"], *(f"Assumption: {item}" for item in row.get("assumptions", []))], "decision_requested": row["decision_requested"], "readiness": "Answerable now", "exposure": "Generated process probe"}
        return result

    def draft_freeze(self) -> dict[str, Any]:
        path = self.target / "draft-build-freeze-v1.json"
        if not path.exists():
            items = [self.config_path, self.target / "input/questions.json", self.target / "private/derivation-manifest.json", self.target / "validation/derived-coverage-check-v1.json", ROOT / self.prompts()["core"]["path"], ROOT / self.prompts()["draft"]["path"], ROOT / self.prompts()["answer_schema"]["path"], Path(__file__)]
            write_json(path, {"schema_version": 1, "status": "frozen", "candidate": CANDIDATE, "question_ids": list(self.derived), "expected_calls": 5, "prompts": {name: self.prompts()[name] for name in ("core", "draft", "answer_schema")}, "frozen_artifacts": {str(item.relative_to(ROOT)): digest(item) for item in items}})
        value = read_json(path)
        for relative, expected in value["frozen_artifacts"].items():
            if digest(ROOT / relative) != expected:
                raise RuntimeError(f"draft freeze changed: {relative}")
        return value

    def drafts(self) -> None:
        frozen = self.draft_freeze()
        target = self.target / "draft-build"
        target.mkdir(parents=True, exist_ok=True)
        base.HERE = target
        minimal = {"candidate": CANDIDATE, "prompts": frozen["prompts"], "input_limit_characters": 1_048_576}
        questions = self.questions()
        def one(qid: str) -> dict[str, Any]:
            core, prompt = base.read_record(frozen["prompts"]["core"]), base.read_record(frozen["prompts"]["draft"])
            user = f"{prompt.rstrip()}\n\n{self.question_block(questions[qid])}\n\nReturn the complete draft in `answer`."
            return base.call_answer(minimal, qid, "draft", [{"role": "system", "content": core.rstrip()}, {"role": "user", "content": user}])
        load_playmaker_provider_env()
        rows = parallel([(qid,) for qid in self.derived], one, 5)
        if any(row["status"] != "answered" for row in rows):
            raise RuntimeError("derived drafts incomplete")
        by_id = {row["question"]: row for row in rows}
        write_json(self.target / "draft-manifest-v1.json", {"schema_version": 1, "status": "complete", "candidate": CANDIDATE, "expected_calls": 5, "completed_calls": 5, "drafts": {qid: {**by_id[qid], "answer": record(ROOT / by_id[qid]["artifact_dir"] / "answer.md")} for qid in self.derived}})

    def normalized(self) -> dict[str, Any]:
        drafts = {self.seed_id: self.seed_draft()}
        items, guards, references = {self.seed_id: self.seed_controls()["items"]}, {self.seed_id: self.seed_controls()["guards"]}, {self.seed_id: None}
        manifest = read_json(self.target / "draft-manifest-v1.json")
        for qid in self.derived:
            drafts[qid] = manifest["drafts"][qid]
            ref = self.target / "private/reference-records" / f"{qid}.json"
            value = read_json(ref)
            items[qid], guards[qid], references[qid] = value["items"], value["guards"], record(ref)
        return {"questions": self.questions(), "map_sources": {qid: self.seed_sources() for qid in (*self.adaptive, *self.holdout)}, "packets": {qid: self.configured("packet") for qid in (*self.adaptive, *self.holdout)}, "drafts": drafts, "required_items": items, "critical_guards": guards, "reference_answers": references, "required_item_ids": {qid: [row["id"] for row in rows] for qid, rows in items.items()}, "critical_guard_ids": {qid: [row["id"] for row in rows] for qid, rows in guards.items()}}

    def freeze(self) -> None:
        if self.root_freeze.exists():
            raise RuntimeError("loop already frozen")
        if read_json(self.target / "validation/derived-coverage-check-v1.json")["status"] != "pass":
            raise RuntimeError("coverage did not pass")
        data = self.normalized()
        map_prompt, revision_prompt = ROOT / "prompts/jit-branch-map-v36.md", ROOT / "prompts/jit-branch-map-revision-v24.md"
        paths = [self.config_path, self.target / "origin-v1.md", self.target / "test-protocol-v1.md", self.target / "source-coverage-v1.md", self.target / "validation/derived-coverage-check-v1.json", self.target / "draft-manifest-v1.json", Path(__file__), map_prompt, revision_prompt, ROOT / self.prompts()["core"]["path"], ROOT / self.prompts()["answer_schema"]["path"], ROOT / self.prompts()["judge_rubric"]["path"], ROOT / self.component()["path"], self.packet_path(), *(ROOT / row["path"] for row in self.seed_sources())]
        for qid in self.derived:
            paths.append(self.target / "private/reference-records" / f"{qid}.json")
        for draft in data["drafts"].values():
            paths.append(ROOT / draft["artifact_dir"] / "answer.md")
        write_json(self.root_freeze, {"schema_version": 1, "experiment_id": self.target.name, "status": "frozen", "authorization": "User authorized the sequential derived-neighbor prompt loop.", "history": {"required": False, "used": True, "path": "experiments/jit-v24-v19-eight-question-luna-accuracy-loop-v1/iteration-summary-v1.jsonl"}, "question_generator": GENERATOR, "reference_builder": GENERATOR, "candidate": CANDIDATE, "judge": JUDGE, "questions": [*self.adaptive, *self.holdout], "adaptive_questions": list(self.adaptive), "holdout_questions": list(self.holdout), "derived_review_status": "experimental_coverage_only", "prompts": {"map": record(map_prompt), "revision": record(revision_prompt), "core": self.prompts()["core"], "answer_schema": self.prompts()["answer_schema"], "judge_rubric": self.prompts()["judge_rubric"]}, "component": self.component(), "stop_rule": {"primary": {"measure": "legal_accuracy", "operator": ">=", "value": 95, "quantifier": "every_adaptive_question"}, "additional_constraints": ["zero_material_legal_errors", "all_critical_guards_pass"], "consecutive_passing_iterations": 3, "maximum_completed_iterations": 100, "holdout_rule": "each held-out question passes the same per-answer constraints once; failure does not reopen adaptive training"}, "expected_calls": {"per_adaptive_iteration": 12, "heldout_after_success": 6, "maximum_adaptive": 1200}, "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in sorted(set(paths))}})

    def root(self) -> dict[str, Any]:
        value = read_json(self.root_freeze)
        if value["status"] != "frozen":
            raise RuntimeError("loop not frozen")
        for relative, expected in value["frozen_artifacts"].items():
            if digest(ROOT / relative) != expected:
                raise RuntimeError(f"loop freeze changed: {relative}")
        return value

    def prepare(self, number: int, map_prompt: Path, parent: int | None) -> None:
        root, target = self.root(), self.iteration_dir(number)
        if target.exists() or not 1 <= number <= root["stop_rule"]["maximum_completed_iterations"]:
            raise RuntimeError("invalid or existing iteration")
        if (number == 1) != (parent is None):
            raise RuntimeError("invalid parent")
        data = self.normalized()
        frozen = {"schema_version": 1, "experiment_id": self.target.name, "iteration": number, "status": "frozen", "parent_iteration": parent, "question_ids": list(self.adaptive), **data, "prompts": {"map": record(map_prompt), "revision": root["prompts"]["revision"], "core": root["prompts"]["core"], "answer_schema": root["prompts"]["answer_schema"], "judge_rubric": root["prompts"]["judge_rubric"]}, "candidate": CANDIDATE, "judge": JUDGE, "component": root["component"], "input_limit_characters": 1_048_576, "expected_calls": {"map": 4, "revision": 4, "judge": 4, "total": 12}, "stop_rule": root["stop_rule"]}
        frozen["parent_prompt_hashes"] = None if parent is None else {name: read_json(self.iteration_dir(parent) / "freeze-manifest-v1.json")["prompts"][name]["sha256"] for name in ("map", "revision")}
        write_json(target / "freeze-manifest-v1.json", frozen)

    def prior(self) -> list[dict[str, Any]]:
        return [json.loads(line) for line in self.summary.read_text(encoding="utf-8").splitlines() if line.strip()] if self.summary.exists() else []

    def check_iteration(self, number: int) -> dict[str, Any]:
        frozen = read_json(self.iteration_dir(number) / "freeze-manifest-v1.json")
        checks = [
            {"name": "candidate", "passed": frozen["candidate"] == CANDIDATE},
            {"name": "judge", "passed": frozen["judge"] == JUDGE},
            {"name": "schedule", "passed": frozen["question_ids"] == list(self.adaptive)},
            {"name": "calls", "passed": frozen["expected_calls"]["total"] == 12},
            {"name": "coverage", "passed": read_json(self.target / "validation/derived-coverage-check-v1.json")["status"] == "pass"},
            {"name": "prompts", "passed": all(digest(ROOT / frozen["prompts"][name]["path"]) == frozen["prompts"][name]["sha256"] for name in ("map", "revision"))},
            {"name": "drafts", "passed": all((ROOT / frozen["drafts"][qid]["artifact_dir"] / "answer.md").exists() for qid in self.adaptive)},
        ]
        packet = self.packet_path().read_text(encoding="utf-8")
        private_ids = [row["id"] for qid in self.adaptive for row in [*frozen["required_items"][qid], *frozen["critical_guards"][qid]]]
        checks.append({"name": "private_leakage", "passed": not any(value in packet for value in private_ids)})
        if number > 1:
            parent = next(row for row in self.prior() if row["iteration"] == frozen["parent_iteration"])
            changed = [name for name in ("map", "revision") if frozen["prompts"][name]["sha256"] != frozen["parent_prompt_hashes"][name]]
            checks.append({"name": "one_change_or_repeat", "passed": len(changed) == 1 or (not changed and parent["iteration_passed_constraints"]), "detail": changed})
        result = {"status": "pass" if all(row["passed"] for row in checks) else "fail", "checks": checks}
        write_json(self.iteration_dir(number) / "preflight-v1.json", result)
        if result["status"] != "pass":
            raise RuntimeError("iteration preflight failed")
        return frozen

    def judge_prompt(self, frozen: Mapping[str, Any], qid: str, answer: str) -> str:
        items = []
        for row in frozen["required_items"][qid]:
            items.append(f"{row['id']}. {row['proposition']}" + ("\nBOUNDARIES " + json.dumps(row["boundaries"], ensure_ascii=False) if row.get("boundaries") else ""))
        guards = []
        for row in frozen["critical_guards"][qid]:
            guards.append(f"{row['id']}. {row.get('text', row.get('guard', ''))}" + (f"\nBREACH: {row['breach']}" if row.get("breach") else ""))
        reference = "Use the frozen source and controls."
        if frozen["reference_answers"].get(qid):
            reference = read_json(ROOT / frozen["reference_answers"][qid]["path"])["reference_answer"]
        return f"""{base.read_record(frozen['prompts']['judge_rubric']).rstrip()}

{self.question_block(frozen['questions'][qid])}

SUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY
{base.read_record(frozen['packets'][qid]).rstrip()}

PRIVATE SOURCE-GROUNDED REFERENCE
{reference}

PRIVATE REQUIRED ITEMS AND STATE BOUNDARIES
{chr(10).join(items)}

PRIVATE CRITICAL GUARDS
{chr(10).join(guards)}

CANDIDATE A
{answer}"""

    def run_set(self, frozen: dict[str, Any], target: Path, qids: tuple[str, ...]) -> None:
        base.HERE, base.judge_prompt = target, self.judge_prompt
        load_playmaker_provider_env()
        maps = parallel([(frozen, qid) for qid in qids], base.run_map, len(qids))
        by_id = {row["question"]: row for row in maps}
        if any(by_id[qid]["status"] not in {"compiled", "invalid_map"} for qid in qids):
            raise RuntimeError("map wave incomplete")
        revisions = parallel([(frozen, qid, frozen["drafts"][qid], by_id[qid]) for qid in qids], base.run_revision, len(qids))
        revised = {row["question"]: row for row in revisions}
        if any(revised[qid]["status"] != "answered" for qid in qids):
            raise RuntimeError("revision wave incomplete")
        judgments = parallel([(frozen, qid, revised[qid]) for qid in qids], base.run_judge, len(qids))
        if any(row["status"] != "complete" for row in judgments):
            raise RuntimeError("judge wave incomplete")

    def analysis(self, target: Path, qids: tuple[str, ...]) -> dict[str, Any]:
        rows = base.latest(target / "judge-manifest-sol-v1.jsonl")
        questions: dict[str, Any] = {}
        for qid in qids:
            row, profile = rows[f"sol:{qid}:judge"], rows[f"sol:{qid}:judge"]["profile"]
            errors = profile["material_legal_errors"]
            breached = [guard["id"] for guard in profile["critical_guards"] if guard["status"] == "breached"]
            questions[qid] = {"legal_accuracy": float(profile["dimensions"]["legal_accuracy"]["score"]), "aggregate": row["aggregate"], "dimensions": {name: profile["dimensions"][name]["score"] for name in WEIGHTS}, "material_legal_errors": errors, "material_omissions": profile["material_omissions"], "breached_guards": breached, "required_items": profile["required_items"], "passed_constraints": float(profile["dimensions"]["legal_accuracy"]["score"]) >= 95 and not errors and not breached, "artifact_dir": row["artifact_dir"]}
        return {"questions": questions, "all_passed_constraints": all(row["passed_constraints"] for row in questions.values()), "minimum_legal_accuracy": min(row["legal_accuracy"] for row in questions.values()), "mean_legal_accuracy": sum(row["legal_accuracy"] for row in questions.values()) / len(questions), "mean_aggregate": sum(row["aggregate"] for row in questions.values()) / len(questions)}

    def write_dimension_report(self) -> None:
        lines = [f"# {self.seed_id} — Iteration Dimension Scores", "", "Generated questions are experimental coverage-only.", "", "| Iteration | Question | Legal accuracy | Coverage | Usefulness | Source support | Communication | Aggregate | Constraints |", "|---:|---|---:|---:|---:|---:|---:|---:|---|"]
        for row in self.prior():
            for qid, question in row["questions"].items():
                dimensions = question["dimensions"]
                lines.append(f"| {row['iteration']} | {qid} | {dimensions['legal_accuracy']:.0f} | {dimensions['material_issue_coverage']:.0f} | {dimensions['practical_usefulness_actionability']:.0f} | {dimensions['source_support_traceability']:.0f} | {dimensions['communication_quality']:.0f} | {question['aggregate']:.1f} | {'pass' if question['passed_constraints'] else 'fail'} |")
        (self.target / "iteration-dimension-scores-v1.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    def run(self, number: int) -> None:
        frozen, target = self.check_iteration(number), self.iteration_dir(number)
        self.run_set(frozen, target, self.adaptive)
        result = self.analysis(target, self.adaptive)
        hashes = {name: frozen["prompts"][name]["sha256"] for name in ("map", "revision")}
        consecutive = 0
        if result["all_passed_constraints"]:
            consecutive = 1
            for prior in reversed(self.prior()):
                if prior["prompt_hashes"] != hashes or not prior["iteration_passed_constraints"]:
                    break
                consecutive += 1
        result.update({"schema_version": 1, "iteration": number, "prompt_hashes": hashes, "parent_iteration": frozen["parent_iteration"], "iteration_passed_constraints": result.pop("all_passed_constraints"), "consecutive_passes": consecutive})
        write_json(target / "analysis-v1.json", result)
        append_jsonl(self.summary, result)
        self.write_dimension_report()
        print(json.dumps(result, indent=2, ensure_ascii=False))

    def heldout_run(self) -> None:
        root = self.root()
        leaders = [row for row in self.prior() if row["consecutive_passes"] >= root["stop_rule"]["consecutive_passing_iterations"]]
        if not leaders:
            raise RuntimeError("adaptive stop rule has not passed")
        leader = leaders[0]
        target = self.target / "heldout-v1"
        if target.exists():
            raise RuntimeError("heldout exists")
        source = read_json(self.iteration_dir(leader["iteration"]) / "freeze-manifest-v1.json")
        frozen = {**source, "iteration": "heldout-v1", "question_ids": list(self.holdout), "status": "frozen", "parent_iteration": leader["iteration"], "expected_calls": {"map": 2, "revision": 2, "judge": 2, "total": 6}}
        write_json(target / "freeze-manifest-v1.json", frozen)
        self.run_set(frozen, target, self.holdout)
        result = self.analysis(target, self.holdout)
        result.update({"schema_version": 1, "status": "pass" if result["all_passed_constraints"] else "fail", "adaptive_prompt_iteration": leader["iteration"], "claim_boundary": "experimental process transfer; derived questions are not lawyer-reviewed"})
        write_json(target / "analysis-v1.json", result)
        print(json.dumps(result, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("target", type=Path)
    parser.add_argument("command", choices=("bootstrap", "corpus-freeze", "corpus-check", "generate", "references", "validate", "drafts", "freeze", "prepare", "run", "heldout"))
    parser.add_argument("--iteration", type=int)
    parser.add_argument("--map-prompt", type=Path)
    parser.add_argument("--parent", type=int)
    args = parser.parse_args()
    loop = Loop(args.target.resolve())
    if args.command == "bootstrap": loop.bootstrap()
    elif args.command == "corpus-freeze": loop.corpus_freeze()
    elif args.command == "corpus-check": loop.check_corpus()
    elif args.command == "generate": loop.generate()
    elif args.command == "references": loop.references()
    elif args.command == "validate": loop.validate()
    elif args.command == "drafts": loop.drafts()
    elif args.command == "freeze": loop.freeze()
    elif args.command == "prepare":
        if args.iteration is None or args.map_prompt is None: raise RuntimeError("prepare needs iteration and map prompt")
        loop.prepare(args.iteration, args.map_prompt.resolve(), args.parent)
    elif args.command == "run":
        if args.iteration is None: raise RuntimeError("run needs iteration")
        loop.run(args.iteration)
    else: loop.heldout_run()


if __name__ == "__main__":
    main()
