# Wave 1C bounded prompt and material bridge repairs

Status: **frozen; not run**

## Decision

Pending execution. The experiment reuses the exact frozen controls and
upstream records. It separately compares a 53-word bounded prompt repair and
an aligned R7/C1/P4 material bridge with those stored controls.

## Purpose

Choose the smallest candidate-visible repair that raises legal-answer quality
for both Luna Medium and Gemini 3.7 Flash Medium on `W1C-DENIAL`.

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

Authorized: 48 new candidate calls, 12 new finals, four blind Sol Medium
judgments, analysis, and local artifacts. No new control, upstream work,
application change, default promotion, additional matter, commit, or push.
