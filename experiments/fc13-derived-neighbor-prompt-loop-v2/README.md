# FC-13 Corrected Derived-Neighbor Prompt Loop

Status: **complete — corrected setup; adaptive pass; held-out fail**

## Decision

Experiment-local map prompt v17 passed all four adaptive questions in three
consecutive iterations, ending at iteration 25. The held-out run failed:
FC13-N4 failed and FC13-N5 passed. Preserve v17 as the observed adaptive
leader, but do not claim consistent held-out transfer or prompt promotion.

## Purpose

Test the intended FC-13 routing pattern after correcting version 1's seed fact
contradiction, then measure whether one prompt generalizes to source-bounded
adaptive and held-out neighbors.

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

This record covers the corrected experimental seed, prompt-only adaptive loop,
and one frozen held-out run. Generated questions and the corrected seed remain
`experimental_coverage_only`. Application changes, promotion, and claims of
lawyer-reviewed legal truth remain out of scope.
