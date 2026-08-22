# Oracle Five-Arm Consistency Replication

Status: **authorized; preflight passed; frozen for execution**

## Decision

Pending execution. The test selects the best oracle verifier-aid configuration
and tests whether VALL is first pooled and top-two for both Luna and Gemini.

## Purpose

Decide whether VALL remains the overall working leader, whether another aid
arm leads, and whether the best packet remains model-specific.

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

Authorized: experiment-local materials, scripts, calls, retries, judgments,
analysis, review, results, and control-plane updates. Excluded: application
code, routing, defaults, Opus, commits, pushes, and deployment.
