# Active Casebook Probe, Version 1

Status: authorized; freeze required before calls

## Question

Does a separately generated casebook analogy map improve a source-grounded
audited answer more than an equally costly independent rules view?

## Conditions

All conditions start from the same exact stored A answer for the same model and
matter.

| Condition | Additional view | Final auditor context |
|---|---|---|
| S0 | None | Official authority, matched rules, stored A |
| S1 | Independent rules issue memo | Same context plus the rules memo |
| S2 | Independent casebook analogy map | Same context plus the analogy map |

S1 and S2 each add one specialist call and one memo capped at 250 words. The
same source-grounded auditor produces all final answers with a 500-word cap.

The rules specialist receives the question, four official sources, and matched
rules. It does not receive the stored draft, casebook, playbook, or evaluator
controls.

The casebook specialist receives the question and casebook only. It does not
receive the stored draft, official sources, rules, playbook, or evaluator
controls. It must produce an analogy map, not a legal answer.

The final auditor receives the question, official sources, matched rules, and
the exact stored A answer. S1 also receives its rules memo. S2 also receives
its casebook memo. The auditor does not receive the casebook itself.

## Scale and models

- Four existing answerable-now roles-and-permissions matters.
- Repetition 1 stored A answer only.
- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- 24 specialist calls plus 36 final-auditor calls: 60 candidate-model calls.
- Three paired contrasts per cell: 36 fresh blinded judge calls.

Specialist order, final-condition order, and judge labels are balanced as far
as four matters permit within each lane and exactly across the full run.

## Contrasts and interpretation

The main contrast is `S2-S1`. It tests casebook-view content against another
rules view while holding the additional call count constant.

Supporting contrasts are:

- `S2-S0`: total casebook-assisted path against audit alone.
- `S1-S0`: another rules view against audit alone.

Report every paired mean, dimension, win/loss/tie count, model result, matter
result, failure, and resource delta. Do not treat a fixed minimum score delta as
a noise estimate or discard rule.

Call S2 directionally positive when the combined `S2-S1` aggregate is above
zero and accuracy is nonnegative. This is evidence for a second repetition,
not evidence for application promotion. A repeated material error unique to S2
blocks replication until its cause is understood.

If S2 is negative, inspect the trace before rejecting the mechanism:

1. Did the casebook memo identify a valid distinction that the auditor ignored?
2. Did the memo itself copy, invent, or misapply an example?
3. Did the auditor import an unsupported point from the memo?

## Operational rules

- Freeze exact artifacts, sources, drafts, models, schedules, and prompts before
  paid calls.
- Preserve every nonempty model output even if schema parsing fails.
- Do not retry, replace, repair, or silently exclude a call.
- If a specialist fails, make the dependent final-answer attempt without a
  memo and record the failure.
- Judge only available nonempty final answers. Never invent a score for a
  missing answer.
- Use the frozen mechanical degeneration detector from the C2-versus-E test as
  a diagnostic only. Do not exclude an answer from the primary result.
- Blind condition and model identity from the judge. Randomize neutral labels.
- Tell the judge that official sources and matched rules were available to all
  final auditors. Do not describe internal aids as primary authority.

## Manual review

Read all 36 final answers and all 24 specialist memos. Check the frozen issue
lists and guards, example copying, unsupported transfer, valid memo insights,
auditor uptake, material content gained or lost, word-limit compliance, and
judge errors.

## Stop rule

After the initial repetition, report and stop for user review. Do not run the
second repetition, add a playbook view, change the application, or promote a
condition automatically.

