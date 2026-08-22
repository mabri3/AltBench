"""Deterministic no-call validation for the VRP replication."""

from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
QUESTIONS = ("RB-12", "RB-14", "RB-15", "RB-18", "RB-19")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    checks = []
    def check(name: str, passed: bool, detail: object) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    clean = ROOT / "sources-v1" / "clean"
    oracle = ROOT / "sources-v1" / "oracle"
    provenance = json.loads((ROOT / "sources-v1" / "clean-provenance-v1.json").read_text())
    hash_matches = {r["name"]: digest(clean / r["name"]) == r["sha256"] for r in provenance}
    check("clean_hashes_match_loader", all(hash_matches.values()) and len(hash_matches) == 6, hash_matches)

    clean_lines = {line for p in clean.glob("*.txt") for line in p.read_text().splitlines() if line}
    unmatched = {}
    for path in sorted(oracle.glob("*.txt")):
        unmatched[path.name] = [line for line in path.read_text().splitlines()
            if line and not line.startswith(("QUESTION-SPECIFIC", "Exact excerpts", "Omitted text", "## ", "Source: "))
            and line not in clean_lines]
    check("oracle_legal_lines_are_exact_clean_lines", len(unmatched) == 5 and all(not v for v in unmatched.values()), unmatched)

    clean_bytes = sum(p.stat().st_size for p in clean.glob("*.txt"))
    sizes = {p.name: p.stat().st_size for p in oracle.glob("*.txt")}
    check("oracle_packets_narrower_than_clean_library", len(sizes) == 5 and all(v < clean_bytes for v in sizes.values()), {"clean": clean_bytes, "oracle": sizes})

    qtext = (ROOT / "questions-v1.md").read_text()
    ids = re.findall(r"^## (RB-\d{2})", qtext, re.MULTILINE)
    check("five_unique_questions", tuple(ids) == QUESTIONS, ids)
    controls = (ROOT / "evaluator-controls-v1.md").read_text()
    counts = {}
    for q in QUESTIONS:
        start = controls.index(f"## {q}")
        end = controls.find("\n## ", start + 4)
        counts[q] = len(re.findall(r"^\d+\. ", controls[start:end if end >= 0 else None], re.MULTILINE))
    check("eight_items_per_question", all(v == 8 for v in counts.values()), counts)
    guards = re.findall(r"^Critical guard:", controls, re.MULTILINE)
    check("five_critical_guards", len(guards) == 5, len(guards))

    coverage = (ROOT / "source-coverage-v1.md").read_text()
    rows = re.findall(r"^\| (RB\d{2}-\d) \|", coverage, re.MULTILINE)
    check("forty_unique_coverage_rows", len(rows) == 40 and len(set(rows)) == 40, len(rows))

    aids = [ROOT / n for n in ("rules-v1.md", "casebook-v1.md", "playbook-v1.md")]
    leakage_terms = [r"RB\d{2}-\d", r"correct.to.incorrect", r"private evaluator", r"critical guard"]
    leakage = {p.name: [t for t in leakage_terms if re.search(t, p.read_text(), re.I)] for p in aids}
    check("no_private_markers_in_aids", all(not v for v in leakage.values()), leakage)
    check("critical_guards_candidate_private", "Critical guard:" not in qtext and all("Critical guard:" not in p.read_text() for p in aids), True)

    candidate = "\n".join(p.read_text() for p in [ROOT / "questions-v1.md", *aids, *sorted(oracle.glob("*.txt"))])
    law = {
        "self_test_is_5b1": "1002.5(b)(1)" in candidate,
        "no_self_test_5a4": not bool(re.search(r"1002\.5\(a\)\(4\).{0,50}self-test", candidate, re.I)),
        "current_no_effects": "does not provide that the “effects test” applies" in candidate,
        "for_profit_bar": "shall not use the race, color, national origin, or sex" in candidate,
        "no_withdrawn_opinion": "advisory opinion" not in candidate.lower(),
    }
    check("current_law_preserved", all(law.values()), law)
    fixed = {
        "rb12_new_vs_existing": "new applicant survey" in qtext and "existing application and loan files" in qtext,
        "rb14_no_intent_or_message": bool(re.search(r"does\s+not show", qtext)) and "no words" in qtext,
        "rb15_direct_race_rule": bool(re.search(r"uses the consumer's self-\s*reported race", qtext)),
        "rb18_branch_fixed": "for-profit lender" in qtext and "not offered by a nonprofit" in qtext,
        "rb19_validity_fixed": "valid § 1002.8(a)(2)" in qtext,
    }
    check("answerability_facts_present", all(fixed.values()), fixed)

    result = {"schema_version": 1, "status": "pass" if all(c["passed"] for c in checks) else "fail", "checks": checks}
    output = ROOT / "preflight" / "material-validation-v1.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if result["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
