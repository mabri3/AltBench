"""Run the corrected Gemini 3.7 Flash High five-arm lane."""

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
PREFIX = "focused-specialists-five-arm-gemini-37-high-v1"
LANE = "gemini"
CONDITIONS = ("S0", "S1", "S2", "P", "C")

spec = importlib.util.spec_from_file_location("gemini_37_high_parent_runner", PARENT_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load parent runner")
PARENT = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PARENT)
BASE = PARENT.BASE
ACTIVE = PARENT.ACTIVE

PARENT.HERE = HERE
PARENT.ARTIFACT_ROOT = HERE / "run-v1"
PARENT.PREFIX = PREFIX
PARENT.LANES = (LANE,)
PARENT.MANIFEST_PATH = FREEZE_PATH


def specialist_prompt(specialist: str) -> str:
    name = "challenge-instructions-v1.md" if specialist == "challenge" else "associate-instructions-v1.md"
    return (PARENT_DIR / name).read_text(encoding="utf-8")


PARENT.specialist_prompt = specialist_prompt


def pair_manifest(reference: str) -> Path:
    return HERE / f"{reference}-judge-manifest-gemini-v1.jsonl"


def pair_key(matter: str, condition: str, reference: str) -> str:
    return f"{PREFIX}:{LANE}:{matter}:r2:judge:NEW-{reference.upper()}:{condition}"


def run_pair_judge(
    *, matter: str, condition: str, reference: str,
    frozen: Mapping[str, Any], candidate_state: Mapping[str, Mapping[str, Any]],
    manifest_path: Path,
) -> dict[str, Any]:
    key = pair_key(matter, condition, reference)
    new_record = candidate_state.get(PARENT.final_key(LANE, matter, condition))
    reference_field = "prior_answers" if reference == "medium" else "mistaken_answers"
    reference_record = frozen[reference_field][f"{LANE}:{matter}:r2:{condition}"]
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
    path = ROOT / reference_record["artifact_path"]
    answer = path.read_text(encoding="utf-8")
    actual = BASE.sha256_text(answer)
    if actual != reference_record["sha256"]:
        raise RuntimeError(f"Reference answer changed before judging: {key}")
    answers["reference"] = answer
    hashes["reference"] = actual

    pair_field = "medium_pairs" if reference == "medium" else "mistaken_pairs"
    mapping = frozen["schedule"][pair_field][f"{LANE}:{matter}:r2:{condition}"]
    labels = {label: identity for label, identity in mapping.items() if identity in answers}
    started = {
        "cell_key": key,
        "status": "started",
        "kind": f"{reference}_judge",
        "lane": LANE,
        "matter_id": matter,
        "repetition": 2,
        "condition": condition,
        "contrast": f"NEW-{reference.upper()}",
        "numerator": "new",
        "denominator": "reference",
        "mapping": labels,
        "answer_sha256": hashes,
    }
    BASE.append_manifest(manifest_path, started)
    if len(answers) != 2:
        record = {**started, "status": "missing_new_candidate"}
        BASE.append_manifest(manifest_path, record)
        return record

    artifact_dir = HERE / "run-v1" / LANE / matter / "r2" / "judge" / f"NEW-{reference.upper()}" / condition
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = ACTIVE.judge_prompt(frozen=frozen, matter=matter, answers=answers, labels=labels)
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
    print("PAIR_JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_pair_judges(reference: str, frozen: Mapping[str, Any]) -> None:
    candidates = BASE.manifest_state(PARENT.candidate_manifest(LANE))
    path = pair_manifest(reference)
    state = BASE.manifest_state(path)
    terminal = {"complete", "judge_error", "missing_new_candidate"}
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for condition in CONDITIONS:
            key = pair_key(matter, condition, reference)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete pair judge cannot be retried: {key}")
            else:
                state[key] = run_pair_judge(
                    matter=matter,
                    condition=condition,
                    reference=reference,
                    frozen=frozen,
                    candidate_state=candidates,
                    manifest_path=path,
                )
    print(f"PAIR_JUDGE_LANE_COMPLETE reference={reference}", flush=True)


def check_only(frozen: Mapping[str, Any]) -> None:
    PARENT.check_only(LANE, frozen)
    for reference, field in (("medium", "medium_pairs"), ("mistaken", "mistaken_pairs")):
        for condition in CONDITIONS:
            first = [
                frozen["schedule"][field][
                    f"{LANE}:{block['matter_id']}:r2:{condition}"
                ]["candidate_a"]
                for block in frozen["schedule"]["blocks"]
            ]
            if Counter(first) != Counter({"new": 2, "reference": 2}):
                raise RuntimeError(f"Pair labels are not balanced: {reference}:{condition}")
    print(json.dumps({
        "status": "PASS",
        "new_model": frozen["models"][LANE],
        "prior_model": frozen["prior_models"][LANE],
        "mistaken_model": frozen["mistaken_models"][LANE],
        "specialist_calls": 16,
        "final_calls": 20,
        "within_judge_calls": 24,
        "medium_judge_calls": 20,
        "mistaken_judge_calls": 20,
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--phase",
        choices=("candidate", "judge", "medium-judge", "mistaken-judge"),
        default="candidate",
    )
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = PARENT.load_frozen()
    if args.check_only:
        check_only(frozen)
    elif args.phase == "candidate":
        PARENT.run_candidates(LANE, frozen)
    elif args.phase == "judge":
        PARENT.run_judges(LANE, frozen)
    elif args.phase == "medium-judge":
        run_pair_judges("medium", frozen)
    else:
        run_pair_judges("mistaken", frozen)


if __name__ == "__main__":
    main()
