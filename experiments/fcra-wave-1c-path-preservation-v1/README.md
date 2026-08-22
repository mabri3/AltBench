# Wave 1C authority-closed paths and prose-preserving integration

Status: **complete; does not advance**

## Decision

The two-cell direction is mixed. Luna denial improved `+0.500`. Gemini
counteroffer declined `-1.400`. Prompt-only preservation removed unsupported
additions but did not prevent final-answer branch loss.

## Purpose

Test whether five configuration and prompt repairs correct the exact two path
failures before any larger rerun.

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

This is one run per affected model and one Sol Medium score per run. It does
not change the application, promote a default, or establish generality.
