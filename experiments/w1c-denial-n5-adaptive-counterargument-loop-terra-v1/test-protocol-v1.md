# W1C Denial N5 Adaptive Counterargument Loop — Terra — Protocol v1

Status: **complete; frozen for execution**

## Decision question

For Terra Medium and Terra High on frozen `W1CDENIAL-N5`, does adding a
mandatory counterargument register and exhaustion gate to the same adaptive
plan-and-work loop improve absolute legal-answer quality and prevent the
material approval-versus-adverse-action branch error?

## Experimental unit and arms

One unit is one complete loop and final answer. Four cells run independently
and concurrently:

| Effort | Adaptive control | Counterargument treatment |
|---|---|---|
| Medium | Model chooses each next analysis step | Same loop plus required counterargument register and exhaustion gate |
| High | Model chooses each next analysis step | Same loop plus required counterargument register and exhaustion gate |

Each cell has a minimum of 6 and maximum of 20 candidate calls. A call is one
loop iteration. The final answer must be returned within an iteration. The
model can finish from iteration 6 onward. At iteration 20 the host requires a
best-effort final answer and records whether the normal completion gate passed.

## Treatment and held constants

The only within-effort treatment change is the mandatory counterargument rule.
Question, facts, assumptions, official candidate packet, core prompt, state
schema, iteration bounds, provider, model, effort, answer limit, and judge are
held constant. The exact stored draft is frozen for provenance and contextual
comparison but is not candidate-visible, matching the N4 ReAct mechanics.

Both loops maintain a plan, resolved and open issues, conclusions, authority
links, counterarguments, next action, and final answer. The treatment cannot
finish normally unless every material conclusion has a resolved or disclosed
counterargument, no unresolved counterargument changes product action, two
consecutive iterations find no new material counterargument, and six
iterations have completed.

## Hypotheses and rivals

| Hypothesis | Supporting result | Falsifying result |
|---|---|---|
| Mandatory counterargument exhaustion improves branch selection | Treatment closes the false adverse-action branch without new material harm | Treatment repeats the branch error or causes new material errors |
| Adaptive iteration alone is sufficient | Control and treatment reach the same correct result and similar profiles | Treatment uniquely repairs an error or omission |
| More calls amplify the selected branch | Both loop arms repeat or strengthen the wrong stored conclusion | Either loop revises the conclusion after contrary analysis |
| Improvement is effort-specific | Treatment direction differs between Medium and High | Direction and item changes are similar at both efforts |

## Evaluation

One blind four-candidate Sol Medium judgment scores every answer independently
before ranking. It receives the same complete clean evaluator authority,
private source-grounded reference, 11 required items, five guards, and five
weighted dimensions used in the stored N5 evaluation.

Report absolute aggregate and dimensions first, then items and guards, paired
within-effort contrasts, loop trace, and resources. Stored Luna scores are
context only.

## Failure and retry rules

Any non-empty schema-valid loop state is usable. Retry only empty output or a
transient connection, timeout, rate, quota, 429, or 5xx failure, up to three
attempts for that iteration. Preserve every attempt. Do not replace weak usable
work. A cell without a non-empty final answer after allowed retries is a
technical no-answer, not a legal-quality zero.

## Expected resources and scope

- Candidate calls: minimum 24, maximum 80.
- Judge calls: 1.
- Concurrent candidate cells: 4.
- Provider timeout: 1,200 seconds per candidate iteration.
- Review: all finals, final states, and the blind judgment.

Authorized: this experiment folder and calls, analysis, manual review, and
results. Excluded: application changes, web research, VALL materials, private
reference leakage, prompt promotion, commits, pushes, and deployment.
