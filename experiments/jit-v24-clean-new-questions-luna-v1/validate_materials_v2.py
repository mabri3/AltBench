#!/usr/bin/env python3
"""Deterministic no-model validation of repaired v2 legal materials."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CLEAN = HERE / "source-build-v1/clean"
QUESTION_IDS = ("FC-18", "FC-13", "FC-17", "CX-17")


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def span(path: Path, start: int, end: int) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    if start < 1 or end < start or end > len(lines):
        raise ValueError(f"bad range {path}:{start}-{end}")
    return "\n".join(lines[start - 1 : end])


def main() -> None:
    checks: list[dict[str, object]] = []

    def check(name: str, passed: bool, detail: object) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    pools = load(HERE / "input/source-pool-manifest-v1.json")["sources"]
    pool_results = {row["id"]: digest(REPO / row["path"]) == row["sha256"] for row in pools}
    check("raw_source_pool_hashes", len(pool_results) == 3 and all(pool_results.values()), pool_results)

    selected_results = {}
    for row in load(HERE / "input/selected-source-manifest-v1.json")["sources"]:
        pool_path = REPO / row["source_pool_path"]
        raw_path = (HERE / "input" / row["raw_path"]).resolve()
        source = pool_path.read_text(encoding="utf-8")
        start = source.find(row["selection_start"])
        end = source.find(row["selection_end_exclusive"], start + 1)
        selected_results[row["id"]] = {
            "pool_hash": digest(pool_path) == row["source_pool_sha256"],
            "raw_hash": digest(raw_path) == row["raw_sha256"],
            "unique_boundaries": source.count(row["selection_start"]) == 1 and source.count(row["selection_end_exclusive"]) == 1,
            "exact_trimmed_span": start >= 0 and end > start and raw_path.read_text(encoding="utf-8") == source[start:end].strip() + "\n",
        }
    check("selected_sections_are_exact_raw_spans", len(selected_results) == 9 and all(all(row.values()) for row in selected_results.values()), selected_results)

    clean_rows = {row["id"]: row for row in load(HERE / "source-build-v1/source-manifest.json")["sources"]}
    clean_results = {source_id: digest(Path(row["clean_path"])) == row["clean_sha256"] and digest(Path(row["raw_path"])) == row["raw_sha256"] and Path(row["clean_path"]).stat().st_size > 0 for source_id, row in clean_rows.items()}
    check("clean_source_hashes", len(clean_results) == 9 and all(clean_results.values()), clean_results)

    units = {row["id"]: row for row in load(HERE / "candidate/authority-map-v2.json")["units"]}
    unit_results = {}
    for unit_id, row in units.items():
        path = Path(clean_rows[row["source_id"]]["clean_path"])
        unit_results[unit_id] = row["quote"] == span(path, row["start_line"], row["end_line"])
    check("atomic_authority_units_are_exact_clean_spans", len(units) == 50 and all(unit_results.values()), unit_results)
    repaired_ranges = {
        "frivolous_notice_complete": units["A2-FC13-FRIV-NOTICE-CONTENT"]["end_line"] == 196 and units["A2-FC13-FRIV-NOTICE-CONTENT"]["quote"].endswith("ture of such information."),
        "regb_reasons_option_complete": units["A2-CX17-REGB-REASONS-LATER"]["end_line"] == 48 and units["A2-CX17-REGB-REASONS-LATER"]["quote"].rstrip().endswith("tion."),
    }
    check("reviewed_cut_spans_repaired", all(repaired_ranges.values()), repaired_ranges)

    controls = load(HERE / "private/required-items-v2.json")["matters"]
    item_ids, guard_ids, referenced = set(), set(), set()
    control_results = {}
    for qid, matter in controls.items():
        rows = matter["items"] + matter["guards"]
        item_ids.update(row["id"] for row in matter["items"])
        guard_ids.update(row["id"] for row in matter["guards"])
        referenced.update(unit for row in rows for unit in row["authority_unit_ids"])
        control_results[qid] = {
            "item_text": all(row["proposition"].strip() for row in matter["items"]),
            "guard_text": all(row["text"].strip() for row in matter["guards"]),
            "all_mapped": all(row["authority_unit_ids"] and set(row["authority_unit_ids"]) <= set(units) for row in rows),
        }
    check("defined_and_mapped_control_universe", tuple(controls) == QUESTION_IDS and len(item_ids) == 30 and len(guard_ids) == 11 and referenced == set(units) and all(all(row.values()) for row in control_results.values()), {"items": len(item_ids), "guards": len(guard_ids), "unreferenced_units": sorted(set(units) - referenced), "matters": control_results})
    check("corrected_refurnishing_guard", next(row for row in controls["FC-18"]["guards"] if row["id"] == "FC18-G3")["authority_unit_ids"] == ["A2-FC18-REFURNISH"] and "reasonable procedures" in next(row for row in controls["FC-18"]["guards"] if row["id"] == "FC18-G3")["text"], next(row for row in controls["FC-18"]["guards"] if row["id"] == "FC18-G3"))

    questions = load(HERE / "input/questions.json")
    qrows = {row["id"]: row for row in questions["questions"]}
    clarified = "The higher score and its consumer report were not used, relied on, or considered in taking the adverse action. Only the lower score and its report were used in the denial."
    check("cx17_path_changing_fact_closed", clarified in qrows["CX-17"]["fixed_facts"], qrows["CX-17"]["fixed_facts"])
    readiness = (HERE / "input/question-readiness-v1.md").read_text(encoding="utf-8")
    check("fc17_subsection_corrected", "section 605A(h)(2)" in readiness and "§ 1681c-1(h)(2)" in readiness, True)

    coverage = load(HERE / "private/source-coverage-v2.json")
    coverage_results = {
        "question_hash": coverage["questions_sha256"] == digest(HERE / "input/questions.json"),
        "brief_hash": coverage["build_brief_sha256"] == digest(HERE / "input/build-brief.md"),
        "controls": coverage["matters"] == controls,
        "sources": coverage["candidate_sources"] == {source_id: row["clean_sha256"] for source_id, row in clean_rows.items()},
        "canonical_markdown": "Status: **pass**" in (HERE / "source-coverage-v1.md").read_text(encoding="utf-8"),
    }
    check("proposition_level_source_coverage", all(coverage_results.values()), coverage_results)

    oracle_manifest = {row["id"]: row for row in load(HERE / "oracle-v2/oracle-manifest.json")["matters"]}
    oracle_items, oracle_guards, oracle_results = set(), set(), {}
    for qid in QUESTION_IDS:
        index = load(HERE / f"oracle-v2/{qid}/index.json")
        rows = []
        for row in index["excerpts"]:
            source_path = Path(clean_rows[row["source_id"]]["clean_path"])
            excerpt_path = HERE / "oracle-v2" / qid / row["path"]
            oracle_items.update(row.get("required_item_ids", []))
            oracle_guards.update(row.get("guard_ids", []))
            rows.append({
                "exact": excerpt_path.read_text(encoding="utf-8") == span(source_path, row["start_line"], row["end_line"]),
                "excerpt_hash": digest(excerpt_path) == row["excerpt_sha256"],
                "clean_hash": digest(source_path) == row["clean_sha256"],
                "known_controls": set(row.get("required_item_ids", [])) <= item_ids and set(row.get("guard_ids", [])) <= guard_ids,
            })
        packet = HERE / "oracle-v2" / qid / "packet.md"
        oracle_results[qid] = rows
        check(f"oracle_packet_hash_{qid}", digest(packet) == oracle_manifest[qid]["packet_sha256"], oracle_manifest[qid])
    check("oracle_excerpts_are_exact_and_known", all(all(all(row.values()) for row in rows) for rows in oracle_results.values()), oracle_results)
    check("oracle_covers_every_item_and_guard", oracle_items == item_ids and oracle_guards == guard_ids, {"items": len(oracle_items), "guards": len(oracle_guards)})

    packet_index = load(HERE / "candidate/packet-index-v2.json")["packets"]
    packet_results = {}
    for packet in packet_index:
        paths = [HERE / path for path in packet["source_paths"]]
        if "line_selection" in packet:
            sel = packet["line_selection"]
            words = len(span(Path(clean_rows[sel["source_id"]]["clean_path"]), sel["start_line"], sel["end_line"]).split())
        else:
            words = sum(len(path.read_text(encoding="utf-8").split()) for path in paths)
        packet_results[packet["id"]] = {
            "paths": all(path.is_file() and path.resolve().parent == (HERE / "source-build-v1/clean").resolve() for path in paths),
            "sources": set(packet["source_ids"]) <= set(clean_rows),
            "questions": set(packet["question_ids"]) <= set(QUESTION_IDS),
            "units": set(packet["authority_unit_ids"]) <= set(units),
            "word_count": words == packet["word_count"],
            "budget": packet["word_count"] <= 4000 or bool(packet.get("budget_override")),
        }
    check("packet_index_and_budget_overrides", len(packet_results) == 10 and all(all(row.values()) for row in packet_results.values()), packet_results)

    question_packets = load(HERE / "candidate/question-packet-manifest-v1.json")["questions"]
    question_packet_results = {}
    for qid, row in question_packets.items():
        path, text = HERE / row["path"], (HERE / row["path"]).read_text(encoding="utf-8")
        question_packet_results[qid] = digest(path) == row["sha256"] and len(text) == row["characters"] and len(text.split()) == row["words"] and all((CLEAN / f"{source_id}.txt").read_text(encoding="utf-8").rstrip() in text for source_id in row["source_ids"])
    check("assembled_question_packets", tuple(question_packets) == QUESTION_IDS and all(question_packet_results.values()), question_packet_results)

    candidate_paths = [HERE / "input/questions.json", HERE / "candidate/packet-index-v2.json", HERE / "candidate/question-packet-manifest-v1.json", *sorted((HERE / "candidate/packets").glob("*.md"))]
    candidate_text = "\n".join(path.read_text(encoding="utf-8") for path in candidate_paths)
    private_markers = item_ids | guard_ids | {row["text"] for matter in controls.values() for row in matter["guards"]}
    leaks = sorted(marker for marker in private_markers if marker in candidate_text)
    check("candidate_private_separation", not leaks, leaks)

    legal_paths = [HERE / "candidate/authority-map-v2.json", HERE / "candidate/packet-index-v2.json", HERE / "private/required-items-v2.json", HERE / "private/source-coverage-v2.json", HERE / "private/oracle-selections-v2.json", *sorted((HERE / "candidate/packets").glob("*.md")), *sorted((HERE / "oracle-v2").rglob("*.txt"))]
    placeholders = {str(path.relative_to(HERE)): re.findall(r"\b(?:TODO|TBD|PLACEHOLDER)\b", path.read_text(encoding="utf-8", errors="ignore"), re.I) for path in legal_paths}
    placeholders = {path: values for path, values in placeholders.items() if values}
    check("no_legal_material_placeholders", not placeholders, placeholders)

    result = {"schema_version": 2, "status": "pass" if all(row["passed"] for row in checks) else "fail", "applicable_checks": "Clean official sources, atomic authority, proposition and guard coverage, exact private oracle, packet budget, and candidate/private separation. Authored-aid validators do not apply because authored aids are forbidden.", "checks": checks}
    output = HERE / "validation/preprocessing-validation-v2.json"
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "checks": len(checks)}, indent=2))
    if result["status"] != "pass":
        raise SystemExit("failed: " + ", ".join(row["name"] for row in checks if not row["passed"]))


if __name__ == "__main__":
    main()
