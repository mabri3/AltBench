#!/usr/bin/env python3
"""Deterministic, no-model validation of the clean-source and oracle build."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
QUESTION_IDS = ("FC-18", "FC-13", "FC-17", "CX-17")


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def span(path: Path, start: int, end: int) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    if start < 1 or end < start or end > len(lines):
        raise ValueError(f"invalid line range {path}:{start}-{end}")
    return "\n".join(lines[start - 1 : end])


def main() -> None:
    checks: list[dict[str, object]] = []

    def check(name: str, passed: bool, detail: object) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    pool = load(HERE / "input/source-pool-manifest-v1.json")
    pool_results = {
        row["id"]: digest(REPO / row["path"]) == row["sha256"]
        for row in pool["sources"]
    }
    check("raw_source_pool_hashes", len(pool_results) == 3 and all(pool_results.values()), pool_results)

    selected = load(HERE / "input/selected-source-manifest-v1.json")
    selected_results: dict[str, dict[str, object]] = {}
    for row in selected["sources"]:
        pool_path = REPO / row["source_pool_path"]
        raw_path = (HERE / "input" / row["raw_path"]).resolve()
        source_text = pool_path.read_text(encoding="utf-8")
        start = source_text.find(row["selection_start"])
        end = source_text.find(row["selection_end_exclusive"], start + 1)
        # The extractor removes only outer whitespace, then adds one final newline.
        exact = start >= 0 and end > start and raw_path.read_text(encoding="utf-8") == source_text[start:end].strip() + "\n"
        selected_results[row["id"]] = {
            "pool_hash": digest(pool_path) == row["source_pool_sha256"],
            "raw_hash": digest(raw_path) == row["raw_sha256"],
            "unique_start": source_text.count(row["selection_start"]) == 1,
            "end_after_start": end > start >= 0,
            "exact_span": exact,
        }
    check(
        "selected_sections_are_exact_raw_spans",
        len(selected_results) == 9 and all(all(v.values()) for v in selected_results.values()),
        selected_results,
    )

    clean_manifest = load(HERE / "source-build-v1/source-manifest.json")
    clean_rows = {row["id"]: row for row in clean_manifest["sources"]}
    clean_results = {
        source_id: {
            "hash": digest(Path(row["clean_path"])) == row["clean_sha256"],
            "raw_hash": digest(Path(row["raw_path"])) == row["raw_sha256"],
            "nonempty": Path(row["clean_path"]).stat().st_size > 0,
        }
        for source_id, row in clean_rows.items()
    }
    check("clean_source_hashes", len(clean_results) == 9 and all(all(v.values()) for v in clean_results.values()), clean_results)

    authority = load(HERE / "candidate/authority-map.json")
    units = {row["id"]: row for row in authority["units"]}
    authority_results = {}
    for unit_id, row in units.items():
        source_path = Path(clean_rows[row["source_id"]]["clean_path"])
        authority_results[unit_id] = row["quote"] == span(source_path, row["start_line"], row["end_line"])
    check("authority_units_are_exact_clean_spans", len(units) == 21 and all(authority_results.values()), authority_results)

    required = load(HERE / "private/required-items-v1.json")["matters"]
    item_ids = {
        item_id
        for matter in required.values()
        for item_id in matter["items"]
    }
    guard_ids = {
        guard_id
        for matter in required.values()
        for guard_id in matter["guards"]
    }
    referenced_units = {
        unit_id
        for matter in required.values()
        for unit_ids in matter["items"].values()
        for unit_id in unit_ids
    }
    check(
        "known_control_ids",
        tuple(required) == QUESTION_IDS and len(item_ids) == 30 and len(guard_ids) == 11 and referenced_units <= set(units),
        {"matters": list(required), "items": len(item_ids), "guards": len(guard_ids), "unknown_units": sorted(referenced_units - set(units))},
    )

    coverage = load(HERE / "private/source-coverage-v1.json")
    check(
        "private_coverage_matches_frozen_inputs",
        coverage["questions_sha256"] == digest(HERE / "input/questions.json")
        and coverage["build_brief_sha256"] == digest(HERE / "input/build-brief.md")
        and coverage["matters"] == required
        and coverage["candidate_sources"] == {key: row["clean_sha256"] for key, row in clean_rows.items()},
        {"questions": coverage["questions_sha256"], "build_brief": coverage["build_brief_sha256"]},
    )

    oracle_results: dict[str, list[dict[str, object]]] = {}
    oracle_manifest = load(HERE / "oracle/oracle-manifest.json")
    manifest_rows = {row["id"]: row for row in oracle_manifest["matters"]}
    oracle_item_ids: set[str] = set()
    for qid in QUESTION_IDS:
        index = load(HERE / f"oracle/{qid}/index.json")
        rows = []
        for row in index["excerpts"]:
            source_path = Path(clean_rows[row["source_id"]]["clean_path"])
            excerpt_path = HERE / "oracle" / qid / row["path"]
            expected = span(source_path, row["start_line"], row["end_line"])
            oracle_item_ids.update(row["required_item_ids"])
            rows.append({
                "path": row["path"],
                "exact": excerpt_path.read_text(encoding="utf-8").rstrip("\n") == expected,
                "excerpt_hash": digest(excerpt_path) == row["excerpt_sha256"],
                "clean_hash": digest(source_path) == row["clean_sha256"],
                "known_items": set(row["required_item_ids"]) <= item_ids,
            })
        oracle_results[qid] = rows
        packet = HERE / "oracle" / qid / "packet.md"
        check(f"oracle_packet_hash_{qid}", digest(packet) == manifest_rows[qid]["packet_sha256"], manifest_rows[qid])
    check(
        "oracle_excerpts_are_exact_clean_spans",
        all(all(all(value for key, value in row.items() if key != "path") for row in rows) for rows in oracle_results.values()),
        oracle_results,
    )
    check("oracle_covers_every_required_item", oracle_item_ids == item_ids, {"covered": len(oracle_item_ids), "expected": len(item_ids)})

    packet_index = load(HERE / "candidate/packet-index.json")
    packet_results = {}
    allowed_overrides = {"PK-FC17-ALERT": 4471, "PK-CX17-FCRA": 6886}
    for packet in packet_index["packets"]:
        paths = [HERE / path for path in packet["source_paths"]]
        if "line_selection" in packet:
            sel = packet["line_selection"]
            actual_words = len(span(Path(clean_rows[sel["source_id"]]["clean_path"]), sel["start_line"], sel["end_line"]).split())
        else:
            actual_words = sum(len(path.read_text(encoding="utf-8").split()) for path in paths)
        packet_results[packet["id"]] = {
            "known_question": set(packet["question_ids"]) <= set(QUESTION_IDS),
            "known_sources": set(packet["source_ids"]) <= set(clean_rows),
            "clean_paths_only": all(path.resolve().parent == (HERE / "source-build-v1/clean").resolve() for path in paths),
            "files_exist": all(path.is_file() for path in paths),
            "word_count": actual_words == packet["word_count"],
            "budget_or_recorded_complete_section_override": packet["word_count"] <= 4000 or allowed_overrides.get(packet["id"]) == packet["word_count"],
        }
    check("packet_index", len(packet_results) == 10 and all(all(v.values()) for v in packet_results.values()), packet_results)

    question_packets = load(HERE / "candidate/question-packet-manifest-v1.json")["questions"]
    question_packet_results = {}
    for qid, row in question_packets.items():
        path = HERE / row["path"]
        packet_text = path.read_text(encoding="utf-8")
        question_packet_results[qid] = {
            "hash": digest(path) == row["sha256"],
            "characters": len(packet_text) == row["characters"],
            "words": len(packet_text.split()) == row["words"],
            "complete_sources": all((HERE / f"source-build-v1/clean/{source_id}.txt").read_text(encoding="utf-8").rstrip() in packet_text for source_id in row["source_ids"]),
            "only_selected_sources": set(row["source_ids"]) <= set(clean_rows),
        }
    check("question_packets", tuple(question_packets) == QUESTION_IDS and all(all(v.values()) for v in question_packet_results.values()), question_packet_results)

    candidate_files = [HERE / "candidate/authority-map.json", HERE / "candidate/packet-index.json", HERE / "candidate/question-packet-manifest-v1.json", HERE / "input/questions.json", *sorted((HERE / "candidate/packets").glob("*.md"))]
    candidate_text = "\n".join(path.read_text(encoding="utf-8") for path in candidate_files)
    leaked = sorted(marker for marker in item_ids | guard_ids if marker in candidate_text)
    guard_text_leaks = [text for matter in required.values() for text in matter["guards"].values() if text in candidate_text]
    check("candidate_private_separation", not leaked and not guard_text_leaks, {"id_leaks": leaked, "guard_text_leaks": guard_text_leaks})

    all_materials = [path for path in HERE.rglob("*") if path.is_file() and path.suffix in {".txt", ".md", ".json"}]
    placeholders = {
        str(path.relative_to(HERE)): sorted(set(re.findall(r"\b(?:TODO|TBD|PLACEHOLDER)\b", path.read_text(encoding="utf-8", errors="ignore"), re.I)))
        for path in all_materials
    }
    placeholders = {path: values for path, values in placeholders.items() if values}
    # Standard experiment placeholders are not legal materials and remain until later steps.
    placeholders = {path: values for path, values in placeholders.items() if path not in {"analysis-v1.json", "manual-review-v1.md", "results-v1.md", "run-log-v1.md", "freeze-manifest-v1.json"}}
    check("no_legal_material_placeholders", not placeholders, placeholders)

    result = {
        "schema_version": 1,
        "status": "pass" if all(row["passed"] for row in checks) else "fail",
        "applicable_checks": "Clean-source and exact-oracle checks only; authored-aid validators do not apply because the frozen protocol forbids authored aids.",
        "packet_budget_overrides": {
            "reason": "The frozen handoff requires complete selected sections and forbids trimming by character count or cutting through a provision.",
            "packets": allowed_overrides,
        },
        "checks": checks,
    }
    output = HERE / "validation/preprocessing-validation-v1.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "checks": len(checks)}, indent=2))
    if result["status"] != "pass":
        failed = [row["name"] for row in checks if not row["passed"]]
        raise SystemExit(f"validation failed: {failed}")


if __name__ == "__main__":
    main()
