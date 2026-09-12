# Comparative Branch Resolution Terra and Luna V1 — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-25 | label schedule | 1 | Randomized five-way label-balance audit | Invalid: position-count spreads were 2 to 4 | No | `initial-label-schedule-invalid-v1.json` | Preserved setup correction before calls |
| 2026-08-25 | setup | 2 | Latin-rotation source, separation, model, schema, path, count, and blind-label no-call preflight | Passed; each arm appears in each position once or twice | No | `freeze-manifest-v1.json` | No |
| 2026-08-25 | six no-objection cells | — | Deterministic rule execution | Exact shared answer selected; zero model calls | No | `run-v1/*/` | No |
| 2026-08-25 | terra_medium:FC18-N2 comparison | 1 | Terra Medium whole-answer comparison | `alternative_wins`; selected known-wrong direct revision | No | `run-v1/terra_medium/FC18-N2/` | No |
| 2026-08-25 | luna_medium:FC-18 comparison | 1 | Luna Medium whole-answer comparison | `alternative_wins`; selected correct direct revision | No | `run-v1/luna_medium/FC-18/` | No |
| 2026-08-25 | luna_medium:FC18-N2 comparison | 1 | Luna Medium whole-answer comparison | Evidence invalid: alternative quote was model analysis, not source text | Yes | `run-v1/luna_medium/FC18-N2/comparison/attempt-1/` | Frozen malformed-output retry |
| 2026-08-25 | luna_medium:FC18-N2 comparison | 2 | Retry with same frozen input | `alternative_wins`; selected direct revision | No | `run-v1/luna_medium/FC18-N2/comparison/attempt-2/` | No |
| 2026-08-25 | luna_medium:W1 comparison | 1 | Luna Medium whole-answer comparison | Substantively `neither_passes`, but safe-action quote used ellipsis and failed literal validation | Yes | `run-v1/luna_medium/W1CCOUNTEROFFER-N4/comparison/attempt-1/` | Frozen malformed-output retry |
| 2026-08-25 | luna_medium:W1 comparison | 2 | Retry with same frozen input | Changed disposition to `alternative_wins`; selected direct revision | No | `run-v1/luna_medium/W1CCOUNTEROFFER-N4/comparison/attempt-2/` | No |
| 2026-08-25 | candidate freeze | 1 | Hash all five arms for eight cells | Passed; 40 answers | No | `candidate-freeze-v1.json` | No |
| 2026-08-25 | Sol Medium judgments | 1 | Eight concurrent blind five-way judgments | Eight complete; no retry | No | `judge-manifest-sol-v1.jsonl` | No |
| 2026-08-25 | analysis | 1 | Recompute pooled, lane, dimension, item, guard, hash, call, and latency results | Passed | No | `analysis-v1.json` | No |

## Deviations from frozen protocol

The initial label schedule was invalid and replaced before any model call. The
failed schedule and exact prior-freeze hash are preserved. This is a setup
correction, not a result exclusion. Two candidate retries followed the frozen
evidence-validation rule. The W1 retry changed the substantive disposition;
both attempts remain part of the interpretation.
