# Terra Evidence-First Disputed-Branch Gate V1 — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Whether the evidence-first disputed-branch gate merits another replication as
the safety mechanism for a persistent JIT loop.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: the four exact prior questions.
- Target models: `chatgpt/gpt-5.6-terra/medium` only.
- Observed quality-leader rule: highest mean absolute aggregate across four
  matters, with all five dimensions shown.
- Consistent quality-leader rule: the leader has no treatment-caused critical
  guard breach, no material correct-to-incorrect transition, and does not lose
  to the direct arm on more matters than it wins.

## Primary hypothesis

Compared with direct critic-to-rewrite handling of the same admitted objection,
the gate will prevent material critic-induced regressions while preserving or
improving useful corrections.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Extra calls, not adjudication, cause any gain | The gate improves mainly by generic rewriting, including when adjudication evidence is weak. | Trace whether accepted/rejected objections and final changes follow the adjudicated branch. |
| Same-model consensus repeats the critic error | Advocates and adjudicator accept wrong objections, so the gate retains guard breaches. | Manual item review of each admitted objection. |
| Rollback is overly conservative | The gate rejects useful objections and direct revision is better. | Corrected required items appear only in direct finals. |
| No material objections arise | Both arms equal the shared start. | Critic admission count is zero. |

## Experimental unit and eligibility

Four previously tested, evaluator-ready matters. Each uses the exact Terra
Medium iteration-1 state from the prior experiment. Repetitions are not new
question coverage. No question, cell, or usable answer may be excluded.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Shared start | Exact prior first-reconsideration state. | Measurement anchor only. |
| Direct control | One evidence-first objection packet. If admitted, one Terra Medium revision sees that packet directly. | Critic assertion can cause rewrite without fork/adjudication. |
| Gated treatment | The same admitted objection goes to two fresh advocates, then a fresh adjudicator. Rewrite only after valid `accept_objection`; otherwise rollback. | Fork, adjudication, and rollback. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact prior frozen values. |
| Candidate authority | Exact prior packet and map-source hashes. |
| Other aids | None. |
| Draft or history | Exact prior Terra Medium iteration-1 state per question. |
| Provider, model, effort | ChatGPT, GPT-5.6 Terra, Medium. |
| Calls and output budget | Shared critic; direct maximum 1 revision; gated 2 advocates, 1 adjudicator, and maximum 1 revision. |
| Judge and rubric | Sol Medium; existing five dimensions, items, and guards. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: mean shared, direct, and gated scores.
- Absolute dimension ranking: mean each frozen dimension.
- Required-item and material-error review: every transition and guard breach.
- Primary paired contrast for causal interpretation: gated minus direct on the
  same question and shared objection.
- Ceiling and remaining-headroom report: absolute scores and deltas; no raw
  advancement threshold.
- Planned model and matter slices: matter only; one model lane.
- Planned uncertainty or effect-size report: four paired deltas, signs, range,
  and same-answer judge variation when present.
- Multiple-contrast rule, if applicable:

## Evaluation

After all candidate outputs freeze, one balanced blind three-way Sol judgment
per question scores each answer independently before ranking. Manual review
must inspect every objection, advocate result, adjudication, final change,
required-item loss, and guard breach.

## Failure, retry, and replacement rules

- Usable answer: non-empty candidate answer preserved even if wrapper parsing fails.
- Unusable answer: no non-empty answer.
- Provider failure: recorded technical failure with no usable output.
- Retry rule: at most two retries only for empty, malformed, or retryable technical failure.
- Malformed but usable output: preserve text, record failure, do not invent structure.
- No-answer rule: no legal-quality zero; report missing cell and invalid completion.
- Replacement rule: none.
- Exclusion rule: none after freeze.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 4 critics; up to 4 direct revisions; up to 8 advocates, 4 adjudicators, and 4 gated revisions. Maximum 24. |
| Judge calls | 4 |
| Independent reviews | 1 complete manual trace review |
| Input tokens | |
| Output tokens | |
| Latency | |
| Cost | |
| Artifact-development effort | |

## Quality selection and stopping rule

Rank absolute quality first. The gate advances only to another replication if
it is the observed leader, has no treatment-caused guard breach or material
loss, and wins at least as many matters as it loses against direct revision.
A failed setup produces no mechanism result. This probe cannot set an
application default.

## Authorized scope

Allowed: this experiment directory, bounded model calls, and required
control-plane records. Excluded: application, plugin, Harness, shared-prompt,
source, dependency, and prior-artifact changes; retries for quality; app
promotion; further replication; commit; push; and deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified from the immediately prior successful run.
- [x] Candidate and judge schema shapes preflighted without calls.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen` after checks.
