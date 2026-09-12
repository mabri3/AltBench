# Wave 1C Oracle Source Graph Applicability Probe

Status: **failed setup; no hypothesis result**

## Decision

The no-call gate passed. All three source graphs failed the required audit
after three versions. No candidate or judge answer calls ran.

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

Authorized: design, freeze, run, judge, and analyze this experiment. Out of
scope: application code, repository-wide prompts, prior artifacts, commits,
pushes, deployment, outside review, routing, and default promotion.
