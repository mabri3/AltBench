"""Freeze the answerable-now clean/oracle five-arm transfer experiment."""

from __future__ import annotations

from datetime import UTC, datetime
from hashlib import sha256
import json
from pathlib import Path
import re


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "freeze-manifest-v1.json"
QUESTIONS = tuple(f"RB-0{i}" for i in range(1, 6))
LANES = ("luna", "gemini")
DOSES = ("clean", "oracle")
ARMS = ("V", "VR", "VC", "VP", "VALL")
CONDITIONS = tuple(f"{dose}:{arm}" for dose in DOSES for arm in ARMS)
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDEFGHIJ")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
}
SCOPE = (
    "Scope: Apply only the supplied Regulation B authority. Fair Credit "
    "Reporting Act analysis is outside this experiment's scope and is not "
    "requested or evaluated."
)


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, object]:
    return {"path": str(path.relative_to(REPO)), "sha256": digest(path), "bytes": path.stat().st_size}


def sections(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## (RB-0[1-5])(?:\s+—.*)?$", text, flags=re.MULTILINE))
    result: dict[str, str] = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        result[match.group(1)] = f"{SCOPE}\n\n{text[match.end() : end].strip()}"
    if tuple(result) != QUESTIONS:
        raise RuntimeError(f"question section mismatch: {tuple(result)}")
    return result


def checklists(path: Path) -> dict[str, list[str]]:
    text = path.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## (RB-0[1-5])$", text, flags=re.MULTILINE))
    result: dict[str, list[str]] = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else text.find("\n## Dimension anchors", match.end())
        if end < 0:
            end = len(text)
        body = text[match.end() : end]
        items: list[str] = []
        for item in re.split(r"(?m)^\d+\. ", body)[1:]:
            item = re.split(r"(?m)^Critical guard", item, maxsplit=1)[0]
            items.append(" ".join(item.strip().split()))
        if len(items) != 8:
            raise RuntimeError(f"{match.group(1)} has {len(items)} checklist items")
        result[match.group(1)] = items
    return result


def main() -> None:
    if OUT.exists():
        existing = OUT.read_text(encoding="utf-8").strip()
        if existing not in {"", "{}"}:
            initialized = json.loads(existing)
            if initialized.get("status") != "not_frozen":
                raise RuntimeError("freeze manifest already populated")

    material_validation = json.loads((HERE / "preflight/material-validation-v1.json").read_text(encoding="utf-8"))
    material_review = json.loads((HERE / "preflight/independent-material-review-v1/attempt-7/output.json").read_text(encoding="utf-8"))
    if material_validation.get("status") != "pass" or material_review.get("status") != "pass":
        raise RuntimeError("material gate has not passed")

    probe_records = [
        json.loads(line)
        for line in (HERE / "preflight/execution-probes-v2/manifest.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if len(probe_records) != 3 or any(item.get("status") != "pass" for item in probe_records):
        raise RuntimeError("execution probes have not passed")
    if {item["kind"] for item in probe_records} != {"candidate_model_probe", "judge_schema_probe"}:
        raise RuntimeError("unexpected probe kinds")

    question_text = sections(HERE / "questions-v1.md")
    item_text = checklists(HERE / "evaluator-controls-v1.md")
    schedule: dict[str, object] = {}
    label_positions = {condition: {label: 0 for label in LABELS} for condition in CONDITIONS}
    for offset, (lane, question) in enumerate((lane, question) for lane in LANES for question in QUESTIONS):
        order = CONDITIONS[offset:] + CONDITIONS[:offset]
        mapping = dict(zip(LABELS, order, strict=True))
        schedule[f"{lane}:{question}"] = {"offset": offset, "condition_order": list(order), "label_map": mapping}
        for label, condition in mapping.items():
            label_positions[condition][label] += 1
    if any(set(counts.values()) != {1} for counts in label_positions.values()):
        raise RuntimeError("ten-way labels are not perfectly balanced")

    clean_paths = [HERE / "sources-v1/clean" / name for name in ("1002.2.txt", "1002.9.txt", "1002.12.txt", "appendix-c.txt")]
    oracle_paths = {question: HERE / "sources-v1/oracle" / f"{question}.txt" for question in QUESTIONS}
    aid_paths = {"rules": HERE / "rules-v1.md", "casebook": HERE / "casebook-v1.md", "playbook": HERE / "playbook-v1.md"}
    packets = {"V": [], "VR": ["rules"], "VC": ["casebook"], "VP": ["playbook"], "VALL": ["rules", "casebook", "playbook"]}

    candidate_packet_paths = {
        HERE / "questions-v1.md",
        *clean_paths,
        *oracle_paths.values(),
        *aid_paths.values(),
        HERE / "draft-prompt-v1.md",
        HERE / "verifier-prompt-v1.md",
        HERE / "revision-prompt-v1.md",
        HERE / "audit-instructions-v1.md",
        HERE / "verifier-topics-v1.md",
        REPO / "prompts/core.md",
    }
    prohibited = {HERE / "evaluator-controls-v1.md", HERE / "source-coverage-v1.md"}
    if candidate_packet_paths & prohibited:
        raise RuntimeError("private evaluator material leaked into candidate packet")

    artifact_paths = [
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "material-review-v1.md",
        HERE / "questions-v1.md",
        HERE / "evaluator-controls-v1.md",
        HERE / "rules-v1.md",
        HERE / "casebook-v1.md",
        HERE / "playbook-v1.md",
        HERE / "draft-prompt-v1.md",
        HERE / "verifier-prompt-v1.md",
        HERE / "revision-prompt-v1.md",
        HERE / "audit-instructions-v1.md",
        HERE / "verifier-topics-v1.md",
        HERE / "build_oracle_sources_v1.py",
        HERE / "fetch_official_sources_v1.py",
        HERE / "validate_materials_v1.py",
        HERE / "run_material_review_v1.py",
        HERE / "run_execution_probes_v1.py",
        HERE / "run_answerable_now_v1.py",
        HERE / "analyze_answerable_now_v1.py",
        Path(__file__),
        REPO / "prompts/core.md",
        REPO / "experiments/reg-b-casebook/answer-only-schema-v1.json",
        HERE / "preflight/material-validation-v1.json",
        HERE / "preflight/independent-material-review-v1/attempt-7/output.json",
        HERE / "preflight/independent-material-review-v1/attempt-7/result.json",
        HERE / "preflight/independent-material-review-v1/attempt-7/input.txt",
        HERE / "preflight/independent-material-review-v1/attempt-7/schema.json",
        HERE / "preflight/execution-probes-v2/manifest.jsonl",
        HERE / "sources-v1/clean-provenance-v1.json",
        *clean_paths,
        *oracle_paths.values(),
    ]
    missing = [str(path) for path in artifact_paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"freeze artifacts missing: {missing}")

    frozen = {
        "schema_version": 1,
        "experiment_id": "answerable-now-verifier-aids-transfer-v1",
        "title": "Answerable-Now Verifier and Teaching-Aids Transfer",
        "status": "frozen",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "On 2026-08-19 the user directed creation, full material checking, and execution of all five aid conditions under clean and oracle authority for Luna and Gemini.",
        "models": MODELS,
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium", "blind": True, "neutral_directory": True},
        "questions": question_text,
        "checklists": item_text,
        "doses": {
            "clean": [record(path) for path in clean_paths],
            "oracle": {question: record(path) for question, path in oracle_paths.items()},
        },
        "aids": {name: record(path) for name, path in aid_paths.items()},
        "packets": packets,
        "conditions": list(CONDITIONS),
        "labels": list(LABELS),
        "schedule": schedule,
        "prompts": {
            "core": record(REPO / "prompts/core.md"),
            "draft": record(HERE / "draft-prompt-v1.md"),
            "verifier": record(HERE / "verifier-prompt-v1.md"),
            "revision": record(HERE / "revision-prompt-v1.md"),
            "audit": record(HERE / "audit-instructions-v1.md"),
            "topics": record(HERE / "verifier-topics-v1.md"),
            "answer_schema": record(REPO / "experiments/reg-b-casebook/answer-only-schema-v1.json"),
        },
        "candidate_packet_paths": sorted(str(path.relative_to(REPO)) for path in candidate_packet_paths),
        "private_evaluator_paths": sorted(str(path.relative_to(REPO)) for path in prohibited),
        "retry": {"technical_attempts": 3, "delayed_recovery_attempts": 1, "preserve_usable_text": True},
        "expected_calls": {"draft": 10, "verifier": 100, "revision": 100, "candidate_successes": 210, "judge": 10, "opus": 0},
        "preflight": {
            "material_validation": record(HERE / "preflight/material-validation-v1.json"),
            "independent_material_review": record(HERE / "preflight/independent-material-review-v1/attempt-7/output.json"),
            "execution_probes": record(HERE / "preflight/execution-probes-v2/manifest.jsonl"),
            "clean_coverage": "40/40",
            "oracle_coverage": "40/40",
            "candidate_evaluator_separation": True,
            "balanced_labels": True,
        },
        "frozen_artifacts": {str(path.relative_to(REPO)): digest(path) for path in artifact_paths},
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "manifest": str(OUT.relative_to(REPO)), "expected_calls": frozen["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()
