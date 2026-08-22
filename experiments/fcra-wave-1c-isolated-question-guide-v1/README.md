# Wave 1C isolated question guide

Status: **failed setup; no model calls**

## Decision

The fail-closed isolation check found that the reused `FCRA-AN-01` authority
packet starts with the foreign question ID `W1C-DENIAL`. No model call ran.

## Purpose

This version was designed to test whether physical question isolation repairs
the prior multi-entry guide degradation. The source defect blocks that test.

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

The frozen scope allowed ten Luna Medium candidate calls and five Sol Medium
judgments. None ran. Statements A and B, VALL, Gemini, runtime routing,
repetitions, and application work remained excluded.
