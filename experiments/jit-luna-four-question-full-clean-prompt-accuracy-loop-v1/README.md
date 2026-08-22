# Luna four-question full-clean-context JIT prompt accuracy loop

Status: **complete; stop rule met at iteration 17**

## Decision

Stop at iteration 17. Map prompt v24 and fixed revision prompt v19 produced
legal-accuracy scores of `96/96/98/98`. Manual review found no fatal or
material wrong legal conclusion. Read `results-v1.md` first.

## Purpose

Find whether one small, general branch-map prompt change at a time can repair
the full-clean-context JIT errors for Luna Medium while revision v19 and every
non-map input remain fixed.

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

Only immutable descendants of `prompts/jit-branch-map-v8.md` could change. Revision
v19, questions, facts, full clean authority, drafts, code, schemas, models,
effort, judge, private controls, and call schedule stay fixed. Application
changes, promotion, commits, pushes, deployment, and external communication
are excluded.
