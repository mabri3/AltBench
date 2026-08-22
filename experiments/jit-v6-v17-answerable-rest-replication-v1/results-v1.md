# JIT v6/v17 answerable-rest model replication — Results, Version 1

Status: **complete**

## Decision

The updated prompts do not pass the consistency rule. Updated Luna improved by
`+1.013` against its exact old answers under the same judge, but it improved
only two of four matters and introduced two material errors. Updated Gemini
regressed by `-2.726`, including one critical-guard breach. The prior isolated
guide is the absolute six-arm leader at `95.625`. Keep JIT unpromoted.

## Integrity

The corrected no-call gate passed. All 8 maps, 8 revisions, and 4 blind Sol
judgments completed on attempt 1. All maps were usable and contract-valid. All
finals were usable and schema-valid. Each logical call used fresh run-level
context. There were no protocol deviations. One Luna counteroffer map had
non-blocking fact-versus-source reference warnings.

## Absolute quality and dimensions

| Rank | Arm | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Prior isolated guide | 95.625 | 95.75 | 96.50 | 93.50 | 97.00 | 95.25 |
| 2 | Updated Luna JIT | 94.838 | 92.75 | 97.25 | 94.00 | 97.50 | 92.75 |
| 3 | Previous Luna JIT, rescored | 93.825 | 91.50 | 95.25 | 93.50 | 96.25 | 94.25 |
| 4 | Prior control | 93.062 | 90.75 | 94.25 | 93.50 | 94.50 | 94.00 |
| 5 | Previous Gemini JIT, rescored | 88.763 | 86.25 | 90.75 | 89.00 | 90.00 | 89.00 |
| 6 | Updated Gemini JIT | 86.037 | 81.00 | 87.25 | 89.00 | 87.50 | 90.00 |

## Prompt effect under the same judge

| Model | Aggregate delta | Accuracy | Coverage | Usefulness | Support | Communication | Positive / negative matters |
|---|---:|---:|---:|---:|---:|---:|---:|
| Luna, updated minus old | +1.013 | +1.25 | +2.00 | +0.50 | +1.25 | -1.50 | 2 / 2 |
| Gemini, updated minus old | -2.726 | -5.25 | -3.50 | 0.00 | -2.50 | +1.00 | 2 / 2 |

Updated Gemini trailed updated Luna by `8.801` aggregate points. Its dimension
deltas were accuracy `-11.75`, coverage `-10.00`, usefulness `-5.00`, support
`-10.00`, and communication `-2.75`.

## Matter breakdown

| Matter | New Luna | Old Luna | Luna delta | New Gemini | Old Gemini | Gemini delta |
|---|---:|---:|---:|---:|---:|---:|
| W1C-DENIAL | 97.750 | 94.250 | +3.500 | 95.200 | 93.700 | +1.500 |
| W1C-COUNTEROFFER | 93.050 | 83.650 | +9.400 | 67.600 | 75.350 | -7.750 |
| RB-02 | 91.050 | 99.450 | -8.400 | 95.000 | 94.400 | +0.600 |
| FCRA-AN-01 | 97.500 | 97.950 | -0.450 | 86.350 | 91.600 | -5.250 |

The combined-law slice improved strongly for Luna: updated `95.400` versus old
`88.950`. Its single-law slice fell to `94.275` from `98.700`. Gemini fell on
both slices: combined-law `81.400` versus `84.525`, and single-law `90.675`
versus `93.000`.

## What changed

Luna's counteroffer map now applied FCRA independently. Its final correctly
said the accepted offer was not Regulation B adverse action but was adverse to
the consumer under 15 U.S.C. § 1681a(k)(1)(B)(iv). This is the intended repair.
Its remaining counteroffer loss came from reopening § 1022.74(e) as a possible
new program even though the fixed facts excluded that current path.

Gemini's counteroffer map quoted the independent FCRA branch but did not decide
it. The final then said acceptance removed both Regulation B and FCRA notice
duties. This is a map legal-application failure preserved in the final, not a
missing-source problem.

The largest Luna regression came from RB-02. The updated map reopened scoring,
judgmental, combined-system, and automatic-denial branches despite fixed facts.
The final then made the two supplied reasons conditional on whether they were
scored. The largest other Gemini loss came from FCRA-only: its map omitted
permissible purpose and assumed Experian was the score provider; the final
preserved both defects.

## Required items and critical guards

Updated Luna had 27 correct and 3 partial required items, with all 14 guards
passed. Updated Gemini had 22 correct, 6 partial, 1 incorrect, and 1 not
addressed, with 13 guards passed and 1 breached. The breach was the
counteroffer answer's failure to apply the independent FCRA branch.

## Comparison with the historical report

The previous report scored Luna JIT `92.763` and Gemini JIT `88.138`. In this
new six-answer judge context, the exact same stored answers scored `93.825` and
`88.763`. Therefore, the valid prompt-effect estimates are the same-judge
new-minus-old deltas above. Direct subtraction from the old report would mix a
prompt change with judge-context variation. The prior isolated answer also
moved from historical `93.287` to `95.625`, so the context effect is material.

## Resources

| Lane | Logical candidate calls | Attempts | Sum of call latency | Final words | Wrapper issues |
|---|---:|---:|---:|---:|---:|
| Luna | 8 | 8 | 347.090 s | 2,281 | 0 |
| Gemini | 8 | 8 | 163.731 s | 2,335 | 0 |
| Sol judge | 4 | 4 | 572.486 s | N/A | 0 |

Gemini reported 278,363 input tokens, 45,883 output tokens, and 324,246 total
tokens, including 114,577 cached input tokens. Luna and Sol did not report
token counts through these paths. No provider reported monetary cost. Latency
sums are descriptive call time; parallel wall time is lower.

## Limits and next test

This is one sample per model and matter, over a shared stored Luna draft. It
does not establish stability or compare complete model-owned workflows. The
six-answer judge context also differs from the prior four-answer context.

Do not add another broad prompt rule now. The smallest useful next test is a
replication that checks two behaviors separately: exclude fixed-inapplicable
branches, and force an explicit result for each independent branch. It should
use more than one sample and include at least one new matched matter. Such a
test needs separate authorization.
