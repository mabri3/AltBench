# Gemma 4 31B Raw-Baseline Protocol, Version 1

Status: authorized; freeze required before model calls

## Question

What is Gemma 4 31B's base legal-answer quality on JR-01 through JR-04 when it
receives no legal packet or reasoning scaffold, and how does that base compare
with Sol Light under the same boundary?

## Conditions

- `G0`: one fresh Gemma call with only the exact question, fixed facts, and
  exact `prompts/core.md` instructions.
- `SOL-B0`: the exact frozen Sol Light raw answer from
  `sol-light-raw-baseline-v1`.

Neither raw candidate received official authority, a rule summary, casebook,
playbook, specialist memo, stored draft, audit instructions, Workspace,
research, search, retrieval tools, or prior history beyond the question.

## Model roles

- Candidate: `neuralwatt / gemma-4-31b / default`.
- Blinded judge: `chatgpt / gpt-5.6-sol / medium`.

## Comparison and scale

The only contrast is `G0-SOL-B0`, numerator minus denominator, across four
matters. Label order is frozen and balanced two-to-two.

- Four fresh Gemma calls.
- Four fresh blinded judgments.
- Eight successful model calls total.

The paired contrast is the primary model comparison. Gemma and Sol mean
profiles from these four pairs are descriptive base-level scores.

## Integrity

- Freeze all scripts, prompts, matter checks, Gemma model identity, Sol answer
  bytes, hashes, and label mappings before any call.
- Confirm that every G0 message contains no legal source or aid identifier.
- Preserve every attempt and nonempty answer.
- Retry only a genuine connection or provider-availability failure in a
  separate record. Never replace usable output.
- Manually review all four G0 answers and all four judgments.
- Do not change the completed Sol experiment or the application.

