# Luna and Terra Medium judge calibration against Sol Medium — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Can Luna Medium or Terra Medium replace Sol Medium for repeated scoring on this
reviewed 12-answer corpus without material loss of score scale, ordering,
winner selection, material-error detection, or repeatability?
Can the repository's reviewed Sol High sample answer, used by itself without
the evaluator package, provide similar utility?

## Decision objective and target population

- Objective: select a lower-capability judge with equivalent evaluation utility.
- Target matters: W1C-DENIAL, W1C-COUNTEROFFER, RB-02, and FCRA-AN-01.
- Target answers: 12 exact stored answers, three per question.
- Target models: ChatGPT gpt-5.6-sol, gpt-5.6-luna, and gpt-5.6-terra, all medium.
- Reference rule: Sol Medium v2 must first pass the frozen calibration gates.
- Replacement rule: a weaker judge must pass every first-pass and repeat gate.

## Primary hypothesis

At least one weaker judge will preserve the Sol Medium v2 scale and legal
decisions within the frozen calibration tolerances in two repetitions.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Evaluator-package defects, not judge capability, cause disagreement. | Sol v2 fails against the historical reviewed anchors. | Run Sol first and stop before weaker judges on failure. |
| A weaker judge ranks answers correctly but uses a different numeric scale. | Rank and winner gates pass while score-error, bias, or band gates fail. | Report scale and structural utility separately. |
| One successful pass is random. | The second label-balanced repetition fails repeat gates. | Run repetition two only after repetition one passes. |

## Experimental unit and eligibility

The primary unit is one exact stored answer. There are 12 answers across four
questions. Each question is judged as one three-answer group. Repetitions are
stability evidence, not new question coverage. No answer is regenerated,
edited, replaced, or excluded after results are known.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Sol package-only | Sol Medium with the reviewed v2 package, with its sample answer removed. | Instrument prerequisite without an exemplar. |
| Sol sample-only | Sol Medium with only the question, fixed facts, reviewed Sol High sample answer, dimensions, and candidate answers. | Sample-answer-only instrument prerequisite. |
| Luna package-only / sample-only | Luna Medium in each matched context. | Judge model; evaluator context is a separate factor. |
| Terra package-only / sample-only | Terra Medium in each matched context. | Judge model; evaluator context is a separate factor. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact predecessor freeze. |
| Evaluator authority | Reviewed v2 package. Package-only removes only the `Reference Answer` section. |
| Sample-only context | Exact reviewed Sol High reference answer stored in each v2 package. No items, guards, source map, or other package text. |
| Answers | Exact 12 stored answer files and hashes. |
| Prompt and schema | `evaluator-prompt-v2.md` plus one common strict schema. |
| Provider and effort | ChatGPT; medium. Model is the only treatment factor. |
| Calls | One grouped call per question and repetition. |
| Labels | Two fixed neutral schedules, reused for all models. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Mean absolute score error and mean score bias against Sol.
- Pearson and Spearman score correlation.
- Score-band, pairwise-rank, and winner agreement.
- Confirmed material-finding recall and false material findings.
- Repeat score, band, rank, winner, and finding-set agreement.
- Dimension-level mean absolute differences and resource use are descriptive.
- Within-model sample-only minus package-only changes in dimensions, aggregate,
  ranking, winner, and normalized material findings. Item-state and guard-state
  endpoints apply only to package-only because exposing their indexes would
  violate the sample-only condition.

## Evaluation

Each model sees the same three neutral labels per question. It scores each
answer independently before ranking. The existing source-adjudicated ranking
and finding IDs control legal findings. Sol scores control the current numeric
scale only after Sol v2 passes the historical-anchor gate. Do not average judge
scores to resolve disagreement.

## Failure, retry, and replacement rules

- Usable judgment: non-empty, schema-valid output with all labels, items,
  guards, dimensions, and ranking.
- Unusable judgment: missing or non-normalizable output.
- Provider failure: preserve the full attempt as technical evidence.
- Retry rule: retry only empty output or a retryable technical failure, at
  most twice with identical frozen input.
- Malformed but usable output: preserve it; do not silently edit scores.
- Replacement and exclusion: none for usable judgments.

## Frozen gates and staged stop rule

Use the existing calibration thresholds: score MAE <= 5; absolute mean bias
<= 3; band agreement >= 0.90; Spearman >= 0.90; pairwise rank agreement >=
0.90; winner agreement = 1.00; confirmed material-finding recall = 1.00; and
zero false material findings. Repeat gates are score MAE <= 3, band agreement
>= 0.95, pairwise rank agreement >= 0.95, winner agreement = 1.00, and exact
finding-set agreement = 1.00.

Run both Sol contexts in repetition 1 first. Stop a context if it fails. Run
repetition 2 only for a Sol context that passes. A context becomes `ready` only
if both Sol repetitions pass. Run Luna and Terra only in a ready matched
context. Stop a weaker-model context after its first failed pass. Run its
repetition 2 only if the first pass passes every gate.

Maximum calls: 48. Minimum complete first-stage screen: 8 calls.

## Authorized scope

The user's 2026-08-23 request authorizes this new experiment, model calls,
analysis, manual normalization against frozen finding IDs, and control-plane
updates. It excludes application changes, promotion, routing, commit, push,
deployment, and external communication.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 0 |
| Judge calls | 8 to 48, staged by gates |
| Independent reviews | Existing source and Opus package review reused |
| Input tokens | Provider-reported when available |
| Output tokens | Provider-reported when available |
| Latency | Measured per attempt |
| Cost | Reported only if available |
| Artifact-development effort | Measured wall-clock preparation time |

## Quality selection and stopping rule

The first weaker-model context that passes every first-pass and repeat gate is
ready for this corpus. If more than one passes, prefer the smaller observed
resource use but do not claim a general default. A Sol context failure is an
instrument failure, not evidence about Luna or Terra. A weaker judge can remain
useful for ranking or error screening even if its numeric-scale gates fail;
report that structural result separately without calling it a replacement.

## Authorized scope

This section is stated above and controls this experiment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] Judge schemas checked locally; Terra model and medium effort probed.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
