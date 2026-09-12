# Gemini 3.7 Flash Selector Historical Top-Pair Replay V1 — Test Protocol

Status: **frozen**

## Decision question

Can Gemini 3.7 Flash Medium select the stored higher historical primary Sol
Medium aggregate answer when given the exact same 56 blinded legal-answer
pairs, source material, prompt, and output schema used in the Luna selector
replay?

## Primary hypothesis and rival

- Primary hypothesis: Gemini selects the stored higher aggregate in at least
  45 of 56 cells.
- Rival: Gemini follows label, style, or its own narrow legal-path preference
  rather than the historical five-dimension score.

## Unit, arms, and held constants

The unit is one historical primary-judge top-two pair. Candidate A and
Candidate B are the exact answer files from the upstream schedule. The
historical higher answer is Candidate A in 28 cells and Candidate B in 28.
Gemini sees no scores, source experiment names, evaluator checks, or answer
paths. The only changed factor from the Luna replay is selector identity:
`antigravity / gemini-3.7-flash-medium / medium` replaces
`chatgpt / gpt-5.6-luna / medium`.

## Endpoint and decision rule

The primary endpoint is exact selection of the upstream stored higher
aggregate. Report counts, rate, Wilson interval, historical score retained,
per-benchmark results, label position, score-gap bands, and the full list of
selection losses. The 45/56 screen is a comparison screen only; it does not
establish legal truth, an observed legal-quality leader, or an application
default.

## Execution rules

One structured call per cell. A usable result must select Candidate A or B and
give at least 20 characters of reasoning. No retries for a weak but usable
answer. Preserve failed calls and do not replace them. Stop if the frozen
source hashes or answer hashes do not match.

## Resource and scope rules

Expected new calls: 56 selectors. New candidate-answer calls: 0. New judge
calls: 0. Resource observations are descriptive only. The run must not modify
the frozen upstream schedule or any prior result.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and source exposure reviewed.
- [x] Candidate/evaluator separation verified.
- [x] Gemini model and schema verified in prior compatible runs.
- [x] Upstream schedule and label balance checked.
- [x] Expected calls reconcile: 56 selectors, zero other calls.
- [x] Exact local inputs and upstream schedule hashed.
