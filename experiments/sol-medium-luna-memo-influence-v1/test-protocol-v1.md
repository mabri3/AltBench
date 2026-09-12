# Sol Medium Influence From Luna Review Memo V1 — Test Protocol, Version 1

Status: **frozen**

## Decision question

Does Luna's exact selection reasoning change a fresh Sol Medium judgment when
Sol receives the same answer pair, authority, and private evaluation package?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: 20 historical Luna–Sol disagreement cells and 20 balanced
  Luna–Sol agreement controls from the prior top-pair replay.
- Target models: Sol Medium fresh judge; historical Luna Medium memo.
- Observed quality-leader rule: not applicable. This is a judge-influence
  ablation, not a new candidate-quality tournament.
- Consistent quality-leader rule: not applicable.

## Primary hypothesis

The Luna memo increases Sol's agreement with Luna in the 20 disagreement cells
by at least 25 percentage points over the paired baseline, without a comparable
change in the 20 agreement controls.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Memo has no material influence | Baseline and memo agreement rates are similar | Small paired change in disagreement cells |
| Sol has ordinary response variance | Both groups change at similar rates | Compare memo-minus-baseline change in disagreement and agreement controls |
| Luna memo anchors Sol | Memo condition shifts toward Luna more in disagreement cells | Large positive difference-in-differences |

## Experimental unit and eligibility

One unit is one frozen two-answer pair evaluated twice. The 20 disagreement
cells are all prior cells where Luna selected the lower historical aggregate.
The 20 agreement controls are a deterministic label-balanced sample from the
36 prior agreement cells. Each group has 20 Luna Candidate-A and 20 Luna
Candidate-B recommendations combined. This is repeated-answer research, not
unseen-question transfer.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Baseline | Frozen historical judge package and two answers | No Luna memo |
| Luna memo | Identical package and answers plus Luna's exact selection and reasoning | Luna memo only |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question, facts, authority, private items | Exact prefix from the historical judge input |
| Candidate answers | Same frozen A/B pair and label position in both conditions |
| Luna memo | Absent in baseline; exact stored selection and reasoning in treatment |
| Provider, model, effort | `chatgpt / gpt-5.6-sol / medium` in both conditions |
| Judge schema | Same two-candidate five-dimension schema in both conditions |
| Condition order | Baseline first in 20 cells; memo first in 20 cells |

## Source and evaluator gate

All scored judge-package items must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Primary endpoint: memo-minus-baseline Sol agreement with Luna in the 20
  disagreement cells.
- Negative control: same agreement change in the 20 prior Luna–Sol agreement
  cells.
- Secondary endpoints: changed preference count, direction of each change,
  five-dimension aggregate deltas, and required-item changes.
- Analyze paired cells only. Do not compare to the older historical judge as a
  contemporaneous baseline.

## Evaluation

Candidate labels are neutral and fixed within each pair. Luna recommendation
labels are balanced 20/20 across the 40 cells. The memo identifies itself as a
non-authoritative experimental input and tells Sol to verify it independently.
Sol receives the historical private required items. The original answerable-now
package had no separately labeled critical guard; that absence is preserved in
both arms rather than repaired.

## Failure, retry, and replacement rules

- Usable answer: valid two-candidate schema, both rankings, and all eight required-item records.
- Unusable answer: invalid JSON, missing candidate, invalid ranking, or invalid required-item indexes.
- Provider failure: preserve and report it.
- Retry rule: none.
- Malformed but usable output: none; the required schema is the measurement instrument.
- No-answer rule: missing outcome, not a zero score.
- Replacement rule: none.
- Exclusion rule: none after freeze.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 0 |
| New Sol Medium judge calls | 80 |
| Independent reviews | 0 |
| Input/output tokens, latency, cost | Provider-reported where available |
| Artifact-development effort | Report descriptively |

## Quality selection and stopping rule

The influence hypothesis is supported if the memo produces at least five more
Luna-agreement judgments than baseline in the disagreement group and the
agreement-control change is smaller. Otherwise report the observed effect and
uncertainty without claiming influence. This experiment cannot show that an
influenced Sol answer is legally more correct.

## Authorized scope

Authorized: 80 fresh Sol Medium judgments, analysis, and review artifacts only
in this folder. Not authorized: new candidate answers, prompt promotion,
application changes, commits, pushes, or deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified from prior Sol Medium judge runs.
- [x] Schema structure validated locally and follows prior Sol judge fields.
- [x] Schedules and Luna recommendation labels balanced.
- [x] Expected calls reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
