# Wave 1C Gemini denial handoff safety test

Status: **frozen; not run**

## Decision

Pending one Gemini candidate run and one blind paired judgment.

## Purpose

Test whether the fixed-fact and handoff-closure configuration that repaired
Luna is safe for Gemini on the same denial question.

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

Authorized: one fresh Gemini 3.7 Flash Medium answer and one blind Sol Medium
judgment. Out of scope: Luna reruns, application changes, new candidate
sources, repeat samples, and promotion.
