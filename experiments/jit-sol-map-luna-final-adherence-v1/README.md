# Sol High Map to Luna Medium Final Adherence

Status: **complete; observed quality leader identified**

## Decision

Sol High map → Luna Medium final is the observed quality leader on the selected
failure set. Strict aggregate improved from `87.480` to `94.980`. One Sol map
introduced a new material counteroffer caveat, so consistency and an
application default are not established.

## Purpose

Test whether a Sol High JIT map improves a Luna Medium final answer when only
the map generator changes.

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
| `dimension-scores-v1.md` | Every cell's five dimension scores. |
| `analysis-reconciliation-v1.json` | Manual correction of the frozen analyzer's safety flag. |

## Scope boundary

Six selected diagnostic cells, no held-outs, no prompt changes, no application
change, and no production or lawyer-review claim.
