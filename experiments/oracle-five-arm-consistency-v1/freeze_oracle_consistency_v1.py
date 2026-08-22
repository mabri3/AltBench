"""Freeze the oracle-only five-arm consistency replication."""

from __future__ import annotations

from datetime import UTC, datetime
from hashlib import sha256
import json
from pathlib import Path
import re


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "freeze-manifest-v1.json"
QUESTIONS = tuple(f"RB-{number:02d}" for number in range(6, 11))
LANES = ("luna", "gemini")
ARMS = ("V", "VR", "VC", "VP", "VALL")
CONDITIONS = tuple(f"oracle:{arm}" for arm in ARMS)
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDE")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {
        "provider": "antigravity",
        "model": "gemini-3.7-flash-medium",
        "effort": "medium",
    },
}
SCOPE = (
    "Scope: Apply only the supplied current Regulation B authority. Do not "
    "analyze other federal or state law. Treat product controls not stated as "
    "legal requirements as prudent recommendations."
)


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, object]:
    return {
        "path": str(path.relative_to(REPO)),
        "sha256": digest(path),
        "bytes": path.stat().st_size,
    }


def sections(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## (RB-(?:0[6-9]|10))(?:\s+—.*)?$", text, flags=re.MULTILINE))
    result: dict[str, str] = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        result[match.group(1)] = f"{SCOPE}\n\n{text[match.end():end].strip()}"
    if tuple(result) != QUESTIONS:
        raise RuntimeError(f"question section mismatch: {tuple(result)}")
    return result


def checklists(path: Path) -> dict[str, list[str]]:
    text = path.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## (RB-(?:0[6-9]|10))$", text, flags=re.MULTILINE))
    result: dict[str, list[str]] = {}
    for index, match in enumerate(matches):
        end = (
            matches[index + 1].start()
            if index + 1 < len(matches)
            else text.find("\n## Dimension anchors", match.end())
        )
        if end < 0:
            end = len(text)
        body = text[match.end():end]
        items: list[str] = []
        for item in re.split(r"(?m)^\d+\. ", body)[1:]:
            item = re.split(r"(?m)^Critical guard", item, maxsplit=1)[0]
            items.append(" ".join(item.strip().split()))
        if len(items) != 8:
            raise RuntimeError(f"{match.group(1)} has {len(items)} checklist items")
        result[match.group(1)] = items
    return result


def main() -> None:
    existing = json.loads(OUT.read_text(encoding="utf-8"))
    if existing.get("status") != "not_frozen":
        run_started = (HERE / "run-v1").exists() or any(
            (HERE / f"candidate-manifest-{lane}-v1.jsonl").exists() for lane in LANES
        )
        if existing.get("status") != "frozen" or run_started:
            raise RuntimeError("freeze manifest already populated or execution started")

    validation = json.loads(
        (HERE / "preflight/material-validation-v1.json").read_text(encoding="utf-8")
    )
    review = json.loads(
        (HERE / "preflight/independent-material-review-v1/attempt-2/output.json").read_text(
            encoding="utf-8"
        )
    )
    if validation.get("status") != "pass" or review.get("status") != "pass":
        raise RuntimeError("material gate has not passed")

    probes = [
        json.loads(line)
        for line in (HERE / "preflight/execution-probes-v1/manifest.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.strip()
    ]
    if len(probes) != 4 or any(item.get("status") != "pass" for item in probes):
        raise RuntimeError("execution probes have not passed exactly once")
    if [item["kind"] for item in probes].count("candidate_model_probe") != 2:
        raise RuntimeError("candidate probe count mismatch")
    if [item["kind"] for item in probes].count("judge_schema_probe") != 2:
        raise RuntimeError("judge probe count mismatch")

    question_text = sections(HERE / "questions-v1.md")
    item_text = checklists(HERE / "evaluator-controls-v1.md")
    schedule: dict[str, object] = {}
    primary_positions = {condition: {label: 0 for label in LABELS} for condition in CONDITIONS}
    second_positions = {condition: {label: 0 for label in LABELS} for condition in CONDITIONS}
    cells = [(lane, question) for lane in LANES for question in QUESTIONS]
    reversed_conditions = tuple(reversed(CONDITIONS))
    for index, (lane, question) in enumerate(cells):
        offset = index % len(CONDITIONS)
        order = CONDITIONS[offset:] + CONDITIONS[:offset]
        mapping = dict(zip(LABELS, order, strict=True))
        second_offset = (index + 2) % len(CONDITIONS)
        second_order = (
            reversed_conditions[second_offset:] + reversed_conditions[:second_offset]
        )
        second_mapping = dict(zip(LABELS, second_order, strict=True))
        schedule[f"{lane}:{question}"] = {
            "offset": offset,
            "condition_order": list(order),
            "label_map": mapping,
            "second_offset": second_offset,
            "second_label_map": second_mapping,
        }
        for label, condition in mapping.items():
            primary_positions[condition][label] += 1
        for label, condition in second_mapping.items():
            second_positions[condition][label] += 1
    if any(set(counts.values()) != {2} for counts in primary_positions.values()):
        raise RuntimeError("primary five-way labels are not balanced")
    if any(set(counts.values()) != {2} for counts in second_positions.values()):
        raise RuntimeError("second five-way labels are not balanced")

    clean_paths = [
        HERE / "sources-v1/clean" / name
        for name in ("1002.2.txt", "1002.4.txt", "1002.6.txt", "1002.9.txt")
    ]
    oracle_paths = {
        question: HERE / "sources-v1/oracle" / f"{question}.txt" for question in QUESTIONS
    }
    aid_paths = {
        "rules": HERE / "rules-v1.md",
        "casebook": HERE / "casebook-v1.md",
        "playbook": HERE / "playbook-v1.md",
    }
    packets = {
        "V": [],
        "VR": ["rules"],
        "VC": ["casebook"],
        "VP": ["playbook"],
        "VALL": ["rules", "casebook", "playbook"],
    }
    prompt_paths = {
        "core": REPO / "prompts/core.md",
        "draft": HERE / "draft-prompt-v1.md",
        "verifier": HERE / "verifier-prompt-v1.md",
        "revision": HERE / "revision-prompt-v1.md",
        "audit": HERE / "audit-instructions-v1.md",
        "topics": HERE / "verifier-topics-v1.md",
        "answer_schema": REPO / "experiments/reg-b-casebook/answer-only-schema-v1.json",
    }
    candidate_packet_paths = {
        HERE / "questions-v1.md",
        *oracle_paths.values(),
        *aid_paths.values(),
        *prompt_paths.values(),
    }
    prohibited = {HERE / "evaluator-controls-v1.md", HERE / "source-coverage-v1.md"}
    if candidate_packet_paths & prohibited:
        raise RuntimeError("private evaluator material leaked into candidate packet")

    review_paths = [
        HERE / "preflight/independent-material-review-v1" / f"attempt-{attempt}" / name
        for attempt in (1, 2)
        for name in ("input.txt", "schema.json", "output.json", "result.json")
    ]
    artifact_paths = [
        HERE / "README.md",
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "material-review-v1.md",
        HERE / "questions-v1.md",
        HERE / "evaluator-controls-v1.md",
        *aid_paths.values(),
        *[path for key, path in prompt_paths.items() if key != "core" and key != "answer_schema"],
        HERE / "fetch_official_sources_v1.py",
        HERE / "build_oracle_sources_v1.py",
        HERE / "validate_materials_v1.py",
        HERE / "run_material_review_v1.py",
        HERE / "run_execution_probes_v1.py",
        HERE / "run_oracle_consistency_v1.py",
        HERE / "run_second_judge_v1.py",
        HERE / "analyze_oracle_consistency_v1.py",
        Path(__file__),
        REPO / "experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py",
        *prompt_paths.values(),
        HERE / "preflight/material-validation-v1.json",
        *review_paths,
        HERE / "preflight/execution-probes-v1/manifest.jsonl",
        HERE / "sources-v1/clean-provenance-v1.json",
        *clean_paths,
        *oracle_paths.values(),
    ]
    artifact_paths = list(dict.fromkeys(artifact_paths))
    missing = [str(path) for path in artifact_paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"freeze artifacts missing: {missing}")

    frozen = {
        "schema_version": 1,
        "experiment_id": "oracle-five-arm-consistency-v1",
        "title": "Oracle Five-Arm Consistency Replication",
        "status": "frozen",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "On 2026-08-19 the user directed execution of the proposed oracle-only V/VR/VC/VP/VALL replication with complete material review first.",
        "models": MODELS,
        "judge": {
            "primary": {
                "provider": "chatgpt",
                "model": "gpt-5.6-sol",
                "effort": "medium",
                "blind": True,
                "neutral_directory": True,
            },
            "second_trigger": {
                "condition": "primary pooled top-two absolute aggregate gap <= 0.5",
                "provider": "chatgpt",
                "model": "gpt-5.6-sol",
                "effort": "high",
                "blind": True,
                "neutral_directory": True,
                "do_not_average": True,
            },
        },
        "questions": question_text,
        "checklists": item_text,
        "doses": {"oracle": {question: record(path) for question, path in oracle_paths.items()}},
        "clean_source_library": [record(path) for path in clean_paths],
        "aids": {name: record(path) for name, path in aid_paths.items()},
        "packets": packets,
        "conditions": list(CONDITIONS),
        "labels": list(LABELS),
        "schedule": schedule,
        "prompts": {name: record(path) for name, path in prompt_paths.items()},
        "candidate_packet_paths": sorted(
            str(path.relative_to(REPO)) for path in candidate_packet_paths
        ),
        "private_evaluator_paths": sorted(str(path.relative_to(REPO)) for path in prohibited),
        "retry": {
            "technical_attempts": 3,
            "delayed_recovery_attempts": 1,
            "preserve_usable_text": True,
        },
        "expected_calls": {
            "draft": 10,
            "verifier": 50,
            "revision": 50,
            "candidate_successes": 110,
            "primary_judge": 10,
            "triggered_second_judge": "0 or 10",
            "opus": 0,
        },
        "preflight": {
            "material_validation": record(HERE / "preflight/material-validation-v1.json"),
            "independent_material_review": record(
                HERE / "preflight/independent-material-review-v1/attempt-2/output.json"
            ),
            "execution_probes": record(HERE / "preflight/execution-probes-v1/manifest.jsonl"),
            "oracle_coverage": "40/40",
            "candidate_evaluator_separation": True,
            "primary_label_balance": primary_positions,
            "second_label_balance": second_positions,
        },
        "frozen_artifacts": {
            str(path.relative_to(REPO)): digest(path) for path in artifact_paths
        },
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "status": "FROZEN",
                "manifest": str(OUT.relative_to(REPO)),
                "expected_calls": frozen["expected_calls"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
