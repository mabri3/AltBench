# Wave 1C bounded prompt and material bridge repairs — Results, Version 1

Status: **complete**

## Decision

The **bounded prompt is the observed paired-effect leader and the only repair
that moved both model lanes upward**. It improved Luna by `+4.800` and Gemini
by `+0.183`. It also used less added context than the material repair. The
material bridge improved Luna by `+3.500` but reduced Gemini by `-1.833`, with
all three Gemini pairs negative.

Neither repair is a consistent shared leader under the frozen rule. The
bounded prompt caused one real Luna content loss: one answer omitted the
FCRA 60-day free-report period. The material bridge caused one Luna and one
Gemini FCRA-content loss. Do not promote either as a default from this one
question. Park the material repair. Carry only the bounded prompt into a new
combined-law transfer question if another test is desired.

## Simple explanation

Reusing the old control worked. Each new answer started from the exact work
that produced its old control answer. The old answer and new answer were then
graded together. This saved new control work without weakening the matched
comparison.

The short prompt helped Luna and did not materially hurt Gemini. The larger
packet repair helped Luna but made Gemini leave out more FCRA content. It did
not raise all boats.

## Integrity

- `48/48` new candidate calls completed on attempt 1.
- `12/12` new final answers contained usable text.
- `4/4` blind Sol Medium judge calls completed on attempt 1.
- Six stored controls and twelve verified single-law records matched their
  frozen hashes.
- No new control, draft, Regulation B path, or FCRA path call occurred.
- Each new answer used the exact verified records that produced its stored
  control.
- The repairs were never combined.
- No protocol deviation occurred.

## What was supplied

| Repair | New candidate-visible material | Repetition | Total added word occurrences |
|---|---:|---:|---:|
| Bounded prompt | 53 prompt words | Integration and integration verification | 106 |
| Material bridge | 115 net packet words across corrected R7, C1, and P4 text | Packet loaded at both integration stages | 230 |

The official authority, fixed facts, verified single-law records, core prompt,
prose stage, final accounting, models, and final word limit remained unchanged.

## Absolute quality within each blind comparison

The same stored controls received different scores in separate judge calls.
Therefore, compare each repair only with the control in its own call.

| Comparison | Model | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Sources | Communication |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Bounded prompt | Luna | Stored control | 92.917 | 93.333 | 90.333 | 93.667 | 94.000 | 95.000 |
| Bounded prompt | Luna | Repair | **97.717** | **97.667** | **98.667** | **98.000** | **97.000** | **96.000** |
| Bounded prompt | Gemini | Stored control | 94.600 | 94.333 | **95.333** | **94.333** | 95.333 | 93.000 |
| Bounded prompt | Gemini | Repair | **94.783** | **95.667** | 95.000 | 93.000 | **96.000** | **93.333** |
| Material bridge | Luna | Stored control | 90.600 | 89.667 | 91.000 | 91.333 | 89.667 | **92.333** |
| Material bridge | Luna | Repair | **94.100** | **95.667** | **97.000** | **92.000** | **91.667** | 90.000 |
| Material bridge | Gemini | Stored control | **93.017** | **92.333** | **93.000** | **92.000** | 95.333 | **93.667** |
| Material bridge | Gemini | Repair | 91.183 | 89.333 | 90.333 | 91.000 | 95.333 | 93.000 |

## Paired results

| Repair | Model | R1 | R2 | R3 | Mean | Pair signs | Delta SD |
|---|---|---:|---:|---:|---:|---|---:|
| Bounded prompt | Luna | +4.750 | -0.250 | +9.900 | **+4.800** | 2 positive / 1 negative | 5.075 |
| Bounded prompt | Gemini | +0.550 | +0.700 | -0.700 | **+0.183** | 2 positive / 1 negative | 0.769 |
| Material bridge | Luna | +2.600 | -1.750 | +9.650 | **+3.500** | 2 positive / 1 negative | 5.753 |
| Material bridge | Gemini | -1.800 | -1.350 | -2.350 | **-1.833** | 0 positive / 3 negative | 0.501 |

The bounded prompt's equal-model descriptive mean effect was `+2.492`. The
material bridge's was `+0.834`. These pooled values do not replace the separate
model results.

## Dimension changes

