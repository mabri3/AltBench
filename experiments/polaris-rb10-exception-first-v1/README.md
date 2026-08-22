# Polaris RB-10 Exception-First Verifier

Status: **complete; treatment fails**

## Decision

Do not keep the generic exception-first instruction. It scored 61.533 versus
59.583 for ordinary VALL, but both arms cleared the critical guard in 0/3
answers. The treatment therefore fails its repair gate.

## Purpose

Determine whether one narrow exception-first verifier instruction can repair
Polaris's repeated RB-10 age-scoring application error without losing another
required item.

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

Authorized: experiment-local design, freeze, 12 Polaris stage calls, three
blind Sol Medium judgments, frozen retries, analysis, manual review, results,
and control-plane updates. Out of scope: application integration, default or
routing changes, a broad packet tournament, commit, push, deployment, and
external communication.
