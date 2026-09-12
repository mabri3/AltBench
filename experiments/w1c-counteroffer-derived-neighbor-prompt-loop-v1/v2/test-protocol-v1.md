# W1C-COUNTEROFFER Derived-Neighbor Prompt Loop, Version 2 — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

First, whether one fresh bounded N5 build completes. If it does, whether one
prompt passes the frozen stability and held-out gates.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: W1C-COUNTEROFFER seed plus the exact five v1 questions.
- Target models: Sol High builder, Luna Medium candidate, Sol Medium judge.
- Observed quality-leader rule: best absolute iteration profile.
- Consistent quality-leader rule: three same-prompt adaptive passes and both
  held-out passes.

## Primary hypothesis

The missing package can complete once, and the general translator can meet the
frozen adaptive and held-out gates.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Repeated no-output failure | N5 again returns no usable output within the bounded attempt. | Preserve and stop before candidates. |

## Experimental unit and eligibility

Version 2 reuses exact v1 N1-N4 packages and makes one fresh N5 builder attempt.
No retry follows a repeated no-output condition.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Baseline | Map v36 and fixed revision v24. | None. |
| Adaptive | Current leader plus one general prompt rule. | One rule only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact v1 generated family. |
| Candidate authority | Full-clean 13-section packet. |
| Other aids | None. |
| Draft or history | Historical draft prompt frozen before generation. |
| Provider, model, effort | Luna Medium candidate. |
| Calls and output budget | One fresh N5 builder attempt; 12 calls per adaptive iteration if valid. |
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

- Usable answer:
- Unusable answer:
- Provider failure:
- Retry rule:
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
