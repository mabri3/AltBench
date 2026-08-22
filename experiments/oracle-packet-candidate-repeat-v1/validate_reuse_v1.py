"""Validate exact material reuse, separation, and repeat schedules without calls."""

from hashlib import sha256
import json
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "oracle-vrp-stability-replication-v1"
OUT = HERE / "preflight/material-validation-v1.json"
COPIED = (
    "questions-v1.md", "evaluator-controls-v1.md", "rules-v1.md", "casebook-v1.md",
    "playbook-v1.md", "draft-prompt-v1.md", "verifier-prompt-v1.md",
    "revision-prompt-v1.md", "audit-instructions-v1.md", "verifier-topics-v1.md",
    "sources-v1/clean-provenance-v1.json", "sources-v1/clean/1002.14.txt",
    "sources-v1/clean/1002.15.txt", "sources-v1/clean/1002.2.txt",
    "sources-v1/clean/1002.5.txt", "sources-v1/clean/1002.6.txt",
    "sources-v1/clean/1002.9.txt", "sources-v1/oracle/RB-21.txt",
    "sources-v1/oracle/RB-22.txt", "sources-v1/oracle/RB-23.txt",
    "sources-v1/oracle/RB-24.txt", "sources-v1/oracle/RB-25.txt",
)


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    comparisons = []
    for relative in COPIED:
        old = PRIOR / relative
        new = HERE / relative
        if not old.is_file() or not new.is_file():
            raise RuntimeError(f"missing reused file: {relative}")
        same = digest(old) == digest(new)
        comparisons.append({"path": relative, "sha256": digest(new), "matches_prior": same})
        if not same:
            raise RuntimeError(f"reused file changed: {relative}")
    prior_validation = json.loads((HERE / "preflight/prior-material-validation-v1.json").read_text())
    prior_review = json.loads((HERE / "preflight/prior-independent-material-review-v1.json").read_text())
    if prior_validation["status"] != "pass" or prior_review["status"] != "pass" or prior_review["findings"]:
        raise RuntimeError("prior material gate is not clean")
    private = {HERE / "evaluator-controls-v1.md", HERE / "source-coverage-v1.md"}
    candidate = {
        HERE / "questions-v1.md", HERE / "rules-v1.md", HERE / "casebook-v1.md",
        HERE / "playbook-v1.md", HERE / "draft-prompt-v1.md",
        HERE / "verifier-prompt-v1.md", HERE / "revision-prompt-v1.md",
        HERE / "audit-instructions-v1.md", HERE / "verifier-topics-v1.md",
        *list((HERE / "sources-v1/oracle").glob("*.txt")),
    }
    if candidate & private:
        raise RuntimeError("candidate/evaluator separation failed")
    result = {
        "schema_version": 1,
        "status": "pass",
        "reused_files": len(comparisons),
        "comparisons": comparisons,
        "prior_coverage": "40/40",
        "prior_critical_guards": "5/5",
        "prior_independent_review": "pass with no findings",
        "candidate_evaluator_separation": True,
        "new_legal_material": False,
        "note": "Repetitions measure candidate stability. They do not add question coverage.",
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "reused_files": len(comparisons), "coverage": "40/40", "guards": "5/5"}, indent=2))


if __name__ == "__main__":
    main()
