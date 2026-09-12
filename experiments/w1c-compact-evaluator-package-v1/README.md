# Wave 1C Compact Evaluator Package Judge Test

Status: **frozen; not run**

## Decision

Pending. This experiment tests an evaluation instrument. It does not select a
candidate treatment or change the application.

## Purpose

Test whether a frozen private evaluator package can preserve item, guard,
dimension, and ranking judgments while reducing repeated Sol judge context.
Separately test whether a reference answer improves the structured key.

## Design

- Four established answerable-now Wave 1C matters.
- Three representative stored answers per matter: prior isolated, updated
  Luna JIT, and updated Gemini JIT.
- No candidate calls.
- Three Sol Medium judge conditions: full authority, compact key, and compact
  key plus reference answer.
- Two blind label schedules per condition and matter.
- One Sol High agent builds the four private evaluator packages. The
  coordinator freezes, runs, analyzes, and reviews the experiment.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen measurement design and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator-key alignment. |
| `evaluator-packages/` | Sol High-authored private keys and reference answers. |
| `freeze-manifest-v1.json` | Exact inputs, models, schedules, and hashes. |
| `run-log-v1.md` | Append-only attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable agreement and resource results. |
| `manual-review-v1.md` | Legal and evaluator-disagreement review. |
| `results-v1.md` | Decision, evidence, limits, and next test. |

## Scope boundary

The experiment may create experiment-local artifacts and make 24 Sol Medium
judge calls. It may not generate candidates, edit application or candidate
prompts, test a cheaper judge, promote a method, commit, push, deploy, or make
external communications.
