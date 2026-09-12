# W1C Counteroffer N3 Adaptive Counterargument Loop — Terra — Protocol v1

Status: **frozen for execution**

## Decision question

For Terra Medium and Terra High on frozen `W1CCOUNTEROFFER-N3`, does adding a
mandatory counterargument register and exhaustion gate to the same adaptive
plan-and-work loop improve absolute legal-answer quality and prevent the
unsupported retention-scope error?

## Experimental unit and arms

One unit is one complete loop and final answer. Four cells run independently
and concurrently.

| Effort | Adaptive control | Counterargument treatment |
|---|---|---|
| Medium | Model chooses each next analysis step | Same loop plus required counterargument register and exhaustion gate |
| High | Model chooses each next analysis step | Same loop plus required counterargument register and exhaustion gate |

Each cell has a minimum of 6 and maximum of 20 candidate calls. A call is one
loop iteration. The final answer must occur within an iteration. The model can
finish from iteration 6 onward. At iteration 20 the host requires a best-effort
final answer and records whether the normal gate was met.

## Treatment and held constants

The only within-effort treatment change is the mandatory counterargument rule.
Question, facts, assumptions, official packet, core prompt, state schema,
iteration bounds, provider, model, effort, answer limit, and judge are held
constant. Each arm has isolated history.

The treatment cannot finish normally unless every material conclusion has a
counterargument record; every counterargument is defeated, accepted, or
disclosed; no unresolved counterargument changes the product action; two
consecutive iterations find no new material counterargument; and at least six
iterations have completed.

## Hypotheses and rivals

| Hypothesis | Supporting result | Falsifying result |
|---|---|---|
| Counterargument exhaustion improves rule-scope control | Treatment avoids G05 and improves accuracy or support without new material harm | Treatment repeats G05 or causes a new guard breach |
| Adaptive iteration alone is sufficient | Control and treatment reach the same correct result and similar profiles | Treatment uniquely repairs a material error |
| More calls amplify the selected rule | Both arms extend the 25-month rule to all audit records | Either arm separates required records from recommended proof records |
| Effect is effort-specific | Treatment direction differs between Medium and High | Direction and item transitions are similar at both efforts |

## Evaluation

One blind four-candidate Sol Medium judgment scores each answer independently
before ranking them. It receives the complete clean evaluator authority, the
private source-grounded N3 reference, ten required items, five guards, and the
five weighted dimensions.

Report absolute aggregate and dimensions first, then items and guards,
counterargument-minus-control contrasts, loop trace, and resources. Historical
Luna scores are context only.

## Failure and retry rules

Any non-empty schema-valid loop state is usable. Retry only empty output or a
transient connection, timeout, rate, quota, 429, or 5xx error, up to three
attempts for that iteration. Preserve every attempt. Never replace a weak
usable answer. A technical no-answer is not a quality score of zero.

## Resources and boundaries

- Candidate calls: minimum 24, maximum 80.
- Judge calls: 1.
- Concurrent candidate cells: 4.
- Provider timeout: 1,200 seconds per candidate iteration.
- Manual review: all four finals, loop states, and the blind judgment.

Resource measures have no selection weight. Excluded: application changes,
web research, VALL teaching aids, private reference leakage, prompt promotion,
commits, pushes, deployment, and cross-question generalization claims.

## Freeze checklist

- [x] Origin and question exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models, efforts, schedule, and balanced blind labels verified.
- [x] Candidate schema inherited byte-exact from completed N4 run.
- [x] Judge schema generation inherited from completed N4 run.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
