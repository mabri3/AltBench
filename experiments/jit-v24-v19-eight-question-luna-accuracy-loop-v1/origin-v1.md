# JIT v24/v19 eight-question Luna accuracy loop — Origin

Status: **ready for no-call preflight**

## Decision at stake

Find a small, general prompt-only descendant of JIT map v24 and revision v19
that gives every one of eight fixed Luna Medium answers a Sol Medium legal-
accuracy score of at least 95 in the same iteration.

## User authorization

On 2026-08-22, the user expressly authorized a prompt-training loop using Luna
Medium, map v24, revision v19, a 95 legal-accuracy floor for every question,
and a maximum of 100 iterations. The user confirmed this eight-question set:

- `FC-18`, `FC-13`, `FC-17`, and `CX-17`;
- `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, and `FCRA-AN-01`.

Immutable descendants of the map and revision prompts are the only inputs that
may change. Each later iteration changes one small general rule in one prompt.

## Prior evidence

- The earlier adaptive four-question loop selected map v24 with revision v19.
  It scored 96, 96, 98, and 98 for legal accuracy on the four established
  questions.
- The fixed-prompt four-new-question transfer scored 97, 98, 96, and 78.
  CX-17 contained a materially unsafe ECOA/FCRA reason-substitution error.
- The CX-17 map created that error. The revision preserved it even though the
  exact separation rule was in candidate context.
- FC-17 also presented recommended recordkeeping as a statutory condition.

## Why this loop has priority

The largest observed loss is a map application error that crosses into the
final answer. A bounded prompt-only loop can test whether one general rule can
repair this behavior without changing questions, facts, sources, evaluator,
model, schemas, or code.
