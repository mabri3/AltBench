# Wave 1C question-specific verifier guide

Status: **complete; treatment parked**

## Decision

Control is the observed quality leader: `89.790` versus `88.520` for the
guide, a paired mean guide-minus-control delta of `-1.270`. The guide repaired
denial and retained the counteroffer legal branch, but it failed to add the
account permissible-purpose branch and introduced false denial facts into the
counteroffer and account verifier records. Park this guide implementation.

## Purpose

Test whether a frozen question-ID verifier guide can repair the prior denial
and account branches without losing counteroffer quality or single-law safety.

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

The run used Luna Medium for ten candidate calls and Sol Medium for five blind
paired judgments. It reused the exact five stored controls. Statement A,
Statement B, VALL, Gemini, routing, repetitions, and application changes were
out of scope and were not run.
