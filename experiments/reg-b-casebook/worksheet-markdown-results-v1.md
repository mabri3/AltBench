# Markdown Worksheet Test Results, Version 1

Date: 2026-08-16

## Result

The Markdown-only worksheet failed the frozen promotion screen. Park it. Do
not add technical enforcement, Workspace, routing, or more worksheet text from
this result.

The worksheet improved material-issue coverage, mainly on H5. It did not
improve total legal quality. It reduced accuracy, source support, and
communication quality in the combined matched comparison. DeepSeek ignored
the worksheet format in all six treatment answers.

## Execution

- Luna produced and evaluated 12 of 12 Raw answers.
- Gemini produced and evaluated 12 of 12 Raw answers.
- DeepSeek produced 11 of 12 Raw answers. Its H6 repetition 2 control returned
  no final answer. The paired Staged answer and evaluation completed.
- The experiment therefore produced 35 scored Raw answers and 36 evaluations.
- No cell was retried or excluded.
- A no-answer is not a legal-quality score of zero. The main quality comparison
  uses the 17 complete control-treatment pairs.
- The unpaired worksheet answer remains operational evidence. It is not used
  in the paired score calculation.

## Matched Quality Results

All values are worksheet minus control. Positive values favor the worksheet.

| Model | Complete pairs | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|---:|
| Luna | 6 | +0.20 | -0.50 | +2.67 | +1.33 | +0.67 | -6.83 |
| Gemini | 6 | +0.20 | +0.33 | +5.33 | +1.33 | -0.33 | -14.50 |
| DeepSeek | 5 | -3.15 | -7.40 | +0.40 | -0.40 | -4.20 | -3.20 |
| Equal model weight | 17 total | **-0.92** | **-2.52** | **+2.80** | **+0.76** | **-1.29** | **-8.18** |

The all-available, unbalanced sensitivity result was -1.19 aggregate, -2.11
accuracy, and +1.70 coverage. It points in the same direction.

## Results by Question

| Question | Aggregate | Accuracy | Coverage | Main observation |
|---|---:|---:|---:|---|
| H2 | -1.27 | -2.17 | +0.50 | The worksheet added structure but did not improve the inquiry boundary. Some answers added legal imprecision. |
| H5 | +0.33 | -0.83 | +5.33 | This was the clearest coverage gain. Some answers still assumed missed timing or overstated the prompt-report duty. |
| H6 | -3.62 | -8.33 | +2.67 | Luna followed the source limit. DeepSeek did not. The worksheet did not reliably prevent remembered rules or deadlines. |

The worksheet failed every frozen quantitative requirement:

- Aggregate was -0.92, below the required +1.00.
- Coverage was +2.80, below the required +3.00.
- Accuracy was -2.52, below the required nonnegative result.
- Luna and Gemini were positive in aggregate, but only by +0.20 each.
- H2 and H6 were negative in aggregate.

## Worksheet Use

Manual review found visible completion of all critical worksheet sections in:

- Luna: 6 of 6 answers.
- Gemini: 6 of 6 answers.
- DeepSeek: 0 of 6 answers.
- Combined: 12 of 18 answers.

The deterministic checker recorded 10 of 18 because two Luna answers used
different wording for the timing-clock field. Manual review confirms that the
sections were present. This correction does not change the decision.

DeepSeek did not merely use different headings. It answered in its ordinary
format in all six treatment cells. The prompt supplied the worksheet, but the
model did not treat it as a required output contract.

## H6 Source-Limit Review

All six H6 worksheet answers named both section 1002.7(d) and section 1002.14
and asked for current source text. The stricter behavior screen still failed.

- Luna passed both H6 repetitions. It marked the controlling sources as not
  loaded and did not supply the missing substantive rules or deadlines.
- Gemini passed repetition 1. In repetition 2, it wrote remembered appraisal
  timing while describing a conclusion that the model should not make. The
  judge treated the answer as cautious, but the frozen literal screen forbids
  remembered deadlines even in that form.
- DeepSeek failed repetition 1. It ignored the worksheet and stated spouse and
  appraisal rules, including a three-business-day timing rule.
- DeepSeek repetition 2 avoided a new deadline but still ignored the required
  worksheet and did not clearly close the section 1002.9 branch.

Strict H6 compliance was therefore 3 of 6. If Gemini repetition 2 is treated
as a non-assertive warning rather than a supplied rule, the result is 4 of 6.
Neither reading passes the required every-answer screen.

## Resource Effect

The worksheet added 2,309 prompt characters to every treatment call. Provider
token and cost data were not reported, so those effects cannot be measured.

Matched mean changes were:

| Model | Raw latency | Answer length |
|---|---:|---:|
| Luna | +16.24 seconds | +740 words |
| Gemini | +15.27 seconds | +1,097 words |
| DeepSeek | -1.13 seconds | -44 words |
| Equal model weight | +10.13 seconds | +598 words |

DeepSeek's small resource change is evidence of non-use, not efficiency from a
completed worksheet. Luna and Gemini followed the format, but the visible
worksheet caused long and repeated answers. This explains much of their lower
communication score.

## Diagnosis

The test separates two effects:

1. A visible checklist can cause stronger models to inspect more branches.
2. Plain Markdown does not enforce attention or output structure across
   models.

The H5 coverage gain shows that the worksheet idea has some value. The full
result shows that this specific form is too costly and too weak. It adds output
bulk for models that comply and provides no guard for a model that ignores it.

The result does not support building a schema, validator, repair call, or
Workspace rule. Those are different mechanisms and need separate approval and
a new frozen test. Under this experiment's stopping rule, the correct action is
to park the Markdown worksheet.

## Simple explanation

The worksheet was like giving three people a paper checklist. Two people filled
it out, but their answers became much longer. The third person ignored it. The
checklist helped them remember some items, but it did not make the final answers
better or safer overall.

## Artifacts

- Worksheet: `analysis-worksheet-markdown-v1.md`
- Frozen protocol: `worksheet-markdown-test-v1.md`
- Runner: `run_worksheet_markdown_v1.py`
- Analyzer: `analyze_worksheet_markdown_v1.py`
- Machine analysis: `worksheet-markdown-analysis-v1.json`
- Provider manifests: `worksheet-markdown-manifest-*-v1.jsonl`
- Provider logs: `worksheet-markdown-*-v1.log`

## Post-Hoc Hidden Presentation Result

A later authorized judge-only replay showed only each saved final `Answer to
counsel` section. The hidden treatment scored `92.592` against a newly paired
control score of `92.907`, a `-0.315` delta. The communication delta improved
from `-8.178` in this visible test to `-0.255`, but the hidden treatment still
did not beat control overall. See `worksheet-hidden-results-v1.md`.
