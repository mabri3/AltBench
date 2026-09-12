# W1C Counteroffer N4 Adaptive Counterargument Loop — Terra — Protocol v1

Status: **complete; frozen for execution**

## Decision question

For Terra Medium and Terra High on frozen `W1CCOUNTEROFFER-N4`, does adding a
mandatory counterargument register and exhaustion gate to the same adaptive
plan-and-work loop improve absolute legal-answer quality and prevent the
material FCRA branch-selection error?

## Experimental unit and arms

One unit is one complete loop and final answer. Four cells run independently
and concurrently:

| Effort | Adaptive control | Counterargument treatment |
|---|---|---|
| Medium | Model chooses each next analysis step | Same loop plus required counterargument register and exhaustion gate |
| Max | Model chooses each next analysis step | Same loop plus required counterargument register and exhaustion gate |

Each cell has a minimum of 6 and maximum of 20 candidate calls. A call is one
loop iteration. The final answer must be returned within an iteration; there
is no extra answer call. The model can finish from iteration 6 onward. At
iteration 20 the host requires a best-effort final answer and records whether
the normal completion gate was satisfied.

## Treatment and held constants

The only within-effort treatment change is the mandatory counterargument rule.
Question, facts, assumptions, official candidate packet, core prompt, state
schema, minimum/maximum iterations, provider, model, effort, answer limit, and
judge are held constant.

Both loops maintain an explicit plan, resolved and open issues, conclusions,
authority links, counterargument records, next action, and final answer. The
control may choose counterargument work but is not required to do so. The
treatment cannot finish normally unless:

1. every material conclusion has a counterargument record;
2. every counterargument is defeated, accepted, or disclosed as unresolved;
3. no unresolved counterargument would change the recommended product action;
4. two consecutive iterations report no new material counterargument; and
5. at least six iterations have completed.

Repeated paraphrases do not count as progress. The model chooses its next
analysis action. The host only preserves state, applies the frozen gates, and
requests continuation or finalization.

## Hypotheses and rivals

| Hypothesis | Supporting result | Falsifying result |
|---|---|---|
| Mandatory counterargument exhaustion improves branch selection | Treatment removes the Max FCRA error and improves accuracy/usefulness without treatment-caused material harm | Treatment repeats the error or causes new material errors |
| Adaptive iteration alone is sufficient | Control and treatment reach the same correct result and similar profiles | Treatment uniquely repairs an error or omission |
| More calls only amplify the selected branch | Both loop arms repeat or strengthen the wrong Max conclusion | Either loop revises the conclusion after contrary analysis |
| Improvement is effort-specific | Treatment direction differs between Medium and Max | Direction and item changes are similar in both efforts |

## Evaluation

One blind four-candidate Sol Medium judgment scores every answer independently
before ranking them. Candidate labels contain no model, effort, or treatment
metadata. The judge receives the same complete clean evaluator authority,
private source-grounded reference, eight required items, four guards, and five
weighted dimensions used in the direct N4 baseline.

Primary reporting order:

1. absolute aggregate and five dimensions for all four cells;
2. material errors, required items, and guards;
3. counterargument-minus-control within each effort;
4. loop trace: iterations, conclusion changes, counterarguments, completion
   status, and intermediate-to-final transfer;
5. calls, latency, tokens/cost when reported, and answer length.

Stored direct and VALL scores are contextual comparisons only. They are not
part of the new causal contrast.

## Failure and retry rules

Any non-empty schema-valid loop state is usable. Retry only empty output or a
transient connection, timeout, rate, quota, 429, or 5xx failure, up to three
attempts for that iteration. Preserve every attempt. Do not replace weak
usable work. A cell that cannot produce a non-empty final answer after its
allowed retries is a technical no-answer, not a legal-quality zero.

## Expected resources and scope

- Candidate calls: minimum 24, maximum 80.
- Judge calls: 1.
- Concurrent candidate cells: 4.
- Provider timeout: 1,200 seconds per candidate iteration.
- Independent review: main-agent manual review of all four finals, all loop
  states, and the Sol judgment.

Authorized: this experiment folder, the calls above, analysis, manual review,
and control-plane records. Excluded: application changes, live web research,
VALL material, private-reference leakage, prompt promotion, commits, pushes,
and deployment.
