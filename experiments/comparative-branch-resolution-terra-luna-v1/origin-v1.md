# Comparative Branch Resolution Terra and Luna V1 — Origin

Status: **complete before calls**

## Decision at stake

Whether comparative branch resolution should replace the unconditional visible
fork as the next bounded loop candidate for Terra Medium and Luna Medium.

## Discussion summary

The Terra evidence-first experiment showed that a same-model critic and
adjudicator can accept a wrong objection and reverse a correct FC18-N2 answer.
The first visible-fork test avoided that reversal by keeping the correct shared
answer controlling. The later Luna replication produced the opposite case:
three objections were useful, and keeping the shared answer controlling
preserved known errors and reduced quality.

The user proposed a revised rule: show a fork only for genuine ambiguity; if
one branch is materially better and free of error, use it. Discussion then
added a necessary fourth outcome for cases such as W1, where neither complete
answer is error-free. This experiment implements that rule without changing
the application or any prior frozen artifact.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Terra evidence-first gate | Shared `95.188`; direct and gated about `88.4`; wrong FC18-N2 objection accepted. | Exact matched trace | Unconditional revision was unsafe. |
| Terra fork display | Safe FC18-N2 answer scored `90.25`, above wrong revisions but below correct shared `94.85`. | Blind four-way grade | Fork was useful only because shared was correct. |
| Luna fork replication | Gated `85.963`; direct `84.663`; fork `74.413`; shared `78.350`. | Two-model transfer evidence with same matters | Fork kept known errors controlling. |

## Unresolved question

Can each model use a structured whole-answer comparison to choose a valid
branch, preserve a genuine ambiguity, or reject both, without repeating the
Terra reversal or the Luna rollback error?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Another same-model advocate debate | It already failed on Terra and changes more calls than the decision point requires. |
| Independent cross-model adjudicator | This test first measures the revised rule in both requested candidate lanes. |
| New answers from scratch | Reusing exact stored branches isolates branch selection and conditional synthesis. |
