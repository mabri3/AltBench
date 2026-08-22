# Wave 1B: Offline FCRA corpus skill

Status: **frozen; running**

## Decision

Pending the two deterministic corpus builds. This can approve the offline corpus for Wave 1C preparation only.

## Purpose

Test whether one small repo-local skill can create the bounded, traceable FCRA corpus required before later retrieval and answer experiments.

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

Authorized: the frozen 11-source set, this skill, and two offline builds. Out of scope: model answers, judges, Wave 1C, app changes, commits, pushes, and deployments.
