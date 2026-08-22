"""Run the corrected-oracle playbook probe v2."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PREFIX = "context-precision-oracle-repair-v2"
LANES = ("luna", "gemini", "deepseek")
ARMS = ("A_rules", "B_rules_playbook")


def load_base():
    path = ROOT / "experiments/context-precision-v1/run_context_precision_v1.py"
    spec = importlib.util.spec_from_file_location("context_precision_v1_for_oracle_repair", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load the version 1 runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.HERE = HERE
    module.FREEZE = HERE / "freeze-manifest-v2.json"
    module.RUN_ROOT = HERE / "run-v2"
    module.PREFIX = PREFIX
    module.NEW_DOSES = ("oracle",)
    module.ALL_DOSES = ("oracle",)
    module.candidate_manifest = lambda lane: HERE / f"candidate-manifest-{lane}-v2.jsonl"
    module.judge_manifest = lambda lane: HERE / f"judge-manifest-{lane}-v2.jsonl"
    module.independent_manifest = lambda lane: HERE / f"independent-manifest-{lane}-v2.jsonl"
    return module


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def preflight(base, lane: str, frozen: dict) -> None:
    labels = [frozen["schedule"][f"oracle:{lane}:{question}"]["candidate_a"] for question in frozen["questions"]]
    if abs(labels.count(ARMS[0]) - labels.count(ARMS[1])) > 1:
        raise RuntimeError(f"Unbalanced labels for {lane}: {labels}")
    for item in frozen["doses"]["oracle"]:
        path = ROOT / item["path"]
        if digest(path.read_bytes()) != item["sha256"]:
            raise RuntimeError(f"Source hash mismatch: {path}")
    print(json.dumps({"status": "PASS", "lane": lane, "new_candidates": 10, "sol_judgments": 5, "opus_reviews": 0, "labels": {arm: labels.count(arm) for arm in ARMS}}, indent=2))


def build_blind_package(base, frozen: dict) -> None:
    package = HERE / "blind-independent-package-v2"
    package.mkdir(exist_ok=True)
    pairs = []
    withheld = {}
    for lane in LANES:
        for question in frozen["questions"]:
            pair_id = f"pair-{len(pairs) + 1:02d}"
            schedule = frozen["schedule"][f"oracle:{lane}:{question}"]
            mapping = {"Candidate A": schedule["candidate_a"], "Candidate B": schedule["candidate_b"]}
            answers = base.answers_for(frozen, lane, "oracle", question)
            payload = {
                "pair_id": pair_id,
                "matter": frozen["questions"][question],
                "supplied_authority": base.authority_text(frozen, "oracle"),
                "matched_rule_summary": (base.PRIOR / "matched-rule-summary-v2.md").read_text(encoding="utf-8"),
                "required_issue_checks": frozen["checklists"][question],
                "candidates": {label: answers[arm] for label, arm in mapping.items()},
                "answer_sha256": {label: base.sha256_text(answers[arm]) for label, arm in mapping.items()},
            }
            path = package / f"{pair_id}.json"
            path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            pairs.append({"pair_id": pair_id, "path": path.name, "sha256": digest(path.read_bytes()), "authority_sha256": base.sha256_text(payload["supplied_authority"])})
            withheld[pair_id] = {"lane": lane, "question": question, "mapping": mapping}
    manifest_path = package / "blind-package-manifest-v2.json"
    manifest_path.write_text(json.dumps({"version": PREFIX, "pair_count": len(pairs), "pairs": pairs}, indent=2) + "\n", encoding="utf-8")
    (HERE / "withheld-arm-map-v2.json").write_text(json.dumps(withheld, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PACKAGE_READY", "pairs": len(pairs), "manifest_sha256": digest(manifest_path.read_bytes())}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--phase", choices=("check", "candidates", "package", "judge", "all"), default="all")
    args = parser.parse_args()
    base = load_base()
    base.load_playmaker_provider_env()
    frozen = base.load_frozen()
    if args.phase == "check":
        preflight(base, args.lane, frozen)
    if args.phase in ("candidates", "all"):
        base.run_candidates(args.lane, frozen)
    if args.phase in ("package", "all"):
        build_blind_package(base, frozen)
    if args.phase in ("judge", "all"):
        base.run_reviews(args.lane, frozen, independent=False)


if __name__ == "__main__":
    main()

