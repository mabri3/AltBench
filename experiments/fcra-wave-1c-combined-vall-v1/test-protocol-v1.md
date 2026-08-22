# Wave 1C: Combined Regulation B and FCRA VALL readiness smoke — Test Protocol, Version 1

Status: **failed setup; no hypothesis result**

## Decision question

Are the current combined-law materials eligible for the three-question Wave
1C VALL smoke, and, only if eligible, are they ready for routing tests?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: three distinct, answerable-now combined Regulation B and
  FCRA matters, one in each frozen Wave 1C issue family.
- Target models: one candidate lane to be frozen only after the source gate;
  `gpt-5.6-sol / medium` as the sole grader.
- Observed quality-leader rule: not applicable to this single-condition
  readiness probe. Rank the three absolute answer profiles if calls occur.
- Consistent quality-leader rule: the condition is ready only if all three
  answers are usable, no generated aid causes a critical-guard breach, every
  miss is traceable, and no systematic corpus defect invalidates routing.

## Primary hypothesis

The current question-first FCRA and Regulation V aids, used beside frozen
Regulation B materials, pass the pre-call coverage and legal-content gates and
can support three valid combined-law VALL cells.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| The older v2 package remains sufficient despite the new contract. | Current authored-aid lint passes v2 or identifies no material missing artifact. | Re-run the current validator against v2. |
| The v4 failure is only a superseded context-size rule. | Removing that rule leaves no automatic legal or routing failure. | Read the v4 result and independent review after applying the later size decision. |
| Answer quality, not packet readiness, is the first unknown. | All source and aid gates pass before any candidate call. | Complete the no-call preflight. |

## Experimental unit and eligibility

Each planned unit is one distinct held-out, answerable-now matter from one of
the three combined issue families. There is one sample per matter and one
candidate lane. Repetitions, FCRA-only questions, clarification-detection
questions, previously exposed packet examples, and any item lacking exact
candidate-visible authority are excluded. Because the package gate failed,
matter eligibility and exposure were not frozen for answer execution.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Single readiness condition | Frozen source-free draft plus question-specific authority, rules, casebook, and playbook; then verification and revision. | No causal comparison; readiness only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Three answerable-now held-out matters; not frozen because setup stopped first. |
| Candidate authority | Exact question-specific Regulation B and FCRA authority; gate failed. |
| Other aids | Question-first rules, matched casebook, indexed playbook; gate failed. |
| Draft or history | One frozen source-free draft per matter; not created. |
| Provider, model, effort | One candidate lane; not selected because no call was permitted. |
| Calls and output budget | Planned only after a passing source gate; actual `0`. |
| Judge and rubric | `gpt-5.6-sol / medium`, one judgment per usable answer, weights `30/25/20/15/10`; not called. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: each completed answer, if any.
- Absolute dimension ranking: five frozen dimensions for each answer.
- Required-item and material-error review: every planned item and guard.
- Primary paired contrast for causal interpretation: none; this is one condition.
- Ceiling and remaining-headroom report: not applicable without a comparison.
- Planned model and matter slices: each of three matters, one model lane.
- Planned uncertainty or effect-size report: descriptive only at `n=3`.
- Multiple-contrast rule, if applicable: none.

## Evaluation

Each answer would receive one identity-free Sol Medium judgment. The same call
would score the five dimensions, required-item states, critical guards,
citations, fact fidelity, product actions, and judge uncertainty. Manual review
would audit every answer, verifier ledger, judgment, and cited source. No
second judge or outside-lawyer call is authorized.

## Failure, retry, and replacement rules

- Usable answer: non-empty final revision that can be reviewed.
- Unusable answer: no non-empty final revision.
- Provider failure: recorded as an attempt; no score if no answer exists.
- Retry rule: no retry schedule was frozen because the setup gate failed.
- Malformed but usable output: preserve and score non-empty text; record the wrapper error.
- No-answer rule: record failure; never convert it to a quality score of zero.
- Replacement rule: never replace a weak usable answer.
- Exclusion rule: no post-hoc exclusion; invalid setup stops all answer calls.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | `0` while the setup gate fails |
| Judge calls | `0` while the setup gate fails |
| Independent reviews | Reuse and audit two stored Wave 1B reviews |
| Input tokens | `0` model tokens |
| Output tokens | `0` model tokens |
| Latency | No model latency |
| Cost | No model cost |
| Artifact-development effort | Record setup audit time only |

## Quality selection and stopping rule

Stop before all model calls if any scored item lacks exact candidate-visible
authority, authored-aid lint fails, or independent review reports an automatic
failure. A failed setup produces no answer-quality or mechanism result. If the
gate passes in a later version, advance to routing only under all four Wave 1C
conditions in the roadmap.

## Authorized scope

Allowed: create this experiment record, inspect and hash frozen inputs, rerun
read-only/current validators that write only their named validation artifact,
and run the three-question smoke only after the gate passes. Not authorized:
repair or regenerate Wave 1B aids, Wave 2, application changes, promotion,
extra judges, repetitions, commits, pushes, or deployment.

## Freeze checklist

- [x] Origin record complete.
- [ ] Matters and exposure reviewed.
- [ ] Source-to-score coverage complete — blocked by failed aid gate.
- [x] Candidate/evaluator separation verified from stored reviews.
- [ ] Models and efforts verified — not reached.
- [ ] Candidate and judge schemas dry-probed — not reached.
- [ ] Schedules and blind labels balanced — not reached.
- [x] Expected call counts reconcile at zero after the stop.
- [x] Exact setup inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `failed_setup`.
