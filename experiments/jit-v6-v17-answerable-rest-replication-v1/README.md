# JIT v6/v17 answerable-rest model replication

Status: **frozen; awaiting no-call preflight**

## Decision

Pending the frozen 20-call run and complete legal review.

## Purpose

Test whether generic JIT map v6 and revision v17 improve Luna and Gemini legal
quality over the exact previous four-matter v16 run.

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

Authorized: 16 isolated candidate calls, 4 blind six-answer judgments,
analysis, manual review, and control-plane updates. Out of scope: new drafts,
research, repetitions, more prompt edits, component or application changes,
promotion, commits, pushes, deployment, and external communication.
