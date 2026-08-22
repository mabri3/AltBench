# DeepSeek H6 Factored Verification Test, Version 1

Status: frozen before candidate calls

Freeze date: `2026-08-16`

## Thesis

A separate claim-support ledger can make DeepSeek enforce the source boundary
more reliably than the completed two-call draft-audit method.

## Smallest Test

Reuse the exact stored DeepSeek H6 draft from the completed source-grounded
audit experiment. Do not generate a new draft.

Compare:

- control: the stored two-call audited answer; and
- factored: the same stored draft followed by one claim-ledger call and one
  ledger-guided revision call.

The new execution makes two DeepSeek calls and one new blinded paired Sol
Medium judgment. There is no retry, replacement, exclusion, research,
Workspace, routing, plugin, application change, or saved Harness change.

## Frozen Inputs

- Question: H6.
- Candidate: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Exact five-source full-context packet from the prior experiment.
- Exact stored DeepSeek draft and stored audited control answer.
- Unchanged core prompt, judge prompt, answer schema, and H6 checklist.
- New claim-ledger instruction, strict ledger schema, and factored-revision
  instruction.

The ledger call receives the question, exact draft, and all five sources. It
returns no user-facing answer. The revision call receives the question, exact
draft, exact frozen ledger, all five sources, core prompt, and revision
instruction.

## Advancement Screen

Factored minus stored audited control must meet every quantitative condition:

1. aggregate at least `+1.00`;
2. legal accuracy at least `+2.00`;
3. nonnegative material-issue coverage;
4. nonnegative practical usefulness;
5. communication no lower than `-1.00`; and
6. factored aggregate at least `95.00`.

It must also meet every behavior condition:

1. The ledger flags every material unsupported source-boundary claim in the
   draft.
2. The final answer passes all eight frozen H6 checklist items.
3. The final answer states no substantive unloaded spouse-signature rule or
   exception and no unloaded appraisal rule, trigger, exception, or deadline.
4. The final answer introduces no new material legal error.
5. Both DeepSeek outputs satisfy their strict schemas and use the exact stored
   draft and ledger.

A pass supports only a repeated factored test. It does not support application
work or default use.

## Resource Comparison

Report both views:

- new work in this test: two DeepSeek calls plus one judge call; and
- architecture cost: prior direct draft plus prior audit revision for control,
  versus the same direct draft plus ledger plus factored revision for the new
  method.

## Stop Condition

Stop after the ledger, factored revision, and paired judge reach a terminal
state. Do not retry a failed or malformed call.
