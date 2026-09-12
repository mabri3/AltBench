# Sol High Graph-Relevance Prompt Ablation

Status: **complete; does not advance**

## Decision

The current graph prompts are the observed leader on this selected set. The
compact relevance prompt reduced strict aggregate from 95.770 to 87.900 and
accuracy from 96.000 to 83.800. It fixed the counteroffer caveat but caused
four strict material-error cells and one guard breach. Reject the compact
prompt; do not promote either arm from this one selected sample.

## Purpose

Test whether accumulated graph instructions are a material cause of the
remaining map and map-to-final errors on the selected diagnostic cells.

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
| `construction-review-v1/review-v1.md` | Prospective nonnumeric review of the exact mutation and six resolved prompts. |
| `protocol-artifact-review-v1.md` | Preserved post-run disclosure of unused template fields in the frozen protocol. |
| `dimension-scores-v1.md` | Every question, arm, dimension, aggregate, color, and map-adherence result. |

## Scope boundary

The user authorized prompt repair, fresh Sol High graph generation, fresh Luna
Medium final answers, and score analysis. There are no held-outs, application
changes, router changes, commits, pushes, deployments, or promotion decisions.
