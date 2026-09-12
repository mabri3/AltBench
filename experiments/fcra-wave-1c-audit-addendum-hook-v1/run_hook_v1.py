"""Build deterministic hook outputs and run the frozen blind paired judges."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
UPSTREAM = ROOT / "experiments/fcra-wave-1c-isolated-paths-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT")
LANES = ("luna", "gemini")


def load_module(name: str, path: Path) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_module(
    "hook_base", ROOT / "experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py"
)
v3 = load_module(
    "hook_v3", ROOT / "experiments/fcra-wave-1c-combined-vall-v3/run_wave1c_v3.py"
)
prior = load_module("hook_prior", UPSTREAM / "run_isolated_paths_v1.py")


def digest_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def digest_path(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_frozen() -> dict[str, Any]:
    value = json.loads((HERE / "freeze-manifest-v2.json").read_text(encoding="utf-8"))
    if value.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    return value


def read_record(item: Mapping[str, str]) -> str:
    path = ROOT / item["path"]
    if digest_path(path) != item["sha256"]:
        raise RuntimeError(f"hash mismatch: {path}")
    return path.read_text(encoding="utf-8").strip()


def audit_passed_without_correction(audit: str) -> bool:
    lowered = audit.lower()
    return "audit status:** passed" in lowered


def apply_hook(answer: str, audit: str) -> tuple[str, bool]:
    if audit_passed_without_correction(audit):
        return answer, False
    addendum = (
        "## Audit-preserved addendum\n\n"
        "The source-grounded final audit identified the following points. "
        "They remain part of this advice and must be resolved before release.\n\n"
        + audit
    )
    return answer.rstrip() + "\n\n" + addendum.strip(), True


def output_dir(lane: str, question: str) -> Path:
    return HERE / "run-v1" / lane / question


def build_outputs(frozen: Mapping[str, Any]) -> None:
    for lane in LANES:
        for question in QUESTIONS:
            inputs = frozen["inputs"][lane][question]
            answer = read_record(inputs["answer"])
            audit = read_record(inputs["audit"])
            hook, appended = apply_hook(answer, audit)
            target = output_dir(lane, question) / "answers"
            target.mkdir(parents=True, exist_ok=True)
            (target / "control.md").write_text(answer + "\n", encoding="utf-8")
            (target / "audit.md").write_text(audit + "\n", encoding="utf-8")
            (target / "hook.md").write_text(hook + "\n", encoding="utf-8")
            metadata = {
                "lane": lane,
                "question": question,
                "appended": appended,
                "control_sha256": digest_text(answer),
                "audit_sha256": digest_text(audit),
                "hook_sha256": digest_text(hook),
                "control_words": len(answer.split()),
                "audit_words": len(audit.split()),
                "hook_words": len(hook.split()),
            }
            (target / "hook-metadata.json").write_text(
                json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
            )
            print("BUILT " + json.dumps(metadata, sort_keys=True), flush=True)


def answers(lane: str, question: str) -> dict[str, str]:
    target = output_dir(lane, question) / "answers"
    return {
        "control": (target / "control.md").read_text(encoding="utf-8").strip(),
        "hook": (target / "hook.md").read_text(encoding="utf-8").strip(),
    }


def judge_prompt(question: str, mapping: Mapping[str, str], values: Mapping[str, str]) -> str:
    upstream_freeze = json.loads((UPSTREAM / "freeze-manifest-v2.json").read_text(encoding="utf-8"))
    return prior.judge_prompt(upstream_freeze, question, mapping, values)


def run_judges(frozen: Mapping[str, Any], recovery: bool = False) -> None:
    manifest_path = HERE / "judge-manifest-v1.jsonl"
    prior_records = base.latest(manifest_path)
    for lane in LANES:
        for question in QUESTIONS:
            key = f"{lane}:{question}:judge"
            old = prior_records.get(key)
            if old and old.get("status") == "complete":
                print(f"SKIP {key}", flush=True)
                continue
            values = answers(lane, question)
            mapping = frozen["schedule"][f"{lane}:{question}"]["label_map"]
            value = judge_prompt(question, mapping, values)
            start_attempt = int(old.get("attempt", 0)) + 1 if old else 1
            maximum = start_attempt if recovery else 3
            for attempt in range(start_attempt, maximum + 1):
                artifact_dir = output_dir(lane, question) / "judge" / f"attempt-{attempt}"
                artifact_dir.mkdir(parents=True, exist_ok=False)
                schema_path = artifact_dir / "schema.json"
                output_path = artifact_dir / "output.json"
                schema_path.write_text(json.dumps(v3.judge_schema(), indent=2) + "\n", encoding="utf-8")
                (artifact_dir / "input.txt").write_text(value, encoding="utf-8")
                started = {
                    "cell_key": key,
                    "status": "started",
                    "lane": lane,
                    "question": question,
                    "attempt": attempt,
                    "mapping": mapping,
                    "answer_sha256": {
                        condition: digest_text(text) for condition, text in values.items()
                    },
                    "prompt_sha256": digest_text(value),
                }
                base.append(manifest_path, started)
                with tempfile.TemporaryDirectory(prefix="altbench-hook-judge-") as temporary:
                    command = [
                        "codex", "exec", "--model", "gpt-5.6-sol",
                        "-c", 'model_reasoning_effort="medium"', "--ephemeral",
                        "--skip-git-repo-check", "--sandbox", "read-only",
                        "--output-schema", str(schema_path.resolve()),
                        "--output-last-message", str(output_path.resolve()), "-",
                    ]
                    began = time.monotonic()
                    completed = subprocess.run(
                        command, input=value, text=True, capture_output=True, cwd=temporary
                    )
                (artifact_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
                (artifact_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
                try:
                    if completed.returncode != 0 or not output_path.exists():
                        raise RuntimeError(f"Sol returned {completed.returncode}")
                    normalized = v3.normalize_judgment(
                        json.loads(output_path.read_text(encoding="utf-8")), mapping
                    )
                    record = {
                        **started, "status": "complete", **normalized,
                        "returncode": completed.returncode,
                        "latency_ms": round((time.monotonic() - began) * 1000, 3),
                        "artifact_dir": str(artifact_dir.relative_to(ROOT)),
                    }
                except Exception as exc:
                    record = {
                        **started, "status": "judge_error",
                        "error": f"{type(exc).__name__}: {exc}",
                        "returncode": completed.returncode,
                        "latency_ms": round((time.monotonic() - began) * 1000, 3),
                        "artifact_dir": str(artifact_dir.relative_to(ROOT)),
                    }
                base.append(manifest_path, record)
                prior_records[key] = record
                print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
                if record["status"] == "complete":
                    break
                if attempt < maximum:
                    time.sleep(2 ** min(attempt, 3))
            if prior_records[key].get("status") != "complete":
                exhausted = {**prior_records[key], "status": "technical_exhausted"}
                base.append(manifest_path, exhausted)
                prior_records[key] = exhausted


def preflight(frozen: Mapping[str, Any]) -> None:
    if frozen["expected_calls"] != {"candidate": 0, "judge": 6}:
        raise RuntimeError("unexpected call schedule")
    positions = {"control": 0, "hook": 0}
    for cell in frozen["schedule"].values():
        if set(cell["label_map"].values()) != {"control", "hook"}:
            raise RuntimeError("invalid label map")
        positions[cell["label_map"]["Candidate A"]] += 1
    if positions != {"control": 3, "hook": 3}:
        raise RuntimeError(f"unbalanced labels: {positions}")
    for lane in LANES:
        for question in QUESTIONS:
            for item in frozen["inputs"][lane][question].values():
                read_record(item)
    print(json.dumps({
        "status": "PASS", "candidate_calls": 0, "judge_calls": 6,
        "candidate_a_positions": positions,
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--phase", choices=("check", "build", "judge", "recover-judge", "all"),
        default="all",
    )
    args = parser.parse_args()
    frozen = load_frozen()
    if args.phase in ("check", "all"):
        preflight(frozen)
    if args.phase in ("build", "all"):
        build_outputs(frozen)
    if args.phase in ("judge", "all"):
        run_judges(frozen)
    if args.phase == "recover-judge":
        run_judges(frozen, recovery=True)


if __name__ == "__main__":
    main()
