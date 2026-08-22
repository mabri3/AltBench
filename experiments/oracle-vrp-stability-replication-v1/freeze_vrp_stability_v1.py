"""Freeze exact inputs and balanced six-arm schedules."""

from datetime import UTC, datetime
from hashlib import sha256
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "freeze-manifest-v1.json"
QUESTIONS = ("RB-21", "RB-22", "RB-23", "RB-24", "RB-25")
LANES = ("luna", "gemini")
ARMS = ("V", "VR", "VC", "VP", "VRP", "VALL")
CONDITIONS = tuple(f"oracle:{arm}" for arm in ARMS)
LABELS = tuple(f"Candidate {x}" for x in "ABCDEF")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
}
SCOPE = "Scope: Apply only supplied current Regulation B authority. Do not analyze other law. Treat controls not stated as legal requirements as prudent recommendations."


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def record(path):
    path = Path(path)
    return {"path": str(path.relative_to(REPO)), "sha256": digest(path), "bytes": path.stat().st_size}


def sections(path):
    text = Path(path).read_text()
    matches = list(re.finditer(r"^## (RB-\d{2})(?:\s+—.*)?$", text, re.M))
    output = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        output[match.group(1)] = SCOPE + "\n\n" + text[match.end():end].strip()
    if tuple(output) != QUESTIONS:
        raise RuntimeError(f"question mismatch {tuple(output)}")
    return output


def controls(path):
    text = Path(path).read_text()
    matches = list(re.finditer(r"^## (RB-\d{2})$", text, re.M))
    output = {}
    guards = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else text.find("\n## Dimension anchors", match.end())
        body = text[match.end():end]
        items = []
        for item in re.split(r"(?m)^\d+\. ", body)[1:]:
            items.append(" ".join(re.split(r"(?m)^Critical guard", item, maxsplit=1)[0].strip().split()))
        if len(items) != 8:
            raise RuntimeError(f"{match.group(1)} item count")
        guard_match = re.search(r"(?ms)^Critical guard:\s*(.+)$", body)
        if not guard_match:
            raise RuntimeError(f"{match.group(1)} guard missing")
        output[match.group(1)] = items
        guards[match.group(1)] = " ".join(guard_match.group(1).strip().split())
    if tuple(guards) != QUESTIONS:
        raise RuntimeError("guard coverage")
    return output, guards


def main():
    old = json.loads(OUT.read_text())
    if old.get("status") != "not_frozen":
        raise RuntimeError("already frozen")
    validation = json.loads((HERE / "preflight/material-validation-v1.json").read_text())
    review = json.loads((HERE / "preflight/independent-material-review-v1/attempt-4/output.json").read_text())
    if validation["status"] != "pass" or review["status"] != "pass":
        raise RuntimeError("material gate failed")
    probes = [json.loads(line) for line in (HERE / "preflight/execution-probes-v1/manifest.jsonl").read_text().splitlines() if line]
    if len(probes) != 4 or any(probe["status"] != "pass" for probe in probes):
        raise RuntimeError("probe gate failed")

    schedule = {}
    primary = {condition: {label: 0 for label in LABELS} for condition in CONDITIONS}
    secondary = {condition: {label: 0 for label in LABELS} for condition in CONDITIONS}
    cells = [(lane, question) for lane in LANES for question in QUESTIONS]
    reversed_conditions = tuple(reversed(CONDITIONS))
    for index, (lane, question) in enumerate(cells):
        offset = index % 6
        order = CONDITIONS[offset:] + CONDITIONS[:offset]
        label_map = dict(zip(LABELS, order, strict=True))
        second_offset = (index + 2) % 6
        second_order = reversed_conditions[second_offset:] + reversed_conditions[:second_offset]
        second_map = dict(zip(LABELS, second_order, strict=True))
        schedule[f"{lane}:{question}"] = {"condition_order": list(order), "label_map": label_map, "second_label_map": second_map}
        for label, condition in label_map.items():
            primary[condition][label] += 1
        for label, condition in second_map.items():
            secondary[condition][label] += 1
    if any(max(values.values()) - min(values.values()) > 1 for values in primary.values()):
        raise RuntimeError("primary labels unbalanced")
    if any(max(values.values()) - min(values.values()) > 1 for values in secondary.values()):
        raise RuntimeError("second labels unbalanced")

    clean = sorted((HERE / "sources-v1/clean").glob("*.txt"))
    oracle = {question: HERE / "sources-v1/oracle" / f"{question}.txt" for question in QUESTIONS}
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
    packets = {"V": [], "VR": ["rules"], "VC": ["casebook"], "VP": ["playbook"], "VRP": ["rules", "playbook"], "VALL": ["rules", "casebook", "playbook"]}
    private = {HERE / "evaluator-controls-v1.md", HERE / "source-coverage-v1.md"}
    candidate = {HERE / "questions-v1.md", *oracle.values(), *aids.values(), *prompts.values()}
    if candidate & private:
        raise RuntimeError("private leak")
    files = [
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "questions-v1.md",
        HERE / "evaluator-controls-v1.md",
        *aids.values(),
        *prompts.values(),
        HERE / "fetch_official_sources_v1.py",
        HERE / "build_oracle_sources_v1.py",
        HERE / "validate_materials_v1.py",
        HERE / "run_material_review_v1.py",
        HERE / "run_execution_probes_v1.py",
        HERE / "run_vrp_stability_v1.py",
        Path(__file__),
        REPO / "experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py",
        HERE / "preflight/material-validation-v1.json",
        HERE / "preflight/independent-material-review-v1/attempt-4/output.json",
        HERE / "preflight/execution-probes-v1/manifest.jsonl",
        HERE / "sources-v1/clean-provenance-v1.json",
        *clean,
        *oracle.values(),
    ]
    files = list(dict.fromkeys(files))
    missing = [str(path) for path in files if not path.is_file()]
    if missing:
        raise RuntimeError(f"missing {missing}")
    items, guards = controls(HERE / "evaluator-controls-v1.md")
    frozen = {
        "schema_version": 1,
        "experiment_id": "oracle-vrp-stability-replication-v1",
        "title": "Oracle Verifier-Packet Stability Replication",
        "status": "frozen",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "User authorized a new full test with new questions and all required supporting work.",
        "models": MODELS,
        "judge": {
            "primary": {"model": "gpt-5.6-sol", "effort": "medium", "blind": True, "neutral_directory": True},
            "second_trigger": {"condition": "primary pooled top-two gap <= 0.5", "model": "gpt-5.6-sol", "effort": "high", "blind": True, "neutral_directory": True, "do_not_average": True},
        },
        "questions": sections(HERE / "questions-v1.md"),
        "checklists": items,
        "critical_guards": guards,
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
        "expected_calls": {"draft": 10, "verifier": 60, "revision": 60, "candidate_successes": 130, "primary_judge": 10, "triggered_second_judge": "0 or 10", "opus": 0},
        "preflight": {"oracle_coverage": "40/40", "critical_guards": "5/5 judge-visible and candidate-private", "candidate_evaluator_separation": True, "primary_label_balance": primary, "second_label_balance": secondary},
        "frozen_artifacts": {str(path.relative_to(REPO)): digest(path) for path in files},
    }
    OUT.write_text(json.dumps(frozen, indent=2) + "\n")
    print(json.dumps({"status": "FROZEN", "expected_calls": frozen["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()
