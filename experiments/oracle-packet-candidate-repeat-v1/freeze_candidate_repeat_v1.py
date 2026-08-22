"""Freeze exact reused inputs, two candidate repetitions, and one judge."""

from datetime import UTC, datetime
from hashlib import sha256
import json
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "oracle-vrp-stability-replication-v1"
OUT = HERE / "freeze-manifest-v1.json"
QUESTIONS = ("RB-21", "RB-22", "RB-23", "RB-24", "RB-25")
LANES = ("luna", "gemini")
REPETITIONS = (2, 3)
ARMS = ("V", "VR", "VC", "VP", "VRP", "VALL")
CONDITIONS = tuple(f"oracle:{arm}" for arm in ARMS)
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDEF")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict:
    return {"path": str(path.relative_to(REPO)), "sha256": digest(path), "bytes": path.stat().st_size}


def main() -> None:
    old = json.loads(OUT.read_text())
    if old.get("status") == "frozen":
        raise RuntimeError("already frozen")
    validation = json.loads((HERE / "preflight/material-validation-v1.json").read_text())
    if validation["status"] != "pass":
        raise RuntimeError("material validation failed")
    probes = [json.loads(line) for line in (HERE / "preflight/execution-probes-v1/manifest.jsonl").read_text().splitlines() if line]
    if len(probes) != 3 or any(item["status"] != "pass" for item in probes):
        raise RuntimeError("three-probe gate failed")
    prior = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    if prior["status"] != "frozen":
        raise RuntimeError("prior input freeze missing")

    schedule = {}
    balance = {condition: {label: 0 for label in LABELS} for condition in CONDITIONS}
    cells = [(rep, lane, question) for rep in REPETITIONS for lane in LANES for question in QUESTIONS]
    for index, (rep, lane, question) in enumerate(cells):
        offset = index % len(CONDITIONS)
        order = CONDITIONS[offset:] + CONDITIONS[:offset]
        mapping = dict(zip(LABELS, order, strict=True))
        schedule[f"r{rep}:{lane}:{question}"] = {
            "condition_order": list(order),
            "label_map": mapping,
        }
        for label, condition in mapping.items():
            balance[condition][label] += 1
    if any(max(values.values()) - min(values.values()) > 1 for values in balance.values()):
        raise RuntimeError("judge labels unbalanced")

    oracle = {question: HERE / "sources-v1/oracle" / f"{question}.txt" for question in QUESTIONS}
    clean = sorted((HERE / "sources-v1/clean").glob("*.txt"))
    aids = {name: HERE / f"{name}-v1.md" for name in ("rules", "casebook", "playbook")}
    prompts = {
        "core": REPO / "prompts/core.md",
        "draft": HERE / "draft-prompt-v1.md",
        "verifier": HERE / "verifier-prompt-v1.md",
        "revision": HERE / "revision-prompt-v1.md",
        "audit": HERE / "audit-instructions-v1.md",
        "topics": HERE / "verifier-topics-v1.md",
        "answer_schema": REPO / "experiments/reg-b-casebook/answer-only-schema-v1.json",
    }
    packets = {
        "V": [], "VR": ["rules"], "VC": ["casebook"], "VP": ["playbook"],
        "VRP": ["rules", "playbook"], "VALL": ["rules", "casebook", "playbook"],
    }
    candidate = {HERE / "questions-v1.md", *oracle.values(), *aids.values(), *prompts.values()}
    private = {HERE / "evaluator-controls-v1.md", HERE / "source-coverage-v1.md"}
    if candidate & private:
        raise RuntimeError("private material leak")
    files = [
        HERE / "origin-v1.md", HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        HERE / "questions-v1.md", HERE / "evaluator-controls-v1.md", *aids.values(),
        *prompts.values(), HERE / "validate_reuse_v1.py", HERE / "run_execution_probes_v1.py",
        HERE / "run_candidate_repeat_v1.py", Path(__file__),
        REPO / "experiments/oracle-vrp-stability-replication-v1/run_vrp_stability_v1.py",
        REPO / "experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py",
        HERE / "preflight/material-validation-v1.json",
        HERE / "preflight/prior-independent-material-review-v1.json",
        HERE / "preflight/execution-probes-v1/manifest.jsonl",
        HERE / "sources-v1/clean-provenance-v1.json", *clean, *oracle.values(),
    ]
    files = list(dict.fromkeys(files))
    missing = [str(path) for path in files if not path.is_file()]
    if missing:
        raise RuntimeError(f"missing frozen files: {missing}")
    frozen = {
        "schema_version": 1,
        "experiment_id": "oracle-packet-candidate-repeat-v1",
        "title": "Oracle Packet Candidate Repeat Stability",
        "status": "frozen",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "User authorized the next candidate-repeat test and required one Sol Medium judge only.",
        "models": MODELS,
        "judge": {"model": "gpt-5.6-sol", "effort": "medium", "blind": True, "neutral_directory": True, "count": 1},
        "repetitions": list(REPETITIONS),
        "questions": prior["questions"],
        "checklists": prior["checklists"],
        "critical_guards": prior["critical_guards"],
        "doses": {"oracle": {question: record(path) for question, path in oracle.items()}},
        "clean_source_library": [record(path) for path in clean],
        "aids": {name: record(path) for name, path in aids.items()},
        "packets": packets,
        "conditions": list(CONDITIONS),
        "labels": list(LABELS),
        "schedule": schedule,
        "prompts": {name: record(path) for name, path in prompts.items()},
        "candidate_packet_paths": sorted(str(path.relative_to(REPO)) for path in candidate),
        "private_evaluator_paths": sorted(str(path.relative_to(REPO)) for path in private),
        "retry": {"technical_attempts": 3, "delayed_recovery_attempts": 1, "preserve_usable_text": True},
        "expected_calls": {"draft": 20, "verifier": 120, "revision": 120, "candidate_successes": 260, "judge": 20, "other_judges": 0, "opus": 0},
        "preflight": {"oracle_coverage": "40/40 inherited with exact hashes", "critical_guards": "5/5", "candidate_evaluator_separation": True, "label_balance": balance, "probes": 3},
        "prior_sample": {
            "experiment": "oracle-vrp-stability-replication-v1",
            "role": "R1 comparison only; not rerun and not new question coverage",
            "analysis": record(PRIOR / "analysis-v1.json"),
        },
        "frozen_artifacts": {str(path.relative_to(REPO)): digest(path) for path in files},
    }
    OUT.write_text(json.dumps(frozen, indent=2) + "\n")
    print(json.dumps({"status": "FROZEN", "expected_calls": frozen["expected_calls"], "judge": frozen["judge"]}, indent=2))


if __name__ == "__main__":
    main()
