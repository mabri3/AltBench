# Comparative Branch Resolution Terra and Luna V1

Status: **complete**

## Decision

The revised rule failed. Comparative output equaled direct revision in all
eight cells, repeated the critical Terra FC18-N2 error, and ranked below shared
pooled and below gated in Luna. See `results-v1.md`.

## Purpose

Test whether a four-outcome, whole-answer comparison can use valid corrections
without manufacturing ambiguity or accepting the known wrong Terra branch.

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

Only this experiment directory, bounded model calls, and required control-plane
records are authorized. Application, plugin, Harness, shared-prompt, source,
dependency, prior-experiment, commit, push, and deployment changes are out of
scope.
