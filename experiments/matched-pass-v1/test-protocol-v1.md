# Matched-Budget One-Pass Versus Two-Pass Test, Version 1

Status: authorized; freeze required before calls

## Question

At the same two-call candidate budget, is the second call more useful when it
revises the first answer than when it answers independently from scratch?

## Conditions

For each model-matter cell:

- `A`: one common first-pass answer from the question, official authority,
  matched rule summary, and core prompt.
- `I`: one fresh independent answer from scratch. It receives the same
  question, sources, rules, core prompt, model settings, and 500-word limit. It
  does not receive A.
- `R`: one neutral revision of exact A. It receives the same question,
  sources, rules, core prompt, model settings, and 500-word limit, plus A and a
  short instruction to correct errors and omissions.

A is the shared first call for both conceptual strategies. I and R are two
alternative ways to spend the matched second call. Sharing A saves one actual
call per cell without changing either second-call input.

## Contrasts

- Primary: `R-I`. This tests revision versus independent resampling at the
  same two-call conceptual budget.
- Diagnostic: `R-A`. This measures direct change from the first draft.
- Diagnostic: `I-A`. This estimates ordinary independent-sample variation.

Use a fresh blinded Sol Medium judgment for every contrast and cell.

## Controls

- Four frozen answerable-now near-transfer matters.
- Luna, Gemini, and DeepSeek candidates; one repetition.
- Sol Medium judge.
- Same official authority and matched rule summary in every candidate call.
- Same core prompt, answer schema, 500-word limit, model, and effort.
- Balance I/R execution order after A and balance judge labels.
- Isolate histories. I must not receive A. R must receive exact A.

The R call necessarily has A as extra input. That prior-draft access is the
tested mechanism. Report actual calls, tokens, and latency rather than claiming
literal token equality.

## Scale

- `36` candidate calls: 12 A, 12 I, and 12 R.
- `36` judge calls: 12 for each contrast.
- `72` calls total.

## Integrity Rules

- Do not add audit instructions, casebook, playbook, Workspace, routing,
  research, or application behavior.
- Preserve every nonempty output.
- If a call fails because of authentication, transport, or connection, retain
  the failed attempt and retry that call once, as authorized by the user.
- Do not retry or replace a usable answer.
- Report direction and size. Do not discard a small change by threshold.
- Read every answer and judgment before interpretation.

## Interpretation

- Positive `R-I`: revision uses the second call better than independent
  resampling.
- Near-zero `R-I`: the repeated second-pass signal may mainly reflect more
  model sampling rather than revision.
- Negative `R-I`: independent resampling is a better use of the second call
  for this workflow.

The test does not decide whether two paid calls are cost-justified against one
paid call. It isolates how to use a fixed two-call budget.
