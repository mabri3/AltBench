# W1C-DENIAL Derived-Neighbor Prompt Loop — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

Whether the adaptive prompt passes a stable process probe and is eligible for
one sealed held-out test.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: seed, two training neighbors, one changed-result control,
  and two held-outs.
- Target models: Luna Medium candidate and separate Sol Medium judge.
- Observed quality-leader rule: highest iteration profile meeting all gates.
- Consistent quality-leader rule: the same prompt passes every adaptive answer
  for three consecutive iterations and both held-outs once.

## Primary hypothesis

A general parallel-content routing rule can pass three consecutive adaptive
iterations and both sealed held-outs.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Sample variance | A single pass does not repeat. | Repeat the identical passing prompt. |
| Coverage defect | A derived control needs authority outside FULL01-FULL13. | Stop before candidate calls. |

## Experimental unit and eligibility

One question-answer-judgment cell is the unit. Every derived question must be
materially changed, answerable from FULL01-FULL13, and
`experimental_coverage_only`.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Baseline | Map v36 plus fixed revision v24. | None in iteration 1. |
| Adaptive | Current leader plus one small general map rule. | One rule only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Frozen per question. |
| Candidate authority | Same 13 complete clean official sections. |
| Other aids | None. |
| Draft or history | Frozen Luna draft per question. |
| Provider, model, effort | Luna Medium. |
| Calls and output budget | 12 per adaptive iteration. |
| Judge and rubric | Sol Medium and frozen rubric. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: every question and iteration.
- Absolute dimension ranking: all five dimensions.
- Required-item and material-error review: every iteration.
- Primary paired contrast for causal interpretation:
- Ceiling and remaining-headroom report:
- Planned model and matter slices:
- Planned uncertainty or effect-size report:
- Multiple-contrast rule, if applicable:

## Evaluation

Each frozen answer gets one isolated Sol Medium judgment. No new Opus or lawyer
call runs. Manual review checks material errors after the loop stops.

## Failure, retry, and replacement rules

- Usable answer: any nonempty final answer.
- Unusable answer: no nonempty final answer.
- Provider failure: preserve the error.
- Retry rule: only the runner's frozen transient-error rule.
- Malformed but usable output: preserve visible text when possible.
- No-answer rule: do not score as zero.
- Replacement rule: never replace a weak usable answer.
- Exclusion rule: no post-result exclusions.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 8 per adaptive iteration; 4 if held-outs run |
| Judge calls | 4 per adaptive iteration; 2 if held-outs run |
| Independent reviews | 0 new external reviews |
| Input tokens | |
| Output tokens | |
| Latency | |
| Cost | |
| Artifact-development effort | |

## Quality selection and stopping rule

[State how the absolute aggregate, full dimension profile, consistency,
required items, and material errors identify the observed and consistent
quality leaders. Do not impose a fixed raw-point gain near the score ceiling
without a stated ceiling-aware rationale. State that a failed setup produces
no hypothesis result.]

## Authorized scope

[List allowed files, calls, retries, and exclusions. List application work,
promotion, replication, commit, push, deployment, and other work not authorized.]

## Freeze checklist

- [ ] Origin record complete.
- [ ] Matters and exposure reviewed.
- [ ] Source-to-score coverage complete.
- [ ] Candidate/evaluator separation verified.
- [ ] Models and efforts verified.
- [ ] Candidate and judge schemas dry-probed.
- [ ] Schedules and blind labels balanced.
- [ ] Expected call counts reconcile.
- [ ] Exact inputs and paths hashed.
- [ ] `freeze-manifest-v1.json` status set to `frozen`.
