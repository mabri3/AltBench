# Terra Evidence-First Disputed-Branch Gate V1

Status: **complete**

## Decision

The gate fails. Shared start leads at 95.188. Same-model fork and adjudication
accepted the known wrong FC18-N2 objection and caused a critical guard breach.

## Purpose

Determines whether same-model evidence-first adjudication should remain a
candidate safety mechanism for the iterative JIT loop. It should not.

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

This experiment is isolated and complete. No app, plugin, Harness, shared
prompt, source, dependency, prior experiment, commit, push, or deployment was
changed.
