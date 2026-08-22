# Wave 1C isolated question guide clean rerun

Status: **complete; control leads overall**

## Decision

Control leads `94.570` to `93.970`. Physical isolation removed all foreign-
fact contamination and the isolated guide led combined-law matters by
`+0.900`, but it lost the single-law slice by `-2.850` and retained an
unsupported account instruction. Park this exact guide.

## Purpose

Test whether a clean, physically isolated per-question verifier guide improves
five-question Luna legal quality over an authority-only verifier.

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

The run generated 25 fresh Luna calls and five blind Sol judgments. It used no
prior candidate output. Statement A, Statement B, VALL, Gemini, runtime
routing, repetitions, and application work were excluded.
