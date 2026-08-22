# Wave 1C independent-law verifier instruction — Test Protocol, Version 1

Status: **frozen; not run**

## Decision question

Does Statement A improve Luna's exact-authority verifier flow on three combined-law matters without material harm on two single-law controls?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `W1C-ACCOUNT`, `RB-02`, and `FCRA-AN-01`.
- Target models: Luna Medium only.
- Observed quality-leader rule: higher five-question aggregate with the stronger profile.
- Consistent quality-leader rule: not available from one sample per matter.

## Primary hypothesis

Adding Statement A only to the verifier raises coverage and aggregate quality on combined-law matters without a material single-law loss.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Extra verifier text distracts the model. | Treatment loses on single-law controls. | Single-law pair results. |
| Revision loses a correct verifier finding. | Treatment verifier improves but final does not. | Verifier-to-final trace. |

## Experimental unit and eligibility

One blind control/treatment pair for each frozen matter. No repetitions, Gemini, Statement B, VALL, routing, research, or application changes.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | Exact authority, source-free draft, unchanged verifier and revision. | None. |
| Treatment | Same inputs and revision; verifier adds Statement A exactly. | Statement A only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Frozen upstream records. |
| Candidate authority | Identical exact official packet for candidate and judge. |
| Other aids | None. |
| Draft or history | Exact stored combined drafts; one shared fresh single-law draft. |
| Provider, model, effort | `chatgpt / gpt-5.6-luna / medium`. |
| Calls and output budget | Frozen schema and original limits. |
| Judge and rubric | `chatgpt / gpt-5.6-sol / medium`, blind paired rubric. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: control and Statement A over five questions.
- Absolute dimension ranking: five quality dimensions per arm.
- Required-item and material-error review:
- Primary paired contrast for causal interpretation: Statement A minus control within question.
- Ceiling and remaining-headroom report:
- Planned model and matter slices:
- Planned uncertainty or effect-size report:
- Multiple-contrast rule, if applicable:

## Evaluation

Balanced neutral labels are frozen. Sol scores each answer independently before comparison. Required items use correct/partial/incorrect/not-addressed; guards use passed/breached. Manual review traces every changed item from verifier to final.

## Failure, retry, and replacement rules

- Usable answer: any nonempty text.
- Unusable answer: no nonempty final text.
- Provider failure: technical error or empty output.
- Retry rule: up to three technical attempts.
- Malformed but usable output: preserve and judge it.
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
