# Luna Medium Fork Ambiguity Grader Response V1 — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Whether the visible unresolved-fork fallback merits further testing for Luna
Medium, compared with Luna direct revision, Luna same-model adjudication, and
the unchanged Luna shared answer.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: the four exact prior questions.
- Target models: `chatgpt/gpt-5.6-luna/medium` only.
- Observed quality-leader rule: highest mean absolute aggregate across all four
  matters, with all five dimensions reported.
- Consistent quality-leader rule: no treatment-caused guard breach or material
  correct-to-incorrect transition, and no more matter losses than wins against
  the relevant comparison arm.

## Primary hypothesis

When Luna raises an admitted material objection, preserving the shared answer
and displaying the objection as unresolved will avoid legal regressions that
can occur in direct or same-model gated revision.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Luna raises no admitted objection | All four arms remain exact shared answers. | Admission count is zero. |
| Luna resolves objections correctly | Direct or gated revision improves items without a guard breach. | Item and guard transitions favor revision. |
| Visible uncertainty alone harms quality | Fork remains legally safe but scores lower on communication or usefulness. | Dimensions fall with no legal-item loss. |
| Same-model consensus repeats a critic error | Advocates and adjudicator accept a wrong objection. | Trace and manual source review show a wrong accepted branch. |

## Experimental unit and eligibility

The units are four previously tested evaluator-ready matters. Each starts from
the exact Luna Medium first-reconsideration state in the completed iterative
JIT experiment. These are repetitions for model-lane transfer, not new matter
coverage. No frozen question or usable answer can be excluded.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Shared start | Exact prior Luna state and answer. | Measurement anchor. |
| Fork display | If the critic objection passes deterministic evidence admission, preserve the shared answer byte-for-byte and append the exact objection as unresolved, with direction not to implement it without counsel. | Visible escalation with no autonomous legal change. |
| Direct revision | Give the admitted objection directly to Luna for one bounded revision. Otherwise preserve shared. | Critic assertion can change the answer. |
| Gated revision | Two fresh Luna advocates and one fresh Luna adjudicator review the admitted objection. Revise only after a valid `accept_objection`; otherwise roll back. | Same-model fork, adjudication, and rollback. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact prior frozen values. |
| Candidate authority | Exact prior packets and map-source hashes. |
| Other aids | None. |
| Draft or history | Exact Luna Medium iteration-1 state per matter. |
| Provider, model, effort | ChatGPT, GPT-5.6 Luna, Medium. |
| Calls and output budget | One shared critic; direct maximum one revision; gated maximum two advocates, one adjudicator, and one revision; fork uses zero model calls. |
| Judge and rubric | Sol Medium; frozen five dimensions, required items, and guards. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: mean score for all four arms.
- Absolute dimension ranking: mean of each frozen dimension for every arm.
- Required-item and material-error review: every transition and guard breach.
- Primary paired contrast for causal interpretation: fork minus direct and
  fork minus gated on the same matter and objection.
- Ceiling and remaining-headroom report: absolute scores and paired deltas.
- Planned model and matter slices: matter only; one Luna model lane.
- Planned uncertainty or effect-size report: four paired deltas, signs, and
  range; identical-answer judge variation is reported when present.
- Multiple-contrast rule, if applicable: contrasts explain mechanisms but do
  not replace the absolute quality ranking.

## Evaluation

After all candidate outputs and the deterministic fork displays freeze, one
balanced blind four-way Sol Medium judgment per matter scores each candidate
independently before ranking. The judge must return every required item and
guard in frozen order. Manual review traces every admitted objection,
advocate, adjudication, changed conclusion, item loss, and guard breach.

## Failure, retry, and replacement rules

- Usable answer: non-empty answer text.
- Unusable answer: no non-empty answer.
- Provider failure: a recorded technical failure with no usable output.
- Retry rule: at most two retries for empty, malformed, or retryable technical
  failure only.
- Malformed but usable output: preserve text and record the failure.
- No-answer rule: do not assign legal-quality zero; report an invalid missing
  cell.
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

Rank absolute legal quality first. The fork advances only if it has no new
guard breach or material loss and is safer than any changed revision. It is a
quality improvement only if it also leads the absolute score. A failed setup
produces no mechanism result. This test cannot set an application default.

## Authorized scope

Allowed: this experiment directory, frozen candidate and judge calls, and
required control-plane records. Excluded: application, plugin, Harness,
shared-prompt, source, dependency, prior-experiment, commit, push, deployment,
promotion, and further replication changes.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified from the completed Luna and Sol runs.
- [x] Candidate and judge schema shapes verified without calls.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen` after preflight.
