# CX-17 Derived-Neighbor Prompt Loop

Status: **complete — adaptive pass, held-out transfer fail**

## Decision

Map prompt v10 plus revision prompt v24 passed the adaptive gate for three
consecutive iterations. Held-out N4 failed the legal-accuracy threshold, so
the treatment is not a consistent leader and is not ready for promotion.

## Purpose

Determine whether a CX-17-family prompt can transfer its ECOA/FCRA output-role
separation across materially changed facts before a router is tested.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen quality objective, causal design, and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Exact frozen inputs, models, schedules, and hashes. |
| `run-log-v1.md` | Append-only attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable results and validation. |
| `manual-review-v1.md` | Root artifact and judge-evidence review; not lawyer review. |
| `results-v1.md` | Quality ranking, consistency, evidence, cause analysis, and next test. |
| `iteration-dimension-scores-v1.md` | Every loop score for every question and dimension. |

## Scope boundary

This is a process probe. Derived questions are not lawyer-reviewed or
evaluator-ready. No router, application integration, promotion, or deployment
is in scope.
