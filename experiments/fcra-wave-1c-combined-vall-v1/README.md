# Wave 1C: Combined Regulation B and FCRA VALL readiness smoke

Status: **failed setup; no hypothesis result**

## Decision

Wave 1C did not start. Its required legal-aid start gate failed. The current
question-first package fails authored-aid lint and independent legal review,
and the older three-matter package fails the current authored-aid contract.
No candidate or judge call was made, so this record contains no VALL answer
quality result and cannot support routing.

## Purpose

Determine whether the combined Regulation B and FCRA materials are ready for a
three-question VALL readiness smoke. This version answers only the setup
question because the pre-call gate failed.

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

The user authorized Wave 1C only. Wave 2, aid-package repair, application work,
promotion, retries after changing inputs, commits, pushes, and deployment
remain outside this record.
