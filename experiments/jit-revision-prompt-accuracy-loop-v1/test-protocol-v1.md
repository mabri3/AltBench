# JIT revision prompt legal-accuracy loop — Test Protocol, Version 1

Status: **frozen**

## Decision question

Select the first generic JIT revision prompt that reaches 95 legal accuracy.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: exact frozen `W1C-ACCOUNT` matter from JIT version 6.
- Target models: Luna Medium candidate and Sol Medium judge.
- Observed quality-leader rule:
- Consistent quality-leader rule:

## Primary hypothesis

The main loss occurs because the revision prompt does not preserve the map's
logical status and relationships. One generic rule can raise legal accuracy
to at least 95.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| | | |

## Experimental unit and eligibility

Each iteration uses the same frozen map, draft, facts, authority, core prompt,
models, schema, and score instrument. Only the revision prompt changes. A
usable output is never retried or replaced.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Prior evidence | Stored version 7 output and score. | None in this loop. |
| Iteration | One fresh revision and one fresh absolute score. | One small generic prompt rule. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact version 6 freeze. |
| Candidate authority | Exact version 6 packet. |
| Other aids | Exact valid version 6 JIT map. |
| Draft or history | Exact version 6 draft; no chat history. |
| Provider, model, effort | Luna Medium. |
| Calls and output budget | One revision per iteration; 500-word limit. |
| Judge and rubric | Exact Sol Medium absolute instrument from version 7. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: report it, but do not use it as the stop rule.
- Absolute dimension ranking: stop at legal accuracy of at least 95.
- Required-item and material-error review:
- Primary paired contrast for causal interpretation:
- Ceiling and remaining-headroom report:
- Planned model and matter slices:
- Planned uncertainty or effect-size report:
- Multiple-contrast rule, if applicable:

## Evaluation

Sol sees one neutral Candidate A. It scores six fixed items, four fixed guards,
and five dimensions. Candidate messages contain no private evaluator controls.
The operator reviews every score before a new prompt change.

## Failure, retry, and replacement rules

- Usable answer: any non-empty final answer.
- Unusable answer: no non-empty final answer.
- Provider failure: technical error with no usable answer.
- Retry rule: no retry for usable output; bounded retry only for a retryable
  technical failure.
- Stop rule: accuracy at least 95 or 100 completed iterations.
- Malformed but usable output:
- No-answer rule:
- Replacement rule:
- Exclusion rule:

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | |
| Judge calls | |
| Independent reviews | |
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
