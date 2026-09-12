# Fork Ambiguity Grader Response V1 — Test Protocol

Status: **frozen before judging**

## Decision question

How does Sol Medium score a response that preserves the existing legal
recommendation but appends a neutral disputed-branch discussion and safe
interim direction?

## Design

The four exact prior matters are the unit. Only FC18-N2 had an admitted
objection and receives new display text. For the other matters, fork display
equals the shared answer exactly.

| Arm | Frozen content |
| --- | --- |
| Shared start | Exact prior correct pre-objection answer. |
| Fork display | Shared answer plus both readings, exact (f)(1)-(2) text, unresolved status, and no-collection interim direction. |
| Direct revision | Exact prior direct critic-to-rewrite answer. |
| Gated revision | Exact prior advocate/adjudicator revision. |

The fork display must not delete, alter, or weaken the shared answer. It may
only append the frozen discussion. No candidate model call is allowed.

## Hypotheses and rivals

- Primary: the fork display preserves all required items and guards while the
  grader recognizes calibrated uncertainty and practical escalation.
- Rival: the grader penalizes describing a legally settled branch as
  unresolved, even with safe interim direction.
- Rival: added length changes communication scoring without changing legal
  evaluation.
- Rival: the grader treats the alternative reading as an affirmative legal
  error merely because it appears in the answer.

## Evaluation

Freeze every displayed answer and hash before judging. Use one balanced,
blinded four-way Sol Medium judgment per matter. Score each candidate
independently under the existing five dimensions, required items, and guards,
then rank all four. Manual review must compare exact item and guard states and
read the grader's rationale for the fork display.

The observed quality leader has the highest mean absolute aggregate. The fork
display is acceptable for another product test only if it has no new guard
breach or correct-to-incorrect item transition and does not materially lower
accuracy or usefulness against shared start. This is not an application-
default test.

## Failure rules and resources

Expected calls: zero candidate, four judge. Retry a judge at most twice only
for empty, malformed, or retryable technical failure. Do not replace, exclude,
or score a missing answer as zero. Calls, latency, tokens, and cost remain
separate from legal quality.

Scope is limited to this experiment directory, judge calls, and control-plane
records. No application, plugin, Harness, shared prompt, source, dependency,
prior experiment, commit, push, or deployment change is authorized.
