"""Deterministic no-call validation for version 1 experiment materials."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    checks: list[dict[str, object]] = []

    def check(name: str, passed: bool, detail: object) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    clean = ROOT / "sources-v1" / "clean"
    oracle = ROOT / "sources-v1" / "oracle"
    provenance = json.loads(
        (ROOT / "sources-v1" / "clean-provenance-v1.json").read_text(encoding="utf-8")
    )
    hash_matches = {
        record["name"]: digest(clean / record["name"]) == record["sha256"]
        for record in provenance
    }
    check("clean_hashes_match_loader", all(hash_matches.values()), hash_matches)

    clean_lines = {
        line
        for path in clean.glob("*.txt")
        for line in path.read_text(encoding="utf-8").splitlines()
        if line
    }
    oracle_line_results: dict[str, list[str]] = {}
    for path in sorted(oracle.glob("*.txt")):
        unmatched = []
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line or line.startswith(("QUESTION-SPECIFIC", "Exact excerpts", "Omitted text", "## ", "Source: ")):
                continue
            if line not in clean_lines:
                unmatched.append(line)
        oracle_line_results[path.name] = unmatched
    check(
        "oracle_legal_lines_are_exact_clean_lines",
        all(not unmatched for unmatched in oracle_line_results.values()),
        oracle_line_results,
    )

    clean_bytes = sum(path.stat().st_size for path in clean.glob("*.txt"))
    oracle_bytes = {path.name: path.stat().st_size for path in oracle.glob("*.txt")}
    check(
        "oracle_is_narrower_than_clean",
        len(oracle_bytes) == 5 and all(size < clean_bytes for size in oracle_bytes.values()),
        {"clean_bytes": clean_bytes, "oracle_bytes": oracle_bytes},
    )

    questions = (ROOT / "questions-v1.md").read_text(encoding="utf-8")
    question_ids = re.findall(r"^## (RB-\d{2})", questions, flags=re.MULTILINE)
    check("five_unique_questions", question_ids == [f"RB-0{i}" for i in range(1, 6)], question_ids)

    controls = (ROOT / "evaluator-controls-v1.md").read_text(encoding="utf-8")
    item_counts: dict[str, int] = {}
    for question_id in question_ids:
        start = controls.index(f"## {question_id}")
        following = controls.find("\n## ", start + 4)
        section = controls[start : following if following != -1 else len(controls)]
        item_counts[question_id] = len(re.findall(r"^\d+\. ", section, flags=re.MULTILINE))
    check("eight_items_per_question", all(value == 8 for value in item_counts.values()), item_counts)

    coverage = (ROOT / "source-coverage-v1.md").read_text(encoding="utf-8")
    coverage_ids = re.findall(r"^\| (RB\d{2}-\d) \|", coverage, flags=re.MULTILINE)
    check("forty_coverage_rows", len(coverage_ids) == 40 and len(set(coverage_ids)) == 40, len(coverage_ids))

    aids = [ROOT / "rules-v1.md", ROOT / "casebook-v1.md", ROOT / "playbook-v1.md"]
    leakage_terms = [r"RB0\d-\d", r"correct-to-incorrect", r"not addressed", r"private evaluator"]
    leakage: dict[str, list[str]] = {}
    for path in aids:
        text = path.read_text(encoding="utf-8")
        leakage[path.name] = [term for term in leakage_terms if re.search(term, text, flags=re.IGNORECASE)]
    check("no_private_control_markers_in_aids", all(not value for value in leakage.values()), leakage)

    candidate_files = [ROOT / "questions-v1.md", *aids, *sorted(oracle.glob("*.txt"))]
    circular_mentions = {
        path.name: re.findall(r"Circulars? 20\d{2}-\d{2}", path.read_text(encoding="utf-8"))
        for path in candidate_files
    }
    check("no_withdrawn_circular_in_candidate_packet", all(not value for value in circular_mentions.values()), circular_mentions)

    fixed_fact_checks = {
        "frca_out_of_scope": "Fair Credit Reporting Act analysis is outside" in questions,
        "rb02_no_bureau": "no bureau report or credit score was ordered or used" in questions,
        "rb03_not_combined": "did not\ncontain the written adverse-action content" in questions,
        "rb04_application_fixed": "August 1 request is an application" in questions,
        "rb05_final_decline": "final decision for every product" in questions,
        "rb03_deadline": "August 30, 2026" in controls,
    }
    check("answerability_facts_present", all(fixed_fact_checks.values()), fixed_fact_checks)

    banned_overstatements = {
        "fixed_four_maximum": r"(?:maximum|limit) of four reasons",
        "hold_offer_open": r"must (?:keep|hold) the (?:counter)?offer open for 90 days",
        "tree_shap_sufficient": r"TreeSHAP (?:is|alone is) sufficient",
    }
    candidate_aids_text = "\n".join(path.read_text(encoding="utf-8") for path in aids)
    overstatements = {
        name: bool(re.search(pattern, candidate_aids_text, flags=re.IGNORECASE))
        for name, pattern in banned_overstatements.items()
    }
    check("no_known_material_overstatement", not any(overstatements.values()), overstatements)

    result = {
        "schema_version": 1,
        "status": "pass" if all(item["passed"] for item in checks) else "fail",
        "checks": checks,
    }
    output = ROOT / "preflight" / "material-validation-v1.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if result["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
