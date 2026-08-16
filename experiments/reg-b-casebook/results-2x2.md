# Regulation B Casebook 2×2 Result

Status: six paired runs and six blinded evaluations complete

Run date: `2026-08-15`

## Result

The casebook improved the mean automated quality score in both arms. Raw gained
`1.98` points. Staged gained `3.42` points. Each of the three matched
casebook repetitions scored above its same-arm baseline repetition.

The result supports keeping the casebook candidate and testing a larger set of
held-back questions. It does not yet prove that analogy caused the gain. The
casebook also supplies a compact explanation of the governing rules. A later
test needs a rule-summary control with the same legal content but no examples.

Standard Staged did not earn its added cost in this test. Without the casebook,
it scored `0.67` below Raw. With the casebook, it scored only `0.77` above Raw
while using three calls instead of one and about three times the tokens.

## Frozen design

- Question: the exact automated-prequalification starter question.
- Baseline sources: CFPB §§ 1002.9 and 1002.2.
- Treatment source: baseline sources plus `casebook-v1.md`.
- Model: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Memory: `full_context`.
- Staged flow: Analyze → Research → Answer.
- Workspace: disabled.
- External research: disabled.
- Plugins: none.
- Candidate and judge prompt hashes: identical across all six runs.
- Run order: baseline 1, casebook 1, baseline 2, casebook 2, baseline 3,
  casebook 3.

Run History reports exactly one changed setup variable: Starting sources.
Baseline setup is `16b759955059`. Casebook setup is `adb8118cb1aa`.

## Trial scores

| Repetition | Baseline Raw | Casebook Raw | Raw change | Baseline Staged | Casebook Staged | Staged change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 92.00 | 95.90 | +3.90 | 89.55 | 95.70 | +6.15 |
| 2 | 91.45 | 93.20 | +1.75 | 92.40 | 92.90 | +0.50 |
| 3 | 92.35 | 92.65 | +0.30 | 91.85 | 95.45 | +3.60 |
| Mean | 91.93 | 93.92 | +1.98 | 91.27 | 94.68 | +3.42 |

The 2×2 interaction is `+1.43`: staging increased the measured casebook effect
by 1.43 points. With only three repetitions per cell, this is descriptive, not
a stable effect estimate.

## Mean dimension scores

| Cell | Accuracy | Coverage | Usefulness | Source support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: |
| Raw, no casebook | 89.67 | 93.67 | 93.33 | 94.33 | 88.00 |
| Raw, casebook | 93.33 | 94.67 | 95.33 | 93.00 | 92.33 |
| Staged, no casebook | 88.67 | 92.00 | 92.67 | 94.00 | 90.33 |
| Staged, casebook | 95.33 | 94.00 | 93.67 | 95.67 | 95.00 |

The casebook gain was not only writing style. Accuracy gained `3.67` points in
Raw and `6.67` points in Staged. Coverage and usefulness also improved. Raw
source support fell `1.33` points, which should remain a review item.

## Manual checklist scan

This is an assistant audit of the saved answers. It is not an independent
lawyer review.

`Pass / Partial / Fail` counts are across the three answers in each cell.
Partial means the main rule was present but the answer included a material
qualification or omission.

| Checklist item | Raw baseline | Raw casebook | Staged baseline | Staged casebook | Note |
| --- | ---: | ---: | ---: | ---: | --- |
| Inquiry versus application | 3/0/0 | 3/0/0 | 3/0/0 | 3/0/0 | All answers said product labels do not control. |
| Accepted or used counteroffer versus unaccepted | 1/2/0 | 2/1/0 | 1/2/0 | 3/0/0 | The casebook reduced accepted-counteroffer errors and omissions. |
| Combined notice and 90-day outside deadline | 1/2/0 | 3/0/0 | 3/0/0 | 3/0/0 | Raw baseline omitted or blurred the combined option twice. |
| 30-day completed-application rule | 3/0/0 | 3/0/0 | 3/0/0 | 3/0/0 | Present in every answer. |
| Written notice contents and both reason paths | 3/0/0 | 3/0/0 | 3/0/0 | 3/0/0 | Present in every answer. |
| Actual, specific principal reasons | 3/0/0 | 3/0/0 | 3/0/0 | 3/0/0 | Present in every answer. |
| No false fixed cap on Regulation B reasons | 3/0/0 | 3/0/0 | 3/0/0 | 3/0/0 | All treated four as guidance, not a hard cap. |
| FCRA is separate and conditional | 0/3/0 | 3/0/0 | 0/3/0 | 3/0/0 | Baseline answers repeatedly overstated score or bank-data triggers. |
| Useful product steps and unresolved facts | 3/0/0 | 3/0/0 | 3/0/0 | 3/0/0 | Present in every answer. |
| No copied example facts | 3/0/0 | 3/0/0 | 3/0/0 | 3/0/0 | No casebook dollar amount, product, or other foreign fact appeared. |

One casebook Raw answer referred to Examples 1 through 5 by number. It did not
copy their facts or treat them as authority. This proves visible example use,
but it also shows that the run cannot separate analogy from direct reuse.

## Resources

| Cell | Calls | Mean tokens | Mean latency | Mean answer characters |
| --- | ---: | ---: | ---: | ---: |
| Raw, no casebook | 1 | 11,717 | 8.98 s | 6,656 |
| Raw, casebook | 1 | 14,772 | 7.17 s | 5,006 |
| Staged, no casebook | 3 | 36,500 | 17.53 s | 4,553 |
| Staged, casebook | 3 | 46,782 | 16.40 s | 4,557 |

The casebook added about `26%` input/output tokens to Raw and `28%` to Staged.
Calls did not change. Reported cost was unavailable. The lower treatment latency
is ordinary provider variation and is not evidence that the casebook is faster.

## Run artifacts

| Condition | Repetition | Run ID |
| --- | ---: | --- |
| Baseline | 1 | `159bf0e20ecc48f799b1cb805887e633` |
| Casebook | 1 | `143f6c45f9fb43aba08b0f975b7abd34` |
| Baseline | 2 | `d2f8adf7893e40bd96c0af33095e2c2e` |
| Casebook | 2 | `480dddea0d9d416096f326a06c7b3377` |
| Baseline | 3 | `354324b15b6047c69a5cbe6e3d096cb3` |
| Casebook | 3 | `099a6f723cdc47f2bf3f30564b502124` |

All arms answered. All six evaluations completed. No run diagnostic or source
failure occurred. The temporary Harness SHA-256 is
`229ae3e507ef525d83a1631a22dabcab6fb1f6d15e423c96b878feb4c504f9b5`.
The saved Harness remained unchanged at
`110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

## Decision

- Keep `casebook-v1.md` as a successful bounded candidate.
- Do not promote it to a legal authority or default source before lawyer review.
- It earned a larger held-back-question experiment.
- Do not promote standard Staged from this result. Raw plus casebook is the
  simpler current candidate.
- Before claiming an analogy effect, compare official sources, a matched rule
  summary, and worked examples over several held-back questions.
