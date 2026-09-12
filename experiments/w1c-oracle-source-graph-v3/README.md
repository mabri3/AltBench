# Wave 1C Oracle Source Graph Applicability Probe — Resumable Audit-Driven Repair Loop

Status: **frozen and ready to run after no-call preflight**

## Decision

Pending until the graph loop and eligible answer pairs complete. A stopped or
incomplete provider attempt is not a legal or graph-quality result.

## Purpose

State the product or research decision this experiment can change.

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

Authorized: this directory, exact reused V2 packets and closure record, frozen
W1C questions/facts/controls, no-call tests, and the V3 runner. Excluded:
application changes, V2 resume or repair, promotion, replication, commits,
pushes, deployments, and outside review.
