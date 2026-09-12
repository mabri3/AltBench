# FC-18 Derived-Neighbor Prompt Loop

Status: **complete — adaptive pass; held-out fail**

## Decision

Experiment-local map prompt v5 passed all four adaptive questions in three
consecutive iterations. The sealed held-out run then passed FC18-N4 and failed
FC18-N5. Preserve v5 as the observed adaptive leader. Do not claim full
held-out transfer or production legal validity.

## Purpose

Test whether one small, general map-prompt change can produce a stable
source-bounded FC-18 reasoning pattern across generated neighbors.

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

This record covers prompt-only adaptive training and one frozen held-out run.
The generated questions remain `experimental_coverage_only`. Application
changes, prompt promotion, and claims of lawyer-reviewed legal truth remain out
of scope.