| Repair | Model | Accuracy | Coverage | Usefulness | Sources | Communication |
|---|---|---:|---:|---:|---:|---:|
| Bounded prompt | Luna | +4.333 | +8.333 | +4.333 | +3.000 | +1.000 |
| Bounded prompt | Gemini | +1.333 | -0.333 | -1.333 | +0.667 | +0.333 |
| Material bridge | Luna | +6.000 | +6.000 | +0.667 | +2.000 | -2.333 |
| Material bridge | Gemini | -3.000 | -2.667 | -1.000 | 0.000 | -0.667 |

The bounded prompt raised Luna in all five dimensions. Gemini was effectively
flat: small accuracy and source gains offset small coverage and usefulness
losses. The material bridge reduced four of five Gemini dimensions.

## Required items and guards

| Repair | Manual repairs | Manual losses | New-answer guard breaches | Material new errors |
|---|---:|---:|---:|---:|
| Bounded prompt | 5 | 1 | 0 | 0 |
| Material bridge | 2 | 2 | 0 | 0 |

Bounded prompt repaired:

- Luna combined-document result in r1 and r3.
- Luna fifth enquiries factor in r3.
- Gemini combined-document and retention detail in r1.

Its one loss was Luna r1's missing 60-day free-report period.

Material bridge repaired Luna's combined-document result in r1 and r3. Its
losses were the missing 60-day period in Luna r1 and incomplete FCRA consumer
rights in Gemini r1. Gemini r2 and r3 also compressed complete FCRA content
that had been present in the integration records.

Sol marked one additional bounded-prompt Gemini item loss. Manual review
reversed it: the answer chose and supplied the specific-reasons option, so it
did not also need every detail of the unused request-reasons option.

## What caused the difference

| Finding | Evidence | Status |
|---|---|---|
| Both repairs close the target combined-document handoff. | Every new answer gives the affirmative combined-document result. | Verified. |
| The bounded scope avoids the prior Gemini overclosure direction. | Gemini mean is +0.183; no new material error; FCRA source boundary survives. | Supported, not general. |
| Material repair does not raise all boats. | Gemini loses all three pairs and loses accuracy/coverage. | Verified for this question. |
| Gemini material losses occur after correct integration. | Integration records include complete CRA and dispute language; prose/final answers shorten it. | Verified transfer failure. |
| Extra packet emphasis displaced other FCRA content. | The repaired packet repeats the combined rule in R7, C1, and P4; losses appear at compression. | Supported, not isolated from generation variation. |
| New control generation was unnecessary. | Exact upstream/control hashes matched and same-call pairs were valid. | Verified. |

## Judge calibration

Reusing the control exposed judge-call variation:

- The unchanged Luna controls scored `2.25–2.35` points lower in the material
  judge call than in the bounded-prompt call.
- Gemini control shifts ranged from `+0.80` to `-3.40`.
- The exact Luna control r3 fifth-factor statement breached guard 3 in one
  call and passed it in the other.

This does not invalidate the within-call pairs. It means the raw scores from
the two separate judge calls are not one fixed scale. The paired deltas are the
primary result.

## Mechanical findings

- Final field gates passed `3/12`. Most failures were exact-quote or
  source-boundary wrapper defects. All answers remained usable.
- Gemini bounded-prompt r2 was `763` words and was the only over-limit answer.
- Luna material r1 delivered raw JSON rather than ordinary prose.
- Provider-reported Gemini use was `918,255` total tokens across 24 calls.
  Luna token counts and monetary cost were not reported.
- Reuse avoided 30 draft/single-law calls and six new control finals.

## Decision against the “raise all boats” objective

- **Bounded prompt:** best direction. Positive in both models, less added
  context, and no new material legal error. It still fails the strict shared
  gate because of one Luna content loss.
- **Material bridge:** does not advance. It adds more context and consistently
  harms Gemini on this question.
- **Default:** no change.

## Next step

Do not rerun another `W1C-DENIAL` control. If more evidence is wanted, test the
same bounded two-stage prompt on one new answerable-now combined Regulation B
and FCRA question, with a fresh matched control. The supporting result is a
positive direction in both models with no required-item loss. A nonpositive
model lane or any new legal loss falsifies shared transfer.

Do not carry the material bridge forward unchanged and do not combine it with
the bounded prompt.
