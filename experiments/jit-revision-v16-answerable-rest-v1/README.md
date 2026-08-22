# JIT revision v16 answerable-rest model transfer

Status: **frozen; awaiting no-call preflight**

## Decision

Pending the frozen 20-call run and complete manual review.

## Purpose

Test whether JIT revision prompt v16 transfers to four remaining Answerable
matters and compare Luna with Gemini as JIT map-and-revision models over the
same stored Luna draft.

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

Authorized: 16 isolated candidate calls, 4 blind judgments, analysis, manual
review, and control-plane updates. Out of scope: account calls, new drafts,
research, repetitions, prompt/component/application changes, promotion,
commits, pushes, deployment, and external communication.
