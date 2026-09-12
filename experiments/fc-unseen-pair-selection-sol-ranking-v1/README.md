# Five unseen FCRA pair selections with Sol Medium ranking

Status: **complete**

## Decision

The packet answer won all five Luna selections and all five independent Sol
Medium rankings. The ordinal result passes the bounded screen. Sol's numeric
scale changed from 0–100-looking to 0–10-looking in four cells, so no pooled
numeric score ranking is valid.

## Purpose

Whether the packet-plus-review setup merits a larger held-out transfer test.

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

Authorized: five Sol Light packet builds, ten Luna answers, five Luna
selections, five Sol Medium rankings, analysis, review, and records. Out of
scope: application changes, promotion, replication, web research, commit,
push, deployment, and external legal advice.
