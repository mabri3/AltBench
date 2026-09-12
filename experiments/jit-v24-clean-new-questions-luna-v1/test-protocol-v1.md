# JIT v24 clean-packet new-question Luna transfer — Test Protocol, Version 1

Status: **frozen**

## Decision question

Whether v24/v19 with bounded clean official sections merits a later replicated
transfer test. This run cannot by itself promote an application default.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: FC-18, FC-13, FC-17, and CX-17.
- Target models: Luna Medium candidate and Sol Medium absolute judge.
- Observed quality-leader rule: not applicable; this is one fixed treatment,
  not an arm comparison. Report absolute legal quality without a comparator.
- Consistent quality-leader rule: not applicable. A later replicated test is
  required for consistency.

## Primary hypothesis

Fixed v24/v19, with only the question-specific complete clean official
sections, will produce a usable answer for every matter and no manually fatal
or materially unsafe legal conclusion.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Prompt selection overfit | One or more unseen answers has a material map or revision defect despite complete authority. | Manual review locates the first defect in map or revision. |
| Preprocessing failure | A necessary branch is absent or a scored control lacks candidate-visible support. | The pre-call source gate fails; no model calls run. |
| Judge miss | Sol gives a high profile but misses a fatal or material defect. | Manual citation review identifies the miss. |

## Experimental unit and eligibility

The experimental unit is one frozen matter. There are four distinct matters,
one Luna run per matter, one fixed treatment, and no repetition. Eligibility
requires `Answerable now`, `Unseen`, complete candidate-visible authority, and
private proposition coverage. RB-20 is excluded for prior exposure. The source-
free draft is an input to JIT and is not a comparator or scored answer.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Unscored draft input | One source-free Luna call using the frozen core and draft prompts. | Establishes the exact draft that v24/v19 reviews. |
| Fixed treatment | One v24 map over clean official sections, then one v19 revision over the exact draft, map, same clean packet, and core prompt. | The only scored candidate output. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact `input/questions.json`; CX-17 includes the user-approved higher-report fact. |
| Candidate authority | One assembled packet per question containing only complete selected official sections. |
| Other aids | None. No oracle, checklist, teaching aid, prior answer, or web research. |
| Draft or history | One fresh source-free draft; no history crosses calls or matters. |
| Provider, model, effort | `chatgpt / gpt-5.6-luna / medium`. |
| Calls and output budget | Four draft, four map, and four revision successes; draft limit 500 words and revision limit 650 words. |
| Judge and rubric | `chatgpt / gpt-5.6-sol / medium`; five frozen weighted dimensions; neutral `Candidate A`. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

The handoff's complete-section instruction overrides the skill's default
4,000-word retrieval-packet limit for `PK2-FC17-ALERT` and
`PK2-CX17-FCRA`. No selected section may be trimmed or cut. The complete
assembled question packets are 28,318 to 66,694 characters, below the provider
limit.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: report the weighted aggregate for each matter
  and the unweighted four-matter mean.
- Absolute dimension ranking: report all five dimensions for every matter and
  their means.
- Required-item and material-error review: report every item and guard state,
  every material error or omission, citation issue, and changed fact.
- Primary paired contrast for causal interpretation: none. Do not treat the
  source-free draft or historical scores as a control.
- Ceiling and remaining-headroom report: show each dimension's distance from
  100 without inventing a promotion threshold.
- Planned model and matter slices: one Luna slice and four named matter rows.
- Planned uncertainty or effect-size report: descriptive only; four single
  observations do not support a stable effect estimate.
- Multiple-contrast rule, if applicable: not applicable.

## Evaluation

Each final is frozen before judging. Sol receives the same complete clean
packet plus private item and guard text. It sees only neutral `Candidate A` and
no candidate metadata. Items use `correct`, `partial`, `incorrect`, or
`not_addressed`; guards use `passed` or `breached`. Independent material review
must pass before calls. Manual review later checks every clean packet, oracle
excerpt, draft, map, final, judge result, and citation.

## Failure, retry, and replacement rules

- Usable answer: any non-empty candidate text, including text recovered from a
  malformed wrapper.
- Unusable answer: no non-empty final output.
- Provider failure: preserve the attempt and classify the technical error.
- Retry rule: retry only empty output or a genuine retryable technical failure,
  with at most three total attempts for one logical call.
- Malformed but usable output: preserve and use it; do not retry for quality or
  wrapper compliance.
- No-answer rule: stop that matter; do not assign a legal-quality zero.
- Replacement rule: no sample replacement.
- Exclusion rule: no post-result exclusion of weak usable output.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 12 successful logical calls: 4 draft, 4 map, 4 revision. |
| Judge calls | 4 successful logical calls. |
| Independent reviews | One failed initial material review, one focused rereview, and one main-agent manual result review. |
| Input tokens | Provider-reported, recorded after the run. |
| Output tokens | Provider-reported, recorded after the run. |
| Latency | Per call and total wall time, recorded after the run. |
| Cost | Provider-reported if available; otherwise `not reported`. |
| Artifact-development effort | Reported separately; no quality weight. |

## Quality selection and stopping rule

Complete the run only if all four matters have one usable final and one complete
five-dimension judgment. Report the absolute profile, items, guards, and manual
material-error findings. One four-matter sample cannot establish consistency
or promotion. A failed pre-call setup or no-answer produces no hypothesis
result for that matter.

## Authorized scope

Authorized: experiment-local preprocessing, records, one 16-call successful
schedule, bounded technical retries, independent source review, and manual
review. Not authorized: application changes, prompt edits, training loops,
extra questions, reruns for quality, web research, promotion, replication,
commit, push, deployment, or external communication.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete; final focused independent rereview passed.
- [x] Candidate/evaluator separation verified mechanically.
- [x] Models and efforts fixed for no-call preflight.
- [x] Candidate and judge schemas validated locally.
- [x] Schedule uses neutral `Candidate A`; no pair-order balance applies.
- [x] Expected call counts reconcile to 16 successful logical calls.
- [x] Exact inputs and paths selected for hashing in the freeze manifest.
- [x] `freeze-manifest-v1.json` status set to `frozen` by the preparation script.
