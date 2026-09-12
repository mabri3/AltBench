# CX-17 law-neutral verifier rerun

Status: **complete; treatment does not advance**

## Decision

The law-neutral proof-before-change verifier authorized no edits. All six
revised answers were byte-identical to the stored JIT controls. Sol Medium
returned six ties, with aggregate and dimension deltas of `0.000`. Park this
verifier. It avoided new harm but missed the target N3 actor-duty problem.

## Purpose

Test whether a law-neutral verifier can improve stored CX-17-family JIT answers
without the broad verifier's harmful rewrites.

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
| `results-v1.md` | Quality profile, causal result, cause analysis, and next test. |

## Scope boundary

This is a six-question, same-family process probe. It reuses exact stored maps
and answers. It does not establish legal truth, cross-law transfer, or a
production verifier. Derived questions remain `experimental_coverage_only`.
