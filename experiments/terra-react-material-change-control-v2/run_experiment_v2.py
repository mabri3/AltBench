#!/usr/bin/env python3
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys
from typing import Any, Mapping

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE_RUNNER = ROOT / "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-terra-v1/run_experiment_v1.py"
SCHEMA = HERE / "loop-state-schema-v2.json"
QUESTION_CONFIG = {
    "denial-n5": {
        "base": ROOT / "experiments/w1c-denial-n5-adaptive-counterargument-loop-terra-v1/freeze-manifest-v1.json",
        "loop": HERE / "adaptive-loop-w1c-v2.md",
    },
    "counteroffer-n3": {
        "base": ROOT / "experiments/w1c-counteroffer-n3-adaptive-counterargument-loop-terra-v1/freeze-manifest-v1.json",
        "loop": HERE / "adaptive-loop-w1c-v2.md",
    },
    "fc18-n2": {
        "base": ROOT / "experiments/fc18-n2-required-controls-react-loop-terra-v1/freeze-manifest-v1.json",
        "loop": HERE / "adaptive-loop-fc18-v2.md",
    },
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def relative(path: Path) -> str:
    return str(path.relative_to(ROOT))


def prepare() -> None:
    for key, config in QUESTION_CONFIG.items():
        question_dir = HERE / "questions" / key
        question_dir.mkdir(parents=True, exist_ok=True)
        frozen = deepcopy(json.loads(config["base"].read_text(encoding="utf-8")))
        frozen["experiment"] = "terra-react-material-change-control-v2"
        frozen["condition"] = "material_conclusion_change_control"
        frozen["prompts"]["loop"] = {"path": relative(config["loop"]), "sha256": digest(config["loop"])}
        frozen["loop_schema"] = {"path": relative(SCHEMA), "sha256": digest(SCHEMA)}
        frozen["frozen_artifacts"][relative(config["loop"])] = digest(config["loop"])
        frozen["frozen_artifacts"][relative(SCHEMA)] = digest(SCHEMA)
        output = question_dir / "freeze-manifest-v2.json"
        output.write_text(json.dumps(frozen, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps({"question": key, "status": "frozen", "sha256": digest(output)}))


def load_runner(question: str) -> Any:
    question_dir = HERE / "questions" / question
    spec = spec_from_file_location(f"react_v2_{question.replace('-', '_')}", BASE_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load base runner")
    runner = module_from_spec(spec)
    spec.loader.exec_module(runner)
    runner.HERE = question_dir
    runner.ROOT = ROOT
    runner.FREEZE = question_dir / "freeze-manifest-v2.json"
    runner.RUN_ROOT = question_dir / "run-v2"
    runner.MANIFEST = question_dir / "candidate-manifest-v2.jsonl"
    runner.JUDGE_MANIFEST = question_dir / "judge-manifest-sol-four-way-v2.jsonl"
    base_completion = runner.completion_status

    def controlled_completion(frozen: Mapping[str, Any], arm: str, states: list[Mapping[str, Any]]) -> tuple[bool, str, list[str]]:
        accepted, kind, reasons = base_completion(frozen, arm, states)
        current = states[-1]
        extra: list[str] = []
        if len(states) > 1:
            prior = {row["id"]: row for row in states[-2]["conclusions"] if row["material"]}
            now = {row["id"]: row for row in current["conclusions"] if row["material"]}
            records = [row for row in current["reversal_records"] if row["status"] == "accepted"]
            for conclusion_id, old in prior.items():
                changed = conclusion_id not in now or now[conclusion_id]["conclusion"].strip() != old["conclusion"].strip()
                if not changed:
                    continue
                valid = any(
                    row["conclusion_id"] == conclusion_id
                    and row["prior_conclusion"].strip() == old["conclusion"].strip()
                    and row["prior_support"]
                    and row["proposed_support"]
                    and row["adjudication"].strip()
                    and row["product_action_change"].strip()
                    for row in records
                )
                if not valid:
                    extra.append(f"material conclusion {conclusion_id} changed or disappeared without a complete accepted reversal record")
        if current["status"] == "finish":
            material_ids = {row["id"] for row in current["conclusions"] if row["material"]}
            aligned = {row["conclusion_id"] for row in current["final_alignment"] if row["included"] and row["final_answer_text"].strip()}
            missing = sorted(material_ids - aligned)
            if missing:
                extra.append("final answer lacks affirmative alignment for material conclusions: " + ", ".join(missing))
        if not extra:
            return accepted, kind, reasons
        combined = [*reasons, *extra]
        if len(states) >= frozen["maximum_iterations"] and current["final_answer"].strip():
            return True, "forced_at_limit", combined
        return False, "continue", combined

    runner.completion_status = controlled_completion
    return runner


def worker(question: str, phase: str) -> None:
    runner = load_runner(question)
    frozen = runner.load_frozen()
    runner.preflight(frozen)
    if phase == "check":
        return
    runner.load_playmaker_provider_env()
    if phase == "candidates":
        runner.run_candidates(frozen)
    elif phase == "judge":
        result = runner.run_judge(frozen)
        if result["status"] != "complete":
            raise RuntimeError(f"judge did not complete for {question}")


def parallel_phase(phase: str) -> None:
    commands = {
        question: [sys.executable, str(Path(__file__).resolve()), "--worker-question", question, "--phase", phase]
        for question in QUESTION_CONFIG
    }
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = {executor.submit(subprocess.run, command, cwd=ROOT, text=True, capture_output=True): question for question, command in commands.items()}
        for future in as_completed(futures):
            question = futures[future]
            result = future.result()
            print(f"[{question}]\n{result.stdout}", flush=True)
            if result.returncode != 0:
                raise RuntimeError(f"{question} {phase} failed: {result.stderr[-2000:]}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("prepare", "check", "candidates", "judge", "all"), default="all")
    parser.add_argument("--worker-question", choices=tuple(QUESTION_CONFIG))
    args = parser.parse_args()
    if args.worker_question:
        if args.phase not in {"check", "candidates", "judge"}:
            raise ValueError("worker phase must be check, candidates, or judge")
        worker(args.worker_question, args.phase)
        return
    if args.phase in {"prepare", "all"}:
        prepare()
    if args.phase in {"check", "all"}:
        parallel_phase("check")
    if args.phase in {"candidates", "all"}:
        parallel_phase("candidates")
    if args.phase in {"judge", "all"}:
        parallel_phase("judge")


if __name__ == "__main__":
    main()
