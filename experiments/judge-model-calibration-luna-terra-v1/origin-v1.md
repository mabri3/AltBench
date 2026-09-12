# Luna and Terra Medium judge calibration against Sol Medium — Origin

Status: **frozen before calls**

## Decision at stake

Decide whether Luna Medium or Terra Medium can provide substantially the same
evaluation utility as Sol Medium on the existing reviewed Wave 1C evaluator
corpus. This is a judge-screening decision, not an application-default decision.

## Discussion summary

On 2026-08-23, the user asked to judge 10 to 15 previously answered questions
or answers with ChatGPT Luna Medium and ChatGPT Terra Medium, then compare those
judgments with Sol Medium. The purpose is to learn whether a less capable model
can give similar evaluation utility at lower resource cost.

The closest reviewed corpus contains 12 exact answers across four legal
questions. Prior work found that the old compact evaluator was not ready as a
0-100 ruler. A reviewed v2 package and prompt already exist but have not been
calibrated. The repository rule therefore requires Sol v2 calibration before a
cheaper judge can be tested.

Before freeze, the user added that Luna and Terra must also grade with the
sample answers stored in the repository. The design therefore includes matched
package-only and sample-answer-only contexts for every judge. The sample-only
context excludes the required items, guards, source map, and all other package
text.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `calibration/w1c-evaluator-v2/` | Twelve frozen answers, source-adjudicated rankings, seven confirmed material findings, and reviewed v2 evaluator packages exist. | Strong setup evidence. | The v2 evaluator has not been run. |
| `experiments/w1c-compact-evaluator-package-v1/` | The old compact judge found 7/7 material findings and 4/4 winners twice, but had about -8 score bias and failed repeat gates. | Direct prior instrument evidence. | Old prompt and packages are not the v2 treatment. |

## Unresolved question

Whether the v2 evaluator first preserves the Sol Medium reference scale,
whether the reviewed sample answer improves it, and, for each ready context,
whether Luna Medium or Terra Medium preserves Sol's score scale,
bands, rankings, winners, and material-error findings on the same 12 answers.

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Test cheaper judges immediately on the old compact key. | The instrument is already `not_ready`, so model and instrument defects would be confounded. |
| Generate 10 to 15 new answers. | Exact reviewed answers already cover the requested sample size and useful quality range. |
