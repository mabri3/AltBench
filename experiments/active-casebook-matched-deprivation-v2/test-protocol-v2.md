# Active Casebook Matched-Deprivation Extension, Version 2

Status: authorized fresh full run after version 1 infrastructure failure

## Question

Does the casebook analogy view still underperform when the rules specialist
receives only the matched rule summary and no official source corpus?

## Conditions

- `S0`: reuse the exact audit-only final answer from `active-casebook-v1`.
- `S1p`: create a new rule-summary-only specialist memo, then run the same
  source-grounded auditor over the same exact stored A draft.
- `S2`: reuse the exact casebook-assisted final answer from
  `active-casebook-v1`.

The `S1p` specialist receives only the question and the frozen matched rule
summary. It does not receive official sources, the stored draft, casebook,
playbook, audit instructions, or evaluator controls. The memo limit remains
250 words.

The `S1p` final auditor receives the same question, official authority,
matched rules, exact stored A draft, core prompt, audit instruction, and
500-word limit used by S0 and S2. Its only new input is the S1p memo.

## Primary Contrasts

- `S2-S1p`: casebook analogy view minus equally deprived rules view.
- `S1p-S0`: deprived rules view minus audit alone.

Use one fresh blinded Sol Medium judgment for each contrast and model-matter
cell. Do not derive either contrast from old absolute scores.

## Scale

- Four frozen answerable-now matters.
- Luna, Gemini, and DeepSeek candidate models.
- One fresh repetition of all S1p cells.
- `12` new S1p specialist calls.
- `12` new S1p final-auditor calls.
- `24` new paired Sol judgments.
- `48` new calls in total.

## Integrity Rules

- Version 1 remains an immutable failed attempt. Do not copy, repair, or
  replace any version 1 candidate output.
- Rerun all twelve S1p cells under the version 2 ID. Do not rerun only the two
  failed version 1 cells.
- Reuse S0 and S2 answer bytes and hashes exactly. Do not rerun, repair, or
  replace them.
- Preserve every nonempty new output. Do not retry, replace, repair, or
  silently exclude a version 2 call.
- Keep the original three observed casebook memo boundary violations in the
  primary result. Report the predeclared sensitivity result that omits those
  cells from `S2-S1p`.
- Do not add a memo-boundary instruction, playbook, casebook revision,
  routing, Workspace, research, or application change.
- Blind model and condition identity from the judge and balance neutral labels
  within each lane.

## Interpretation

- If `S2-S1p` moves near zero, unequal specialist source access materially
  affected the old `-2.246` result.
- If it remains negative across models and matters, the current analogy view
  underperforms the rule-summary view under matched deprivation.
- If it becomes positive, the current casebook adds value after the source
  access confound is removed.

Report direction and size without a fixed minimum-delta discard rule. Read all
new memos and answers. Inspect all judgments. Distinguish specialist content
failure from auditor use.

## Stop Rule

After the result and manual review are preserved, do not add a playbook or
change the application. Proceed only to the separately authorized
one-pass-versus-two-pass probe.
