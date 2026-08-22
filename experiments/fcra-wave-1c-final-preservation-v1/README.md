# Wave 1C verified integration and final prose preservation

Status: **complete**

## Decision

The improved flow helped Gemini but harmed Luna on the one tested question.
It is directional evidence only. Do not promote this exact flow as a shared
default. Gemini needs a stronger final preservation gate. Luna needs a less
lossy prose and control-preservation step.

## Purpose

Test whether verification after integration and after prose conversion
preserves cross-law branches better than the frozen isolated-path flow.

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

One counteroffer answer per model and one blind paired Sol score per model were
authorized. No repeat, other question, model-default change, or application
change is in scope.
