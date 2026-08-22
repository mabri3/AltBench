# Wave 1C original and single-law transfer

Status: **frozen; not run**

## Decision

Pending the one-run-per-cell directional test.

## Purpose

Test whether the verified-path and final field-accounting flow transfers to
the original denial and account questions and to one-law Regulation B and
FCRA controls. Compare Luna Medium with Gemini 3.7 Flash Medium.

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

Authorized scope is eight final candidate answers and four blind Sol Medium
judgments. Each question receives one Luna answer and one Gemini answer.
The experiment changes no application code and does not establish causation,
production defaults, or repeat-run consistency.
