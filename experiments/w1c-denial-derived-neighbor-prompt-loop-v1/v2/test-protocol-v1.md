# W1C-DENIAL Derived-Neighbor Prompt Loop, Version 2 — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

Whether one frozen prompt passes every adaptive answer for three consecutive
iterations and then both held-outs once.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: W1C-DENIAL seed plus the exact five v1 derived questions.
- Target models: Luna Medium candidate; separate Sol Medium judge.
- Observed quality-leader rule: best absolute profile among tested iterations.
- Consistent quality-leader rule: all adaptive gates pass three consecutive
  times with the same prompt, followed by both held-out gates once.

## Primary hypothesis

A general parallel-content routing prompt can meet the frozen stability and
held-out gates.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Sample variance | One pass does not repeat three times. | Repeat the same prompt after a passing iteration. |
| Generated-package defect | A judge-visible control conflicts with frozen authority. | Manual source review identifies the conflict. |

## Experimental unit and eligibility

One answer and isolated judgment is one unit. Adaptive questions are the seed,
N1, N2, and N3. N4 and N5 remain held out until adaptive stop.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Baseline | Map v36 and fixed revision v24. | None. |
| Adaptive | Current leader plus one general prompt rule. | One rule only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact v1 validated family. |
| Candidate authority | Full-clean 13-section packet. |
| Other aids | None. |
| Draft or history | Historical draft prompt is explicitly frozen before draft generation. |
| Provider, model, effort | Luna Medium. |
| Calls and output budget | 12 per adaptive iteration. |
| Judge and rubric | Sol Medium and frozen rubric. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking:
- Absolute dimension ranking:
- Required-item and material-error review:
- Primary paired contrast for causal interpretation:
- Ceiling and remaining-headroom report:
- Planned model and matter slices:
- Planned uncertainty or effect-size report:
- Multiple-contrast rule, if applicable:

## Evaluation

[Define blind labels, pair order, required-item states, critical guards,
independent review, and manual legal review.]

## Failure, retry, and replacement rules

- Usable answer: nonempty final text.
- Unusable answer: no nonempty final text.
- Provider failure: preserve it.
- Retry rule: shared runner's frozen rule only.
- Malformed but usable output: preserve visible text when possible.
- No-answer rule: do not score as zero.
- Replacement rule: never replace weak usable output.
- Exclusion rule: none after results.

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
