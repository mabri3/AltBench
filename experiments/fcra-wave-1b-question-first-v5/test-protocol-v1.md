# Wave 1B v5: Three-family question-first legal-aids build — Test Protocol, Version 1

Status: **frozen; not run**

## Decision question

Does the fresh three-question package pass the legal-aid gate required to start
Wave 1C version 2?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, and `W1C-ACCOUNT`.
- Target models: no candidate-answer model in this build. One fresh Codex
  builder and one separate independent Codex reviewer perform artifact work.
- Observed quality-leader rule: not applicable; this is a build qualification
  test, not an answer comparison.
- Consistent quality-leader rule: not applicable. The package qualifies only
  if every question and automatic legal-content gate passes.

## Primary hypothesis

Starting from three ready public questions will produce a bounded FCRA and
Regulation V package that passes structural validation, authored-aid lint, and
independent source-grounded legal review without using prior FCRA aids or
private controls.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| The current skill still omits material branches. | Machine checks can pass, but independent review finds a question-material omission or missed cross-reference. | Review every selected source and aid after making a fresh issue map. |
| Three families cause source-first overproduction. | Unrelated source-pool branches become rules, examples, or modules. | Compare every authored item with the frozen question plans. |
| The index hides required context. | A question requires files not named by its packet routes, or a packet exceeds 4,000 words. | Recompute every packet and follow each question route. |

## Experimental unit and eligibility

The unit is one fresh public package covering three distinct answerable-now
questions. Each question fixes the facts that select its FCRA and Regulation V
path. The exact questions have no prior candidate answer and must not appear in
worked examples. FCRA-only questions, unresolved paths, and unrelated source
families are excluded. There are no answer-model repetitions or calls.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Fresh v5 package | Current skill, frozen questions and brief, broad frozen source pool, empty output, no prior aids or private controls | Question-first build under the corrected contract |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact hashes in `freeze-manifest-v1.json` |
| Candidate authority | Only exact spans selected from the frozen source pool |
| Other aids | Newly authored rules, matched casebook, playbook, guide, index, relations |
| Draft or history | Empty output; no prior FCRA aids or results |
| Provider, model, effort | Fresh Codex builder and separate reviewer; no candidate model call |
| Calls and output budget | `0` candidate and `0` judge calls |
| Judge and rubric | Independent artifact rubric in `reg-b-quality-standard.md` |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: not applicable to artifact qualification.
- Absolute dimension ranking: eight artifact-review categories, `0` to `2`.
- Required-item and material-error review: all three question plans, every
  authority unit, every aid, every route, and every automatic failure.
- Primary paired contrast for causal interpretation: none.
- Ceiling and remaining-headroom report: not applicable.
- Planned model and matter slices: each public question separately.
- Planned uncertainty or effect-size report: reviewer findings, not statistics.
- Multiple-contrast rule, if applicable: none.

## Evaluation

The independent reviewer must first create a fresh public question-to-issue
map. Only then may it inspect the coverage plan and candidate aids. It must
verify every selected authority quote, every question-material branch, every
matched contrast, every packet route, all role separation, and all source
limits. It may open private coverage only after its public issue map is frozen.

## Failure, retry, and replacement rules

- Usable answer: not applicable; no legal answer call.
- Unusable answer: not applicable.
- Provider failure: preserve a builder or reviewer failure in the run log.
- Retry rule: correct validator or review findings in the same build only
  before final qualification; preserve each attempt and focused rereview.
- Malformed but usable output: a malformed artifact fails its validator.
- No-answer rule: not applicable.
- Replacement rule: never replace frozen inputs.
- Exclusion rule: no post-hoc removal of a question, source branch, or finding.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 0 |
| Judge calls | 0 |
| Independent reviews | 1 full review plus focused rereview if corrected |
| Input tokens | Not a candidate-answer measure |
| Output tokens | Not a candidate-answer measure |
| Latency | Record wall time |
| Cost | No candidate or judge cost |
| Artifact-development effort | Record builder and reviewer work |

## Quality selection and stopping rule

Qualify only if both validators report `valid=true`, no automatic legal-review
failure remains, source fidelity, scope coverage, casebook reasoning, and
playbook usefulness each score `2`, and no other category scores below `1`.
A failed build stops Wave 1C and yields no answer-quality result.

## Authorized scope

Allowed: `experiments/fcra-wave-1b-question-first-v5/`, the fresh builder,
both validators, one independent review, and focused corrections/rereview.
Conditional authority for Wave 1C version 2 exists only after qualification.
Wave 2, application work, promotion, commit, push, and deployment are excluded.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [ ] Source-to-score coverage complete.
- [x] Candidate/evaluator separation designed.
- [x] Models and efforts not applicable to build qualification.
- [x] Candidate and judge schemas not applicable to build qualification.
- [x] Builder and reviewer sequence frozen.
- [x] Expected model call counts reconcile at zero.
- [x] Exact public inputs, method, and source manifest hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
