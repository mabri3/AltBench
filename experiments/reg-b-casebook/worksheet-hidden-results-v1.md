# Hidden Worksheet Judge-Only Results, Version 1

Date: 2026-08-16

## Result

Showing only the final counsel section removed the large communication penalty,
but it did not make the worksheet treatment better than the control overall.

In the new paired evaluation, the hidden treatment scored `92.592`. The same
new judges scored the controls `92.907`. Hidden minus control was `-0.315`.

This is much closer than the original visible result of `-0.917`, but it is
still not a positive combined result.

## Execution

- Seventeen existing complete pairs were re-evaluated.
- Each new blinded Sol Medium call compared the original control with the
  extracted counsel-only treatment answer.
- No candidate answer was regenerated, edited, summarized, or repaired.
- The original DeepSeek H6 repetition 2 control no-answer remained absent.
- All 17 judge calls completed. There was no retry, exclusion, or judge error.
- DeepSeek's five treatment answers remained unchanged because DeepSeek had
  ignored the worksheet format.

## New Paired Scores

| Model | Pairs | Control | Hidden | Hidden minus control | Communication delta |
|---|---:|---:|---:|---:|---:|
| Luna | 6 | 94.317 | 93.292 | -1.025 | -0.666 |
| Gemini | 6 | 92.225 | 92.583 | +0.358 | +0.500 |
| DeepSeek | 5 | 92.180 | 91.900 | -0.280 | -0.600 |
| Equal model weight | 17 total | **92.907** | **92.592** | **-0.315** | **-0.255** |

DeepSeek is useful as a judge-stability reference, not as evidence of hiding.
Its displayed treatment text did not change.

## Dimension Results

All values below are hidden minus control in the new paired evaluations.

| Dimension | Delta |
|---|---:|
| Aggregate | -0.315 |
| Legal accuracy | -0.877 |
| Material issue coverage | +0.345 |
| Practical usefulness | -0.022 |
| Source support | -0.723 |
| Communication | -0.255 |

The hidden answer was effectively tied with the control on communication. It
did not receive the large communication penalty applied to the visible
worksheet.

## Visible Versus Hidden Results

These are two separate judge batches. Compare paired deltas, not only absolute
scores.

| Presentation | Control | Treatment | Treatment minus control | Communication delta |
|---|---:|---:|---:|---:|
| Original visible worksheet | 93.223 | 92.306 | -0.917 | -8.178 |
| New hidden worksheet | 92.907 | 92.592 | -0.315 | -0.255 |
| Change in paired delta | — | — | **+0.602** | **+7.923** |

The new control mean was 0.316 below the old control mean. This small shift is
evidence of ordinary judge variation. The paired design controls that variation
inside each batch.

For Luna and Gemini, whose displayed text actually changed, hiding improved
the communication delta by 10.583 points compared with the visible batch. It
did not establish an aggregate gain. Their new equal-model aggregate delta was
`-0.334`.

## Results by Question

| Question | Hidden minus control | Accuracy | Coverage | Communication |
|---|---:|---:|---:|---:|
| H2 | -1.600 | -3.334 | -1.500 | -0.666 |
| H5 | +0.366 | +1.500 | -0.167 | +0.167 |
| H6 | -0.100 | -3.000 | +4.333 | -1.167 |

- H2 declined because some final counsel sections compressed or overstated the
  future application boundary. Some omitted the complete sequence of personal
  information, evaluation, negative decision, and communication.
- H5 was slightly positive. Some final sections still omitted the branch that
  requires the creditor to state the actual principal reason when sufficient
  information supports a denial for another reason.
- H6 was effectively tied. The final sections correctly identified the missing
  sections, but some omitted detailed facts or a request for other applicable
  official guidance.

## Length and Judge Resources

- Luna removed a mean of 809 words per answer.
- Gemini removed a mean of 1,120 words per answer.
- DeepSeek removed zero words.
- Across all 17 pairs, the mean removal was 681 words.
- Across only the 12 answers that contained worksheets, the mean removal was
  about 965 words.
- Mean judge latency was 55.78 seconds. Total judge compute latency was 15.80
  minutes. The three model lanes ran concurrently.
- The judge exposed no token or cost data.

## Interpretation

The visible worksheet caused the communication problem. Hiding it recovered
almost the entire communication gap. However, the worksheet also contained
legal details that were not always repeated in the final counsel section.
Removing it therefore traded presentation quality for some accuracy, coverage,
or source detail.

The result supports separating internal analysis from the user-facing answer.
It does not show that the current worksheet improves legal quality. It also
does not prove that a future model will reason the same way if the worksheet is
hidden during generation. This test hid saved text after generation.

## Simple explanation

Removing the scratch paper made the answer much easier to read. It also removed
some useful notes that never made it into the final answer. The final answer
was almost as good as the control, but it was not better.

## Artifacts

- Protocol: `worksheet-hidden-test-v1.md`
- Frozen inputs: `worksheet-hidden-inputs-v1.json`
- Preparation: `prepare_worksheet_hidden_v1.py`
- Runner: `run_worksheet_hidden_v1.py`
- Analyzer: `analyze_worksheet_hidden_v1.py`
- Machine analysis: `worksheet-hidden-analysis-v1.json`
- Judge artifacts: `worksheet-hidden-judge-v1/`
- Provider manifests: `worksheet-hidden-manifest-*-v1.jsonl`

