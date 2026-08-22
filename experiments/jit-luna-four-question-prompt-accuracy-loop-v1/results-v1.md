# Luna four-question JIT prompt accuracy loop — Results, Version 1

Status: **complete; stopped after iteration 5**

## Decision

Iteration 5 met the predeclared stop rule. Its four legal-accuracy scores were
`97`, `96`, `97`, and `99`. Preserve map v8 and revision v19 as the observed
leader for these four Luna Medium samples. Do not promote the prompts or claim
unseen-question, repeatability, or cross-model transfer.

## Integrity

Five iterations completed 20 maps, 20 revisions, and 20 isolated judgments.
All 60 calls succeeded on attempt 1. Each logical call used fresh run-level
context. Each stage used the maximum planned parallel wave of four. All finals
were usable. Iteration 5 stayed within each question's word limit. There were
no protocol deviations or extra score calls.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Prompt-only change | One generic prompt behavior per iteration | Met | Pass |
| Isolation | Fresh context per logical call | Met for 60 calls | Pass |
| Stop | Every question accuracy at least 95 in one iteration | Iteration 5: 97/96/97/99 | Pass |
| Maximum | At most 100 iterations | Stopped at 5 | Pass |

## Scores after every loop

Dimension order is accuracy / coverage / usefulness / support / communication.

| Iteration | Denial | Counteroffer | RB-only | FCRA-only |
|---:|---|---|---|---|
| 1 | 94/98/95/88/97 (94.600) | 94/87/96/94/93 (92.550) | 98/99/98/97/97 (98.000) | 99/98/99/99/98 (98.650) |
| 2 | 98/99/95/98/97 (97.550) | 89/93/87/96/94 (91.150) | 97/97/95/96/95 (96.250) | 98/96/96/99/97 (97.150) |
| 3 | 94/97/91/96/94 (94.450) | 97/88/91/98/96 (93.600) | 97/99/97/98/96 (97.550) | 99/97/98/99/98 (98.200) |
| 4 | 97/98/94/98/96 (96.700) | 78/94/76/96/88 (85.300) | 99/99/97/98/97 (98.250) | 100/98/99/100/99 (99.200) |
| 5 | 97/100/95/97/96 (97.250) | 96/89/93/96/94 (93.450) | 97/97/96/98/95 (96.750) | 99/97/98/99/98 (98.200) |

## Mean quality by iteration

| Iteration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 95.950 | 96.25 | 95.50 | 97.00 | 94.50 | 96.25 |
| 2 | 95.525 | 95.50 | 96.25 | 93.25 | 97.25 | 95.75 |
| 3 | 95.950 | 96.75 | 95.25 | 94.25 | 97.75 | 96.00 |
| 4 | 94.863 | 93.50 | 97.25 | 91.50 | 98.00 | 95.00 |
| 5 | 96.413 | 97.25 | 95.75 | 95.50 | 97.50 | 95.75 |

## Cause analysis

The initial hypothesis was only partly correct. Fixed-fact branch expansion did
cause the iteration 2 counteroffer and iteration 3 denial losses. It did not
explain the largest loss. In iteration 4, the map was correct. The final
revision converted a one-way exception into a false choice between notices.
The v19 rule made the writer test whether each side of an “or” independently
satisfied all grouped duties. That removed the legal error and raised
counteroffer accuracy from 78 to 96.

Revision v18 improved source precision and requested-content enumeration, but
it was not fully reliable. Iteration 5 counteroffer still cited the standard
notice list rather than stating it. This reduced coverage to 89 but did not
reduce accuracy below the stop threshold.

## Resource measurements

- Calls: 60 successful; no retries.
- Candidate latency reported by wrappers: 1,560,080 ms summed across calls.
- Judge latency: 853,942 ms summed across calls.
- Total summed call latency: about 2,414 seconds. Calls ran in parallel, so this
  is not wall-clock duration.
- Token and monetary-cost values were not available from these wrappers.
- Prompt changes: four small generic additions after the baseline.

## Limits

These were four known questions and one sample per prompt pair. The test used
only Luna Medium and Sol Medium. Iterations were selected after viewing prior
results. Generic wording reduces direct question overfit, but it does not
remove adaptive overfit risk. The result does not prove prompt stability.

## Next step

If separately authorized, run a repeated, unseen-question transfer test with
map v8 and revision v19 held fixed. Include another candidate model. Do not add
more prompt rules from this stopped loop before that test.
