"""Run one lane of the frozen higher-deliberation five-arm extension."""

from __future__ import annotations

import argparse
import importlib.util
import json
from collections import Counter
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT_DIR = ROOT / "experiments" / "focused-specialists-five-arm-v1"
PARENT_RUNNER = PARENT_DIR / "run_five_arm_v1.py"
FREEZE_PATH = HERE / "freeze-manifest-v1.json"
PREFIX = "focused-specialists-five-arm-high-effort-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("S0", "S1", "S2", "P", "C")

spec = importlib.util.spec_from_file_location("high_effort_parent_runner", PARENT_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load parent runner")
PARENT = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PARENT)
BASE = PARENT.BASE
ACTIVE = PARENT.ACTIVE

PARENT.HERE = HERE
PARENT.ARTIFACT_ROOT = HERE / "run-v1"
PARENT.PREFIX = PREFIX
PARENT.LANES = LANES
PARENT.MANIFEST_PATH = FREEZE_PATH


def specialist_prompt(specialist: str) -> str:
    name = "challenge-instructions-v1.md" if specialist == "challenge" else "associate-instructions-v1.md"
    return (PARENT_DIR / name).read_text(encoding="utf-8")


PARENT.specialist_prompt = specialist_prompt


def load_frozen() -> dict[str, Any]:
    return PARENT.load_frozen()


def effort_manifest(lane: str) -> Path:
    return HERE / f"effort-judge-manifest-{lane}-v1.jsonl"


def effort_key(lane: str, matter: str, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r2:judge:NEW-PRIOR:{condition}"


def run_effort_judge(
    *, lane: str, matter: str, condition: str, frozen: Mapping[str, Any],
    candidate_state: Mapping[str, Mapping[str, Any]], manifest_path: Path,
) -> dict[str, Any]:
    key = effort_key(lane, matter, condition)
    new_record = candidate_state.get(PARENT.final_key(lane, matter, condition))
    prior_record = frozen["prior_answers"][f"{lane}:{matter}:r2:{condition}"]
    answers: dict[str, str] = {}
    hashes: dict[str, str] = {}
    if new_record and new_record.get("status") == "answered":
        path = ROOT / new_record["artifact_dir"] / "answer.md"
        answer = path.read_text(encoding="utf-8")
        actual = BASE.sha256_text(answer)
        if actual != new_record.get("answer_sha256"):
            raise RuntimeError(f"New answer changed before judging: {key}")
        answers["new"] = answer
        hashes["new"] = actual
    prior_path = ROOT / prior_record["artifact_path"]
    prior_answer = prior_path.read_text(encoding="utf-8")
    prior_hash = BASE.sha256_text(prior_answer)
    if prior_hash != prior_record["sha256"]:
        raise RuntimeError(f"Prior answer changed before judging: {key}")
    answers["prior"] = prior_answer
    hashes["prior"] = prior_hash

    mapping = frozen["schedule"]["effort_pairs"][f"{lane}:{matter}:r2:{condition}"]
    labels = {label: identity for label, identity in mapping.items() if identity in answers}
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "effort_judge",
        "lane": lane,
        "matter_id": matter,
        "repetition": 2,
        "condition": condition,
        "contrast": "NEW-PRIOR",
        "numerator": "new",
        "denominator": "prior",
        "mapping": labels,
        "answer_sha256": hashes,
    }
    BASE.append_manifest(manifest_path, started)
    if len(answers) != 2:
        record = {**started, "status": "missing_new_candidate"}
        BASE.append_manifest(manifest_path, record)
        return record

    artifact_dir = HERE / "run-v1" / lane / matter / "r2" / "judge" / "NEW-PRIOR" / condition
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = ACTIVE.judge_prompt(
        frozen=frozen,
        matter=matter,
        answers=answers,
        labels=labels,
    )
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        runner = BASE.CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = runner(prompt, artifact_dir)
        candidates = raw.get("candidates")
        if not isinstance(candidates, Mapping):
            raise ValueError("Judge returned no candidates object")
        profiles = {
            identity: BASE.normalize_profile(candidates.get(label))
            for label, identity in labels.items()
        }
        record = {
            **started,
            "status": "complete",
            "profiles": profiles,
            "comparison": str(raw.get("comparison", "")),
            "judge_latency_ms": diagnostics.get("latency_ms"),
            "judge_usage": diagnostics.get("usage", {}),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            **started,
            "status": "judge_error",
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    BASE.append_manifest(manifest_path, record)
    print("EFFORT_JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_effort_judges(lane: str, frozen: Mapping[str, Any]) -> None:
    candidates = BASE.manifest_state(PARENT.candidate_manifest(lane))
    path = effort_manifest(lane)
    state = BASE.manifest_state(path)
    terminal = {"complete", "judge_error", "missing_new_candidate"}
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for condition in CONDITIONS:
            key = effort_key(lane, matter, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete effort judge cannot be retried: {key}")
            else:
                state[key] = run_effort_judge(
                    lane=lane,
                    matter=matter,
                    condition=condition,
                    frozen=frozen,
                    candidate_state=candidates,
                    manifest_path=path,
                )
    print(f"EFFORT_JUDGE_LANE_COMPLETE lane={lane}", flush=True)


def check_only(lane: str, frozen: Mapping[str, Any]) -> None:
    PARENT.check_only(lane, frozen)
    for condition in CONDITIONS:
        first = [
            frozen["schedule"]["effort_pairs"][
                f"{lane}:{block['matter_id']}:r2:{condition}"
            ]["candidate_a"]
            for block in frozen["schedule"]["blocks"]
        ]
        if Counter(first) != Counter({"new": 2, "prior": 2}):
            raise RuntimeError(f"Effort judge labels are not balanced: {lane}:{condition}")
    print(json.dumps({
        "status": "PASS",
        "lane": lane,
        "new_model": frozen["models"][lane],
        "prior_model": frozen["prior_models"][lane],
        "specialist_calls": 16,
        "final_calls": 20,
        "within_judge_calls": 24,
        "direct_effort_judge_calls": 20,
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=LANES)
    parser.add_argument(
        "--phase",
        choices=("candidate", "judge", "effort-judge"),
        default="candidate",
    )
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = load_frozen()
    if args.check_only:
        check_only(args.lane, frozen)
    elif args.phase == "candidate":
        PARENT.run_candidates(args.lane, frozen)
    elif args.phase == "judge":
        PARENT.run_judges(args.lane, frozen)
    else:
        run_effort_judges(args.lane, frozen)


if __name__ == "__main__":
    main()
