# Sol High Branch-Admission Prompt Ablation

Status: **complete; does not advance**

## Decision

The hypothesis is falsified. Current prompt is the observed leader on the five strict cells: 87.750 aggregate and 81.800 accuracy versus treatment's 84.220 and 75.600. Treatment removed the counteroffer caveat and repaired FC-18, but it lost the FC18-N2 direct-collection branch, caused one material error, and breached one guard. Reject the exact treatment.

## Purpose

Test whether the exact branch-admission mutation removes the unsupported counteroffer coverage caveat while preserving every material FC-18 and FC18-N2 branch and strict legal quality.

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
| `branch-admission-mutation-v1.md` | Exact general prompt mutation. |
| `construction-review-v1/` | Six exact diffs, six full resolved prompts, and nonnumeric review. |
| `run_experiment_v1.py` | Frozen sequential-wave runner and analyzer. |

## Scope boundary

The user authorized 30 fresh calls and complete analysis. No application change, global prompt change, final-prompt change, held-out use, second mutation, replication, provider extension, commit, push, deployment, routing, or product promotion is authorized.
