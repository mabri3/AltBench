# Sol Light Raw-Baseline Protocol, Version 1

Status: authorized; freeze required before model calls

## Question

What is Sol Light's base legal-answer quality on JR-01 through JR-04 when it
receives no legal packet or reasoning scaffold?

## Raw condition

`B0` receives only:

- the exact question and fixed facts; and
- the exact `prompts/core.md` system instructions.

`B0` receives no official authority, rule summary, casebook, playbook,
specialist memo, stored draft, audit instructions, Workspace, research, search,
retrieval tools, or conversation history beyond the question.

## Frozen ladder controls

- `A`: exact existing one-pass Sol Light answer with official authority and
  matched rules.
- `S0`: exact existing Sol Light audit-only answer based on the same A draft,
  official authority, and matched rules.
- `P`: exact existing Sol Light playbook-associate-plus-audit answer.

Only `B0` is generated anew. Reusing A, S0, and P avoids changing the completed
experiment and makes the reference artifacts exact.

## Model roles

- Candidate: `chatgpt / gpt-5.6-sol / low`.
- Blinded judge: `chatgpt / gpt-5.6-sol / medium`.

## Comparisons

- `A-B0`: value of official authority and matched rules in the same one-call
  answer form.
- `S0-B0`: value of authority, rules, and the audit pass over raw.
- `P-B0`: value of the current playbook-assisted path over raw.

The label order is frozen and balanced within each contrast. The judge sees
neutral candidate labels. It receives the official authority, private issue
checks, and error guards as evaluator context. It is told that candidate
source access can differ and must score only the answer text.

## Scale and endpoints

- Four fresh B0 candidate calls.
- Twelve fresh paired judgments: three contrasts across four matters.
- Sixteen successful model calls in total.

The primary outputs are each paired aggregate and dimension delta. B0's mean
profile across its 12 blinded score occurrences is descriptive. It is not a
causal comparison.

## Integrity

- Freeze the protocol, scripts, prompts, matter definitions, reference-answer
  bytes, hashes, label order, and model roles before any call.
- Preserve every attempt and every nonempty answer.
- Retry only a genuine connection or provider-availability failure in a
  separately recorded attempt. Never replace a usable output.
- Manually review all four B0 answers and all 12 judgments.
- Do not alter the application or completed parent experiment.

