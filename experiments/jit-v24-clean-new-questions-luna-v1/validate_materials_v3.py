#!/usr/bin/env python3
"""Deterministic no-model validation of final version-3 legal materials."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
QUESTIONS = ("FC-18", "FC-13", "FC-17", "CX-17")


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
    checks = []

    def check(name: str, passed: bool, detail: object) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    pool_rows = load(HERE / "input/source-pool-manifest-v1.json")["sources"]
    pools = {row["id"]: digest(REPO / row["path"]) == row["sha256"] for row in pool_rows}
    check("raw_pool_hashes", len(pools) == 3 and all(pools.values()), pools)
    selected = {}
    for row in load(HERE / "input/selected-source-manifest-v1.json")["sources"]:
        pool_path = REPO / row["source_pool_path"]
        raw_path = (HERE / "input" / row["raw_path"]).resolve()
        text = pool_path.read_text(encoding="utf-8")
        start, end = text.find(row["selection_start"]), text.find(row["selection_end_exclusive"], text.find(row["selection_start"]) + 1)
        selected[row["id"]] = digest(pool_path) == row["source_pool_sha256"] and digest(raw_path) == row["raw_sha256"] and text.count(row["selection_start"]) == 1 and text.count(row["selection_end_exclusive"]) == 1 and raw_path.read_text(encoding="utf-8") == text[start:end].strip() + "\n"
    check("exact_selected_raw_sections", len(selected) == 9 and all(selected.values()), selected)

    clean = {row["id"]: row for row in load(HERE / "source-build-v1/source-manifest.json")["sources"]}
    clean_results = {source_id: digest(Path(row["clean_path"])) == row["clean_sha256"] and digest(Path(row["raw_path"])) == row["raw_sha256"] for source_id, row in clean.items()}
    check("clean_hashes", len(clean_results) == 9 and all(clean_results.values()), clean_results)

    units = {row["id"]: row for row in load(HERE / "candidate/authority-map-v3.json")["units"]}
    exact_units = {unit_id: row["quote"] == span(Path(clean[row["source_id"]]["clean_path"]), row["start_line"], row["end_line"]) for unit_id, row in units.items()}
    check("v3_authority_exact_spans", len(units) == 40 and all(exact_units.values()), exact_units)
    removed = {"A2-FC13-ADDR-TRIGGER", "A2-FC13-FRIV-REPEAT", "A2-FC13-FRIV-EXCEPTION", "A2-FC13-INDIRECT-TRIGGER", "A2-FC17-USER-TRIGGER", "A2-FC17-CONTACT-CONFIRM", "A2-CX17-REGB-CONTENT", "A2-CX17-AUTOMATIC"}
    complete_replacements = {
        "address": units["A3-FC13-ADDRESS-LIST"]["start_line"] == 75 and units["A3-FC13-ADDRESS-LIST"]["end_line"] == 94,
        "indirect": units["A3-FC13-INDIRECT-DUTIES"]["start_line"] == 308 and units["A3-FC13-INDIRECT-DUTIES"]["end_line"] == 331,
        "alert": units["A3-FC17-ALERT-NOTICE"]["start_line"] == 159 and units["A3-FC17-ALERT-NOTICE"]["end_line"] == 174,
        "user_limit": units["A3-FC17-USER-LIMIT"]["start_line"] == 175 and units["A3-FC17-USER-LIMIT"]["end_line"] == 187,
        "regb_content": units["A3-CX17-REGB-CONTENT"]["start_line"] == 21 and units["A3-CX17-REGB-CONTENT"]["end_line"] == 48,
    }
    check("reviewed_fragments_replaced", not (removed & set(units)) and all(complete_replacements.values()), {"removed_still_present": sorted(removed & set(units)), "replacements": complete_replacements})

    controls = load(HERE / "private/required-items-v3.json")["matters"]
    item_ids = {row["id"] for matter in controls.values() for row in matter["items"]}
    guard_ids = {row["id"] for matter in controls.values() for row in matter["guards"]}
    referenced = {unit for matter in controls.values() for row in matter["items"] + matter["guards"] for unit in row["authority_unit_ids"]}
    controls_valid = tuple(controls) == QUESTIONS and len(item_ids) == 30 and len(guard_ids) == 11 and referenced == set(units) and all(row["authority_unit_ids"] and set(row["authority_unit_ids"]) <= set(units) for matter in controls.values() for row in matter["items"] + matter["guards"])
    check("defined_mapped_control_universe", controls_valid, {"items": len(item_ids), "guards": len(guard_ids), "unreferenced": sorted(set(units) - referenced)})
    fc1307 = next(row for row in controls["FC-13"]["items"] if row["id"] == "FC13-07")
    fc1705 = next(row for row in controls["FC-17"]["items"] if row["id"] == "FC17-05")
    cx1703 = next(row for row in controls["CX-17"]["items"] if row["id"] == "CX17-03")
    substantive = {
        "fc13_narrow": fc1307["authority_unit_ids"] == ["A2-FC13-FRIV-INFO", "A2-FC13-FRIV-NOTICE-TIME", "A2-FC13-FRIV-NOTICE-CONTENT"],
        "fc17_recommendation_labeled": "recommended control, not a statutory recordkeeping duty" in fc1705["proposition"],
        "cx17_no_key_factor_conversion": "do not establish exact ECOA reason wording" in cx1703["proposition"] and "without automatically copying FCRA key factors" in cx1703["proposition"],
    }
    check("focused_v2_findings_repaired", all(substantive.values()), substantive)

    questions = load(HERE / "input/questions.json")["questions"]
    clarified = "The higher score and its consumer report were not used, relied on, or considered in taking the adverse action. Only the lower score and its report were used in the denial."
    check("public_readiness_repairs", clarified in next(row for row in questions if row["id"] == "CX-17")["fixed_facts"] and "section 605A(h)(2)" in (HERE / "input/question-readiness-v1.md").read_text(encoding="utf-8"), True)

    coverage = load(HERE / "private/source-coverage-v3.json")
    coverage_checks = {"questions": coverage["questions_sha256"] == digest(HERE / "input/questions.json"), "brief": coverage["build_brief_sha256"] == digest(HERE / "input/build-brief.md"), "controls": coverage["matters"] == controls, "sources": coverage["candidate_sources"] == {source_id: row["clean_sha256"] for source_id, row in clean.items()}, "markdown": "Version 3" in (HERE / "source-coverage-v1.md").read_text(encoding="utf-8") and "Status: **pass**" in (HERE / "source-coverage-v1.md").read_text(encoding="utf-8")}
    check("v3_source_coverage", all(coverage_checks.values()), coverage_checks)

    oracle_manifest = {row["id"]: row for row in load(HERE / "oracle-v3/oracle-manifest.json")["matters"]}
    oracle_items, oracle_guards, oracle_results = set(), set(), {}
    for qid in QUESTIONS:
        index = load(HERE / f"oracle-v3/{qid}/index.json")
        rows = []
        for row in index["excerpts"]:
            clean_path = Path(clean[row["source_id"]]["clean_path"])
            excerpt_path = HERE / "oracle-v3" / qid / row["path"]
            oracle_items.update(row.get("required_item_ids", [])); oracle_guards.update(row.get("guard_ids", []))
            rows.append(excerpt_path.read_text(encoding="utf-8") == span(clean_path, row["start_line"], row["end_line"]) and digest(excerpt_path) == row["excerpt_sha256"] and digest(clean_path) == row["clean_sha256"] and set(row.get("required_item_ids", [])) <= item_ids and set(row.get("guard_ids", [])) <= guard_ids)
        oracle_results[qid] = rows
        packet = HERE / "oracle-v3" / qid / "packet.md"
        check(f"oracle_packet_hash_{qid}", digest(packet) == oracle_manifest[qid]["packet_sha256"], oracle_manifest[qid])
    check("exact_oracle_and_complete_control_coverage", all(all(rows) for rows in oracle_results.values()) and oracle_items == item_ids and oracle_guards == guard_ids, {"items": len(oracle_items), "guards": len(oracle_guards), "exact": {qid: all(rows) for qid, rows in oracle_results.items()}})

    packets = load(HERE / "candidate/packet-index-v3.json")["packets"]
    packet_results = {}
    for packet in packets:
        paths = [HERE / path for path in packet["source_paths"]]
        if "line_selection" in packet:
            sel = packet["line_selection"]; words = len(span(Path(clean[sel["source_id"]]["clean_path"]), sel["start_line"], sel["end_line"]).split())
        else:
            words = sum(len(path.read_text(encoding="utf-8").split()) for path in paths)
        packet_results[packet["id"]] = all(path.is_file() and path.resolve().parent == (HERE / "source-build-v1/clean").resolve() for path in paths) and set(packet["authority_unit_ids"]) <= set(units) and words == packet["word_count"] and (words <= 4000 or bool(packet.get("budget_override")))
    check("v3_packet_index", len(packet_results) == 10 and all(packet_results.values()), packet_results)

    qpackets = load(HERE / "candidate/question-packet-manifest-v1.json")["questions"]
    qpacket_results = {qid: digest(HERE / row["path"]) == row["sha256"] and (HERE / row["path"]).stat().st_size > 0 and row["characters"] < 1_048_576 for qid, row in qpackets.items()}
    check("question_packets_below_provider_limit", tuple(qpackets) == QUESTIONS and all(qpacket_results.values()), qpacket_results)

    candidate_paths = [HERE / "input/questions.json", HERE / "candidate/packet-index-v3.json", HERE / "candidate/question-packet-manifest-v1.json", *sorted((HERE / "candidate/packets").glob("*.md"))]
    candidate_text = "\n".join(path.read_text(encoding="utf-8") for path in candidate_paths)
    markers = item_ids | guard_ids | {row["text"] for matter in controls.values() for row in matter["guards"]}
    leaks = sorted(marker for marker in markers if marker in candidate_text)
    check("candidate_private_separation", not leaks, leaks)
    legal_paths = [HERE / "candidate/authority-map-v3.json", HERE / "candidate/packet-index-v3.json", HERE / "private/required-items-v3.json", HERE / "private/source-coverage-v3.json", HERE / "private/oracle-selections-v3.json", *sorted((HERE / "candidate/packets").glob("*.md")), *sorted((HERE / "oracle-v3").rglob("*.txt"))]
    placeholders = {str(path.relative_to(HERE)): re.findall(r"\b(?:TODO|TBD|PLACEHOLDER)\b", path.read_text(encoding="utf-8", errors="ignore"), re.I) for path in legal_paths}
    placeholders = {path: values for path, values in placeholders.items() if values}
    check("no_placeholders", not placeholders, placeholders)

    result = {"schema_version": 3, "status": "pass" if all(row["passed"] for row in checks) else "fail", "applicable_checks": "Clean-source, final atomic authority, proposition/guard coverage, exact oracle, packet budget, and candidate/private separation. Authored aids are forbidden and their validators do not apply.", "checks": checks}
    (HERE / "validation/preprocessing-validation-v3.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "checks": len(checks)}, indent=2))
    if result["status"] != "pass":
        raise SystemExit("failed: " + ", ".join(row["name"] for row in checks if not row["passed"]))


if __name__ == "__main__":
    main()
