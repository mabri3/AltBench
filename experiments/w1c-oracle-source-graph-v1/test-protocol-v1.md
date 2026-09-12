# Wave 1C Oracle Source Graph Applicability Probe — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

Does a small source-only graph built from each exact Oracle packet improve
matched applicability work and the Luna final answer?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: W1C-DENIAL, W1C-COUNTEROFFER, W1C-ACCOUNT.
- Target models: Sol High intermediate and Luna Medium final.
- Observed quality-leader rule:
- Consistent quality-leader rule:

## Primary hypothesis

The audited source-graph treatment will have a higher pooled legal-quality
aggregate without reducing accuracy or causing new material legal harm.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| No graph value | Treatment is flat or negative. | Matched paired outputs. |
| Graph-induced harm | Treatment loses items or breaches guards. | Item and guard review. |
| Transfer failure | Ledger improves but final does not. | Intermediate/final adherence. |

## Experimental unit and eligibility

[Define distinct matters, repetitions, lanes, inclusion, novelty, answerability,
and exclusions before calls.]

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | | |
| Treatment | | |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | |
| Candidate authority | |
| Other aids | |
| Draft or history | |
| Provider, model, effort | |
| Calls and output budget | |
| Judge and rubric | |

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
