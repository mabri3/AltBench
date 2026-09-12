# Source-Adjudicated Pair Failures Partner Selector V1

Status: **complete; does not pass frozen screen**

## Decision

Luna matched `4/7` frozen targets. Two misses expose credible defects in the
older source-adjudicated targets. One miss remains a clean legal disagreement.

## Purpose

Test whether the exact short Partner prompt consistently recovers the preferred
answer on deduplicated historical two-option failures.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen quality objective, causal design, and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Exact frozen inputs, models, schedules, and hashes. |
| `run-log-v1.md` | Append-only attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable results and validation. |
| `manual-review-v1.md` | Answer-level legal and judge review. |
| `results-v1.md` | Quality ranking, consistency, evidence, cause analysis, and next test. |

## Scope boundary

Seven Luna Medium calls and no judge calls. No application, prompt default,
commit, push, deployment, or external action was authorized.
