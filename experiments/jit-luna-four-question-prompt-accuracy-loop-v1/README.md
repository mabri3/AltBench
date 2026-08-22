# Luna four-question JIT prompt accuracy loop

Status: **complete; stop rule met in iteration 5**

## Decision

Iteration 5 is the first iteration in which all four Luna Medium answers scored
at least `95` legal accuracy. Stop the loop. Preserve map v8 and revision v19
as the observed four-question prompt pair. Do not promote it as an application
default or infer unseen-question or cross-model transfer from this loop.

## Purpose

Test whether small, generic JIT prompt changes can remove the legal errors seen
across denial, accepted-counteroffer, Regulation B-only, and FCRA-only matters.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Frozen prior evidence and initial hypothesis. |
| `test-protocol-v1.md` | Frozen design, change rule, and stop rule. |
| `source-coverage-v1.md` | Candidate and evaluator source alignment. |
| `iterations/*/freeze-manifest-v1.json` | Exact per-iteration inputs and hashes. |
| `run-log-v1.md` | Calls, prompt changes, outcomes, and deviations. |
| `analysis-v1.json` | Machine-readable scores and cause findings. |
| `manual-review-v1.md` | Answer-level and judge review. |
| `results-v1.md` | Full dimension results and decision. |

## Scope boundary

The experiment changed prompts only. It did not change application code,
components, schemas, facts, sources, drafts, private controls, models, efforts,
or the judge. Each logical call used fresh run-level context. Calls ran in
parallel waves of four.
