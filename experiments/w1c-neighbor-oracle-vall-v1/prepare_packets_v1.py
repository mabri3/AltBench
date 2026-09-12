#!/usr/bin/env python3
"""Assemble and validate question-specific Oracle VALL packets.

This script reuses frozen official clean sections and the teaching-aid portion
of the matching Wave 1C seed VALL packet. It never copies private evaluator
text into candidate packets.
"""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import subprocess
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ORACLE_BUILDER = ROOT / ".agents/skills/build-legal-aids/scripts/build_oracle_sources.py"
TEACHING_MARKER = "# TEACHING AIDS — NOT LEGAL AUTHORITY"

FAMILIES = {
    "denial": {
        "questions": ROOT / "experiments/w1c-denial-derived-neighbor-prompt-loop-v1/v2/input/questions.json",
        "derivations": ROOT / "experiments/w1c-denial-derived-neighbor-prompt-loop-v1/v2/private/derivation-manifest.json",
        "references": ROOT / "experiments/w1c-denial-derived-neighbor-prompt-loop-v1/v2/private/reference-records",
        "draft_manifest": ROOT / "experiments/w1c-denial-derived-neighbor-prompt-loop-v1/v2/draft-manifest-v1.json",
        "vall": ROOT / "experiments/fcra-wave-1c-combined-vall-v2/packets/W1C-DENIAL.md",
    },
    "counteroffer": {
        "questions": ROOT / "experiments/w1c-counteroffer-derived-neighbor-prompt-loop-v1/v2/input/questions.json",
        "derivations": ROOT / "experiments/w1c-counteroffer-derived-neighbor-prompt-loop-v1/v2/private/derivation-manifest.json",
        "references": ROOT / "experiments/w1c-counteroffer-derived-neighbor-prompt-loop-v1/v2/private/reference-records",
        "draft_manifest": ROOT / "experiments/w1c-counteroffer-derived-neighbor-prompt-loop-v1/v2/draft-manifest-v1.json",
        "vall": ROOT / "experiments/fcra-wave-1c-combined-vall-v2/packets/W1C-COUNTEROFFER.md",
    },
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def record(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(text),
        "words": len(text.split()),
    }


def source_rows() -> list[dict[str, Any]]:
    config = load(ROOT / "experiments/w1c-denial-derived-neighbor-prompt-loop-v1/v2/input/seed-config-v1.json")
    rows = []
    for item in config["authority_units"]:
        path = ROOT / item["path"]
        rows.append(
            {
                "id": item["id"],
                "citation": item["citation"],
                "clean_path": str(path.resolve()),
                "clean_sha256": digest(path),
                "clean_lines": len(path.read_text(encoding="utf-8").splitlines()),
                "provenance_path": item["path"],
                "provenance_status": "reused frozen official clean section",
            }
        )
    if [row["id"] for row in rows] != [f"FULL{number:02d}" for number in range(1, 14)]:
        raise RuntimeError("unexpected official source inventory")
    return rows


def main() -> int:
    for path in (HERE / "oracle-v1", HERE / "candidate", HERE / "validation"):
        if path.exists():
            raise RuntimeError(f"refusing to overwrite prepared path: {path}")

    public_questions: list[dict[str, Any]] = []
    schedule: list[dict[str, str]] = []
    references: dict[str, dict[str, Any]] = {}
    drafts: dict[str, dict[str, Any]] = {}
    family_for: dict[str, str] = {}
    input_hashes: dict[str, str] = {}

    for family, paths in FAMILIES.items():
        question_file = paths["questions"]
        derivation_file = paths["derivations"]
        draft_manifest_file = paths["draft_manifest"]
        input_hashes[str(question_file.relative_to(ROOT))] = digest(question_file)
        input_hashes[str(derivation_file.relative_to(ROOT))] = digest(derivation_file)
        input_hashes[str(draft_manifest_file.relative_to(ROOT))] = digest(draft_manifest_file)
        questions = load(question_file)["questions"]
        derivations = {row["id"]: row for row in load(derivation_file)["questions"]}
        draft_manifest = load(draft_manifest_file)["drafts"]
        for question in questions:
            qid = question["id"]
            public_questions.append(question)
            schedule.append({"question_id": qid, "family": family, "split": derivations[qid]["split"]})
            family_for[qid] = family
            reference_path = paths["references"] / f"{qid}.json"
            value = load(reference_path)
            if value["question_id"] != qid or value["review_status"] != "experimental_coverage_only":
                raise RuntimeError(f"unexpected reference identity or status: {qid}")
            references[qid] = {**value, "_path": reference_path}
            draft = draft_manifest[qid]
            draft_path = ROOT / draft["answer"]["path"]
            if digest(draft_path) != draft["answer"]["sha256"]:
                raise RuntimeError(f"draft hash mismatch: {qid}")
            drafts[qid] = {**draft, "answer": record(draft_path)}

    input_dir = HERE / "input"
    input_dir.mkdir(parents=True, exist_ok=True)
    write_json(input_dir / "questions.json", {"schema_version": 1, "questions": public_questions})
    write_json(input_dir / "question-schedule-v1.json", {"schema_version": 1, "questions": schedule})
    write_json(input_dir / "draft-records-v1.json", {"schema_version": 1, "drafts": drafts})

    sources = source_rows()
    source_by_id = {row["id"]: row for row in sources}
    source_manifest = {"schema_version": 1, "sources": sources}
    write_json(input_dir / "source-manifest-v1.json", source_manifest)

    selections = []
    coverage_rows = []
    for question in public_questions:
        qid = question["id"]
        reference = references[qid]
        controls = {row["id"]: row for row in [*reference["items"], *reference["guards"]]}
        coverage = {row["control_id"]: row for row in reference["source_coverage"]}
        if set(controls) != set(coverage):
            raise RuntimeError(f"incomplete control coverage: {qid}")
        selected_ids = sorted({sid for row in coverage.values() for sid in row["authority_ids"]})
        units = []
        for source_id in selected_ids:
            item_ids = sorted(
                control_id
                for control_id, row in coverage.items()
                if source_id in row["authority_ids"] and control_id in {item["id"] for item in reference["items"]}
            )
            guard_ids = sorted(
                control_id
                for control_id, row in coverage.items()
                if source_id in row["authority_ids"] and control_id in {item["id"] for item in reference["guards"]}
            )
            units.append(
                {
                    "source_id": source_id,
                    "start_line": 1,
                    "end_line": source_by_id[source_id]["clean_lines"],
                    "required_item_ids": item_ids,
                    "guard_ids": guard_ids,
                }
            )
        selections.append({"id": qid, "units": units})
        for control_id, row in coverage.items():
            coverage_rows.append(
                {
                    "question_id": qid,
                    "control_id": control_id,
                    "legal_proposition": controls[control_id].get("proposition", controls[control_id].get("text", controls[control_id].get("guard", ""))),
                    "authority_ids": row["authority_ids"],
                    "rationale": row["rationale"],
                }
            )
    write_json(HERE / "private/oracle-selections-v1.json", {"schema_version": 1, "matters": selections})

    subprocess.run(
        [
            "python3",
            str(ORACLE_BUILDER),
            "--source-manifest",
            str(input_dir / "source-manifest-v1.json"),
            "--selections",
            str(HERE / "private/oracle-selections-v1.json"),
            "--output",
            str(HERE / "oracle-v1"),
        ],
        cwd=ROOT,
        check=True,
    )

    teaching_records: dict[str, dict[str, Any]] = {}
    teaching_dir = HERE / "candidate/teaching"
    teaching_dir.mkdir(parents=True)
    for family, paths in FAMILIES.items():
        vall_text = paths["vall"].read_text(encoding="utf-8")
        if TEACHING_MARKER not in vall_text:
            raise RuntimeError(f"teaching marker missing: {paths['vall']}")
        teaching_text = vall_text[vall_text.index(TEACHING_MARKER) :].rstrip() + "\n"
        target = teaching_dir / f"{family}.md"
        target.write_text(teaching_text, encoding="utf-8")
        teaching_records[family] = {
            **record(target),
            "source_path": str(paths["vall"].relative_to(ROOT)),
            "source_sha256": digest(paths["vall"]),
            "derivation": "byte-exact suffix beginning at the frozen teaching marker",
        }

    packet_records: dict[str, dict[str, Any]] = {}
    packet_dir = HERE / "candidate/packets"
    packet_dir.mkdir(parents=True)
    for question in public_questions:
        qid = question["id"]
        family = family_for[qid]
        oracle_path = HERE / "oracle-v1" / qid / "packet.md"
        teaching_path = ROOT / teaching_records[family]["path"]
        packet_text = (
            f"# {qid} — Oracle VALL Candidate Packet\n\n"
            "Official authority controls. Teaching aids are not legal authority.\n\n"
            + oracle_path.read_text(encoding="utf-8").rstrip()
            + "\n\n"
            + teaching_path.read_text(encoding="utf-8").rstrip()
            + "\n"
        )
        target = packet_dir / f"{qid}.md"
        target.write_text(packet_text, encoding="utf-8")
        packet_records[qid] = {
            **record(target),
            "family": family,
            "oracle": record(oracle_path),
            "teaching": teaching_records[family],
        }

    leakage_findings = []
    source_checks = []
    for question in public_questions:
        qid = question["id"]
        packet_path = ROOT / packet_records[qid]["path"]
        text = packet_path.read_text(encoding="utf-8")
        reference = references[qid]
        forbidden = {
            "question_text": question["question"],
            "reference_answer": reference["reference_answer"],
            **{f"control:{row['id']}": row.get("proposition", row.get("text", row.get("guard", ""))) for row in [*reference["items"], *reference["guards"]]},
        }
        hits = [name for name, value in forbidden.items() if value and value in text]
        leakage_findings.append({"question_id": qid, "passed": not hits, "hits": hits})
        selected_ids = {unit["source_id"] for item in selections if item["id"] == qid for unit in item["units"]}
        covered_ids = {sid for row in reference["source_coverage"] for sid in row["authority_ids"]}
        source_checks.append(
            {
                "question_id": qid,
                "review_status": reference["review_status"],
                "control_coverage_complete": {row["id"] for row in [*reference["items"], *reference["guards"]]} == {row["control_id"] for row in reference["source_coverage"]},
                "authority_selection_complete": selected_ids == covered_ids,
                "source_gaps_preserved": list(reference["source_gaps"]),
            }
        )

    questions_hash = digest(input_dir / "questions.json")
    build_brief_hash = digest(input_dir / "build-brief.md")
    validation = {
        "schema_version": 1,
        "status": "pass" if all(row["passed"] for row in leakage_findings) and all(row["control_coverage_complete"] and row["authority_selection_complete"] for row in source_checks) else "fail",
        "questions_sha256": questions_hash,
        "build_brief_sha256": build_brief_hash,
        "source_checks": source_checks,
        "candidate_leakage_checks": leakage_findings,
        "teaching_records": teaching_records,
        "packet_records": packet_records,
        "input_source_hashes": input_hashes,
        "claim_boundary": "experimental coverage-only; no new external or lawyer legal review",
    }
    write_json(HERE / "validation/packet-preflight-v1.json", validation)
    if validation["status"] != "pass":
        raise RuntimeError("packet preflight failed")

    lines = [
        "# Wave 1C Near-Neighbor Oracle VALL Forward Test — Source Coverage, Version 1",
        "",
        "Status: **pass; experimental coverage-only**",
        "",
        "Every frozen item and guard maps to one or more exact official source sections in the candidate packet. The evaluator adds no law outside those candidate-visible sections. Declared source gaps remain limits on the answer and judge.",
        "",
        "| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for row in coverage_rows:
        qid = row["question_id"]
        exact = "; ".join(f"{sid} lines 1-{source_by_id[sid]['clean_lines']}" for sid in row["authority_ids"])
        proposition = row["legal_proposition"].replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {qid} | {row['control_id']} | {proposition} | `candidate/packets/{qid}.md` | {exact} | yes | no | covered |")
    lines.extend(
        [
            "",
            "## Candidate packet leakage check",
            "",
            "- [x] No derived question text. Public question IDs are permitted for traceability.",
            "- [x] No private reference answer.",
            "- [x] No private required-item or critical-guard text.",
            "- [x] Teaching material is a byte-derived suffix of the matching frozen seed VALL packet.",
            "",
            "## Gate",
            "",
            "Status: **pass**. The run may freeze. The generated questions and evaluator controls remain `experimental_coverage_only`; this gate does not make them lawyer-reviewed legal truth.",
        ]
    )
    (HERE / "source-coverage-v1.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    write_json(
        HERE / "candidate/packet-manifest-v1.json",
        {
            "schema_version": 1,
            "status": "ready",
            "questions_sha256": questions_hash,
            "build_brief_sha256": build_brief_hash,
            "packets": packet_records,
        },
    )
    print(json.dumps({"status": "PASS", "questions": len(public_questions), "packets": len(packet_records)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
