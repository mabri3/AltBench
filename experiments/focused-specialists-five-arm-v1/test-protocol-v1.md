# Focused Specialists Five-Arm Protocol, Version 1

Status: authorized; freeze required before paid calls

## Question

Does the focused rules-specialist gain repeat on the stored repetition-two
drafts, and do an independent challenge specialist, playbook associate, or
rule-constrained casebook associate add value to that focused path?

## Frozen conditions

| ID | Associate context | Final auditor context |
|---|---|---|
| S0 | None | Authority, rules, stored A draft |
| S1 | Question and matched rules | Same context plus decision memo |
| S2 | Independent decision and challenge associates, each with question and matched rules | Same context plus both memos |
| P | Question, matched rules, and playbook | Same context plus playbook-associate memo |
| C | Question, matched rules, and casebook | Same context plus casebook-associate memo |

`S1` is also the approved `R` rules-associate arm. The decision memo is reused
byte-for-byte in `S1` and `S2`. The two `S2` associates do not receive the
stored draft or each other's memo.

All associate memos are internal aids, not authority. Each has a 250-word
limit. Every final answer has a 500-word limit.

## Contrasts

Primary:

1. `S1-S0`: focused rules associate versus audit only.
2. `S2-S1`: added independent challenge associate.
3. `P-S1`: playbook material added to the associate context.
4. `C-S1`: casebook material added to the associate context.

Supporting:

5. `S2-S0`: total two-associate path versus audit only.
6. `P-C`: playbook associate versus casebook associate.

Each contrast receives one fresh, blinded, label-balanced Sol Medium judgment
per model-matter cell. Do not derive a contrast from absolute scores produced
in a different pair.

## Scale

- Four frozen answerable-now matters.
- Stored repetition-two A drafts only.
- Luna, Gemini, and DeepSeek candidate models.
- One fixed `chatgpt / gpt-5.6-sol / medium` judge.
- `48` associate calls, `60` final-auditor calls, and `72` paired judgments.
- `180` calls total.

## Integrity rules

- Freeze every input, prompt, source, draft, model, schedule, and label mapping
  before calls.
- Preserve every nonempty output even if schema parsing fails.
- Do not replace or retry a usable output.
- Preserve provider failures. Retry only a genuine connection or provider-
  availability failure under a separate recorded attempt, consistent with the
  user's standing instruction.
- Associates never receive the stored draft or official authority.
- The final auditor never receives the full casebook or playbook.
- The judge never receives condition, provider, model, or specialist identity.
- Report every failure, word-limit violation, degenerate output, call, token,
  latency, and available cost value.
- Read all 48 memos and 60 final answers. Inspect every judgment and check the
  frozen matter issue lists and error guards.

## Interpretation

Read direction, consistency across models and matters, dimensions, and manual
legal errors together. Do not discard a small directional gain only because it
misses a fixed score threshold. Do not call a condition useful when its gain is
caused by a repeated material legal error, unsupported branch expansion, or
provider failure.

This run tests repeatability on another draft sample. It does not establish
generalization to new questions or automatic context routing.

## Stop rule

After automated analysis and manual review are preserved, stop for user review.
Do not modify the application, enable a specialist workflow, add routing, or
promote a condition automatically.

