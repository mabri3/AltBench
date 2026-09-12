# Fork Ambiguity Grader Response V1

Status: **complete**

## Decision

The grader treated the fork display as legally safe but unnecessarily
ambiguous. It scored 92.950 mean versus 94.100 for the clean shared answer and
kept every required item and guard state.

## Purpose

Tests whether showing a disputed branch without changing the recommendation is
a safe fallback and how Sol Medium scores that presentation.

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

Complete isolated grader probe. No candidate, application, plugin, Harness,
source, dependency, prior-experiment, commit, push, or deployment change.
