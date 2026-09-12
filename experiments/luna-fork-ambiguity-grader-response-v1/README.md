# Luna Medium Fork Ambiguity Grader Response V1

Status: **complete**

## Decision

Luna gated revision leads at `85.963`, followed by direct revision at `84.663`,
shared start at `78.350`, and visible fork at `74.413`. The result is not a
general promotion because the matched Terra run failed in the opposite way.

## Purpose

Test whether a visible unresolved legal fork is a safe Luna Medium fallback
when direct and same-model gated revision could accept a wrong objection.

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

This experiment may create local experiment records and make the frozen model
calls. It may not change the application, plugins, Harness, shared prompts,
sources, dependencies, prior experiments, or external systems.
