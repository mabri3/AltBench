# Wave 1C audit-addendum preservation hook — Test Protocol, Version 1

Status: **frozen before outputs and judge calls**

## Decision question

Can a deterministic post-audit hook improve the three frozen Wave 1C answers
without making a new candidate-model legal judgment?

## Objective and target population

- Objective: select the higher-quality answer.
- Matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, and `W1C-ACCOUNT`.
- Model lanes: the exact frozen Luna Medium and Gemini Medium outputs.
- Primary unit: one model-question pair.
- Scope of conclusion: this exact audit-addendum hook on these six records.

## Primary hypothesis

Appending a non-empty candidate-visible correction ledger to the exact final
answer will preserve missing legal-path work and improve at least one required
item without causing any new critical-guard breach, material legal error, or
cell-level aggregate loss.

## Rival hypotheses

| Rival | Different prediction | Distinguishing observation |
|---|---|---|
| The ledger contains useful corrections but is not user-facing prose. | Coverage rises, but communication or usefulness falls enough to reduce aggregate quality. | Negative aggregate with positive item transition. |
| The ledger contains a wrong or speculative audit finding. | The hook introduces a new material error, changed fact, or guard breach. | Manual and judge review identify treatment-caused harm. |
| The final already contains the useful audit content. | The hook adds length without item improvement. | No positive required-item transition. |
| Judge preference, not preservation, drives the result. | Scores move without an item or omission change tied to appended text. | Judgment rationale lacks a text-grounded transition. |

## Arms

| Arm | Process | Changed factor |
|---|---|---|
| `control` | Exact isolated-path final answer from the frozen prior run. | None. |
| `hook` | Exact control plus an `Audit-preserved addendum` containing the exact audit ledger, unless the ledger expressly says the audit passed with no correction. | Deterministic preservation only. |

The hook does not edit, summarize, select, or generate legal text. It makes no
candidate-model call. It does not inspect private evaluator items or guards.

## Held constant

Question, facts, candidate-visible authority, prior path analyses, prior audit,
base answer, model identity, and prior candidate-call history are exact frozen
artifacts. The paired judge sees the same official authority, private items,
guards, rubric, model, effort, and output schema for both arms.

## Endpoints and decision rules

Report absolute aggregate and all five dimensions for both arms. Report every
required-item transition, guard transition, material error, omission, changed
fact, answer length, and paired delta.

The hook advances only if all conditions pass:

1. no new critical-guard breach;
2. no new material legal error or changed fixed fact;
3. no model-question aggregate loss;
4. at least one incorrect, partial, or not-addressed item becomes correct; and
5. all six paired judgments complete validly.

One negative cell parks this exact universal hook. A positive cell remains a
bounded mechanism signal, not an application default.

## Blind evaluation

Use `chatgpt / gpt-5.6-sol / medium`. Alternate label position across the six
cells. Score each answer independently before comparison. Do not reward
length. Candidate identity, arm name, experiment identity, and prior scores
are hidden.

## Failure rules

- Hook generation is valid only when source hashes match the freeze.
- A control answer or audit ledger that is empty invalidates that cell before
  judge calls.
- A ledger that contains the explicit prior `Audit Status: PASSED` marker
  produces an exact-control hook output.
- A judge technical failure can receive up to two retries with the exact same
  prompt. Preserve every attempt.
- Never replace a valid low score or change an answer after judging starts.
- Missing judgments are missing, not zero.

## Exclusions

No new candidate call, prompt change, source change, legal rule in code,
question-specific correction, application change, plugin, routing system,
second judge, deployment, commit, or push.
