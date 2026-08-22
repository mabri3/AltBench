"""Deterministic no-call validation for the VRP stability replication."""

from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
QUESTIONS = ("RB-21", "RB-22", "RB-23", "RB-24", "RB-25")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    checks: list[dict[str, object]] = []

    def check(name: str, passed: bool, detail: object) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    clean = ROOT / "sources-v1" / "clean"
    oracle = ROOT / "sources-v1" / "oracle"
    provenance = json.loads((ROOT / "sources-v1" / "clean-provenance-v1.json").read_text())
    hash_matches = {
        r["name"]: digest(clean / r["name"]) == r["sha256"] for r in provenance
    }
    check(
        "clean_hashes_match_loader",
        all(hash_matches.values()) and len(hash_matches) == 6,
        hash_matches,
    )

    clean_lines = {
        line for path in clean.glob("*.txt") for line in path.read_text().splitlines() if line
    }
    unmatched: dict[str, list[str]] = {}
    for path in sorted(oracle.glob("*.txt")):
        unmatched[path.name] = [
            line
            for line in path.read_text().splitlines()
            if line
            and not line.startswith(
                ("QUESTION-SPECIFIC", "Exact excerpts", "Omitted text", "## ", "Source: ")
            )
            and line not in clean_lines
        ]
    check(
        "oracle_legal_lines_are_exact_clean_lines",
        len(unmatched) == 5 and all(not value for value in unmatched.values()),
        unmatched,
    )

    clean_bytes = sum(path.stat().st_size for path in clean.glob("*.txt"))
    sizes = {path.name: path.stat().st_size for path in oracle.glob("*.txt")}
    check(
        "oracle_packets_narrower_than_clean_library",
        len(sizes) == 5 and all(value < clean_bytes for value in sizes.values()),
        {"clean": clean_bytes, "oracle": sizes},
    )

    qtext = (ROOT / "questions-v1.md").read_text()
    ids = re.findall(r"^## (RB-\d{2})", qtext, re.MULTILINE)
    check("five_unique_questions", tuple(ids) == QUESTIONS, ids)

    controls = (ROOT / "evaluator-controls-v1.md").read_text()
    counts: dict[str, int] = {}
    for question in QUESTIONS:
        start = controls.index(f"## {question}")
        end = controls.find("\n## ", start + 4)
        body = controls[start : end if end >= 0 else None]
        counts[question] = len(re.findall(r"^\d+\. ", body, re.MULTILINE))
    check("eight_items_per_question", all(value == 8 for value in counts.values()), counts)
    guards = re.findall(r"^Critical guard:", controls, re.MULTILINE)
    check("five_critical_guards", len(guards) == 5, len(guards))

    coverage = (ROOT / "source-coverage-v1.md").read_text()
    rows = re.findall(r"^\| (RB\d{2}-\d) \|", coverage, re.MULTILINE)
    check("forty_unique_coverage_rows", len(rows) == 40 and len(set(rows)) == 40, len(rows))

    aids = [ROOT / name for name in ("rules-v1.md", "casebook-v1.md", "playbook-v1.md")]
    leakage_terms = [r"RB\d{2}-\d", r"correct.to.incorrect", r"private evaluator", r"critical guard"]
    leakage = {
        path.name: [term for term in leakage_terms if re.search(term, path.read_text(), re.I)]
        for path in aids
    }
    check("no_private_markers_in_aids", all(not value for value in leakage.values()), leakage)
    check(
        "critical_guards_candidate_private",
        "Critical guard:" not in qtext
        and all("Critical guard:" not in path.read_text() for path in aids),
        True,
    )

    packets = {question: (oracle / f"{question}.txt").read_text() for question in QUESTIONS}
    law = {
        "rb21_testers_and_correction": "fictitious applicants for credit" in packets["RB-21"]
        and "corrective action" in packets["RB-21"]
        and "not required to provide remedial relief to a tester" in packets["RB-21"],
        "rb22_permission_and_terms": "other than individual unsecured credit" in packets["RB-22"]
        and "married, unmarried, and separated" in packets["RB-22"],
        "rb23_notice_and_evaluation": "need not be revealed" in packets["RB-23"]
        and "likely to be consistently made" in packets["RB-23"],
        "rb24_avm_and_earlier_deadline": "automated valuation model" in packets["RB-24"]
        and "whichever is earlier" in packets["RB-24"],
        "rb25_oral_and_written_paths": "Oral request for information" in packets["RB-25"]
        and "send a written notice" in packets["RB-25"],
    }
    check("current_operating_rules_present", all(law.values()), law)

    fixed = {
        "rb21_voluntary_likely_violation_no_actual_applicant": "voluntarily hired" in qtext
        and "No government" in qtext
        and "more likely than not" in qtext
        and "every tester was fictitious" in qtext,
        "rb22_secured_individual": "secured by the applicant's own" in qtext,
        "rb23_no_reliance_and_two_fields": "does not want it considered" in qtext
        and "two required fields" in qtext,
        "rb24_first_lien_complete_no_waiver": "first lien" in qtext
        and re.search(r"treats\s+it\s+as complete", qtext) is not None
        and "has not waived" in qtext,
        "rb25_insufficient_oral_only_volume": "insufficient information" in qtext
        and "sent no written notice" in qtext
        and bool(re.search(r"more\s+than 150", qtext)),
    }
    check("answerability_facts_present", all(fixed.values()), fixed)

    result = {
        "schema_version": 1,
        "status": "pass" if all(item["passed"] for item in checks) else "fail",
        "checks": checks,
    }
    output = ROOT / "preflight" / "material-validation-v1.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if result["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
