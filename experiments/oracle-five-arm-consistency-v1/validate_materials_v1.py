"""Deterministic no-call validation for the oracle five-arm replication."""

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
            if not line or line.startswith(
                ("QUESTION-SPECIFIC", "Exact excerpts", "Omitted text", "## ", "Source: ")
            ):
                continue
            if line not in clean_lines:
                unmatched.append(line)
        oracle_line_results[path.name] = unmatched
    check(
        "oracle_legal_lines_are_exact_clean_lines",
        len(oracle_line_results) == 5 and all(not value for value in oracle_line_results.values()),
        oracle_line_results,
    )

    clean_bytes = sum(path.stat().st_size for path in clean.glob("*.txt"))
    oracle_bytes = {path.name: path.stat().st_size for path in oracle.glob("*.txt")}
    check(
        "each_oracle_packet_is_narrower_than_clean_library",
        len(oracle_bytes) == 5 and all(size < clean_bytes for size in oracle_bytes.values()),
        {"clean_bytes": clean_bytes, "oracle_bytes": oracle_bytes},
    )

    questions = (ROOT / "questions-v1.md").read_text(encoding="utf-8")
    question_ids = re.findall(r"^## (RB-\d{2})", questions, flags=re.MULTILINE)
    expected = [f"RB-{number:02d}" for number in range(6, 11)]
    check("five_unique_questions", question_ids == expected, question_ids)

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
    check(
        "forty_unique_coverage_rows",
        len(coverage_ids) == 40 and len(set(coverage_ids)) == 40,
        len(coverage_ids),
    )

    aids = [ROOT / name for name in ("rules-v1.md", "casebook-v1.md", "playbook-v1.md")]
    leakage_terms = [r"RB0\d-\d", r"correct-to-incorrect", r"not_addressed", r"private evaluator"]
    leakage = {
        path.name: [term for term in leakage_terms if re.search(term, path.read_text(encoding="utf-8"), flags=re.IGNORECASE)]
        for path in aids
    }
    check("no_private_control_markers_in_aids", all(not value for value in leakage.values()), leakage)

    candidate_text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in [ROOT / "questions-v1.md", *aids, *sorted(oracle.glob("*.txt"))]
    )
    current_rule_checks = {
        "current_no_effects_text_in_sources": "does not provide that the “effects test” applies" in candidate_text,
        "no_old_effects_rule": "effects test applies" not in candidate_text.replace(
            "does not provide that the “effects test” applies", ""
        ),
        "no_categorical_neutral_variable_ban": not bool(
            re.search(r"facially neutral (?:variable|criterion).{0,40}(?:always|automatically) unlawful", candidate_text, flags=re.IGNORECASE)
        ),
    }
    check("current_section_1002_6a_preserved", all(current_rule_checks.values()), current_rule_checks)

    fixed_fact_checks = {
        "rb06_not_production": "variables are not in production" in questions,
        "rb06_intent_fixed": "does not show that the variables were designed or applied" in questions,
        "rb07_income_bases_fixed": "solely because" in questions and "unemployment compensation" in questions,
        "rb08_not_credit_use": "are not yet used for credit" in questions,
        "rb09_intent_and_message_fixed": "proposed ad contains\nno express discriminatory preference" in questions,
        "rb10_validation_missing": "has not supplied the\ndevelopment sample" in questions,
    }
    check("answerability_facts_present", all(fixed_fact_checks.values()), fixed_fact_checks)

    banned_overstatements = {
        "disparity_proves_violation": r"(?:disparity|different approval rates) (?:alone )?(?:proves|establishes) (?:a )?(?:violation|discrimination)",
        "all_gig_income_unreliable": r"all gig income (?:is|must be treated as) unreliable",
        "all_age_scoring_forbidden": r"all age scoring is (?:prohibited|forbidden)",
        "zip_categorical_ban": r"ZIP code is categorically (?:prohibited|forbidden)",
    }
    aid_text = "\n".join(path.read_text(encoding="utf-8") for path in aids)
    overstatements = {
        name: bool(re.search(pattern, aid_text, flags=re.IGNORECASE))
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
