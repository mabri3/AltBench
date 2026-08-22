"""Run five frozen guide treatments and paired Sol judgments."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/fcra-wave-1c-independent-law-verifier-v1"
spec = importlib.util.spec_from_file_location("guide_prior", PRIOR / "run_independent_law_v1.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load prior runner")
old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
base = old.base
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")
COMBINED = QUESTIONS[:3]
CONDITIONS = ("control", "guide")
old.HERE = HERE; old.QUESTIONS = QUESTIONS; old.COMBINED = COMBINED; old.SINGLE = QUESTIONS[3:]; old.CONDITIONS = CONDITIONS
base.HERE = HERE; base.FREEZE = HERE / "freeze-manifest-v1.json"; base.RUN_ROOT = HERE / "run-v1"
base.QUESTIONS = QUESTIONS; base.LANES = ("luna",); base.LABELS = old.LABELS
base.ANSWER_SCHEMA_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"


def load_frozen() -> dict[str, Any]:
    value = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if value.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    return value


def read_record(item: Mapping[str, Any]) -> str:
    return base.read_record(item)


def verifier_messages(frozen: Mapping[str, Any], qid: str, draft: str) -> list[dict[str, str]]:
    user = f"""{frozen['treatment_verifier']['text'].rstrip()}

{old.question_block(frozen, qid)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

CANDIDATE PACKET
{old.packet(frozen, qid)}

Return the complete issue ledger in `answer`."""
    return [{"role": "system", "content": old.core(frozen)}, {"role": "user", "content": user}]


def call(model: Any, frozen: Mapping[str, Any], qid: str, stage: str, messages: list[dict[str, str]], prior: dict[str, dict[str, Any]], recovery: bool) -> dict[str, Any]:
    return base.candidate_call(model=model, frozen=frozen, lane="luna", question=qid, dose="exact", arm="guide", stage=stage, messages=messages, path=Path("exact/guide") / stage, prior=prior, recovery=recovery)


def run_candidates(frozen: Mapping[str, Any], recovery: bool = False) -> None:
    prior = base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    model = base.build_model_client(base.ModelChoice(**frozen["candidate"]))
    for qid in QUESTIONS:
        draft = read_record(frozen["reused"][qid]["draft"])
        verifier = call(model, frozen, qid, "verifier", verifier_messages(frozen, qid, draft), prior, recovery)
        if verifier.get("status") != "answered":
            continue
        revision = old.revision_messages(frozen, qid, draft, base.answer_from(verifier))
        call(model, frozen, qid, "revision", revision, prior, recovery)


def answer_for(frozen: Mapping[str, Any], qid: str, condition: str, candidates: Mapping[str, Mapping[str, Any]]) -> str:
    if condition == "control":
        return read_record(frozen["reused"][qid]["control_final"])
    record = candidates.get(f"luna:{qid}:exact:guide:revision")
    if not record or record.get("status") != "answered":
        raise RuntimeError(f"missing guide final: {qid}")
    return base.answer_from(record)


old.answer_for = answer_for


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all", "recover-candidates", "recover-judge"), default="all")
    args = parser.parse_args(); frozen = load_frozen()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True); return
    base.load_playmaker_provider_env()
    if args.phase in ("candidates", "all"): run_candidates(frozen)
    if args.phase in ("judge", "all"): old.run_judges(frozen)
    if args.phase == "recover-candidates": run_candidates(frozen, True)
    if args.phase == "recover-judge": old.run_judges(frozen, True)


if __name__ == "__main__":
    main()
