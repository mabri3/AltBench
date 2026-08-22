# Wave 1C isolated legal paths versus combined VALL

Status: **frozen; authorized run in progress**

## Decision

Compare the current combined VALL model-plus-verifier baseline with a
configuration-defined flow that analyzes and verifies Regulation B, FCRA, and
Regulation V separately before a small cross-law integration step.

## Purpose

Test whether separate legal paths reduce errors caused by similar terms and
mechanisms across laws. Run all three Wave 1C matters with Luna Medium and
Gemini 3.7 Flash Medium. Use Sol Medium only as the blind judge.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen quality objective, workflow contrast, and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Superseded no-call freeze with stale Markdown gate state. |
| `freeze-manifest-v2.json` | Exact active inputs, models, schedules, and hashes. |
| `run-log-v1.md` | Append-only attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable results and validation. |
| `manual-review-v1.md` | Answer-level legal and judge review. |
| `results-v1.md` | Quality ranking, consistency, cause analysis, and next test. |

## Scope boundary

This is an experiment-local runner. It does not change the AltBench application
or create a general workflow engine. It does not promote a default, commit,
push, deploy, or communicate externally.
