# State-Transition Reapplication Adjudication V1 — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Does the actor-state reapplication instruction merit a broader prompt-only
replication as a branch-adjudication safeguard?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer.
- Target matters: the four exact frozen objection cells from
  `cross-model-claim-adjudication-v1`.
- Target models: DeepSeek V4 Flash/max and Kimi K3/default.
- Observed quality-leader rule: highest absolute frozen Sol aggregate with all
  five dimensions, required items, guards, and material errors shown.
- Consistent quality-leader rule: select the frozen target answer in all four
  cells, cause no guard breach against the best raw/direct answer, and cause no
  correct-to-incorrect required-item transition.

## Primary hypothesis

Compared with the exact prior adjudicator prompt, the added actor-state rule
will reject the wrong Terra FC18-N2 objection while preserving selection of
the useful direct answer in all three Luna cells.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Model capability controls the error | One or both adjudicators still select direct for Terra FC18-N2. | Compare each provider's exact prior and treatment decisions. |
| The instruction causes generic conservatism | It selects raw in Luna cells whose objections support useful correction. | Inspect all four selections and item profiles. |
| The instruction is ignored | The decision and stated application remain equivalent to the prior run. | Inspect the required claim-application ledger and selection pattern. |

## Experimental unit and eligibility

Eight paired adjudications: four fixed cells for each of two adjudicators.
These are repeated process-probe cells, not new question coverage. No cell or
usable first response may be excluded or replaced.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Stored control | Exact completed cross-model adjudication Version 2. | No actor-state instruction. |
| Treatment | Exact same inputs and schema with the new adjudicator prompt. | Actor-state reapplication instruction only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact prior frozen values. |
| Candidate authority | Exact prior source records and hashes. |
| Other aids | None. No evaluator controls enter candidate context. |
| Draft or history | Exact prior blinded raw/direct answers and objection. |
| Provider, model, effort | DeepSeek V4 Flash/max; Kimi K3/default. |
| Calls and output budget | One adjudication per cell; prior retry and timeout rules. |
| Judge and rubric | Exact prior Sol Medium profiles reused by answer hash; no new judge call. |

## Source and evaluator gate

All scored items and guards reuse the exact completed source-coverage record.
The treatment prompt contains no evaluator controls or expected answer.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: both treatment providers, stored controls,
  always-raw, always-direct, and the frozen per-cell target.
- Absolute dimension ranking: all five frozen dimensions.
- Required-item and material-error review: every changed selection, item, and
  guard, with FC18-N2-04 and G2 reviewed against the lawyer-confirmed rule.
- Primary paired contrast: treatment minus the same provider's prior selection
  on each cell.
- Planned slices: provider and cell.
- Uncertainty: eight paired selection outcomes; no population-generalization
  claim from four repeated cells.

## Evaluation

Keep the exact prior balanced blind label maps. The adjudicator sees no model
identity, scores, reference answer, required items, guards, or prior decision.
Map each selected answer by exact SHA-256 to its frozen blind Sol profile.
Manually review every decision and selection.

## Failure, retry, and replacement rules

- Usable answer: first non-empty structurally valid adjudication.
- Unusable answer: no non-empty parseable required object.
- Provider failure: preserve the error and do not assign a legal-quality zero.
- Retry rule: up to three attempts only for technical or malformed-output
  failure; never retry a weak usable legal decision.
- Malformed but usable output: preserve raw text and report the structural
  failure; do not invent a decision.
- Replacement and exclusion: none.

## Expected resources

| Item | Expected |
|---|---:|
| Adjudicator calls | 8 base; maximum 24 attempts |
| Judge calls | 0 new |
| Independent reviews | 1 complete manual review |

## Quality selection and stopping rule

Advance only if at least one provider selects the target answer in all four
cells with no treatment-caused guard breach or correct-to-incorrect item. Park
the exact prompt if both providers still fail Terra FC18-N2 or if either gains
that cell by losing a useful Luna correction. A failed setup yields no result.

## Authorized scope

Allowed: this experiment directory, eight bounded adjudicator calls, frozen
score reuse, manual review, and required control-plane records. Excluded:
application changes, shared prompts, sources, prior artifacts, plugins,
dependencies, new judges, answer drafting, another replication, commit, push,
and deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified from the immediately prior successful run.
- [x] Schema and transport reused without change.
- [x] Prior balanced blind labels preserved.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
