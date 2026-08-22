# Gemini 3.7 Flash High Correction Protocol, Version 1

Status: authorized; freeze required before model calls

## Question

How does the intended `gemini-3.7-flash-high / high` configuration perform in
the frozen five-arm experiment?

## Fixed inputs

- The four frozen JR-01 through JR-04 answerable-now matters.
- The exact stored Gemini repetition-two A drafts.
- The same authority, matched rules, casebook, playbook, core prompt,
  specialist prompts, audit prompt, 250-word memo limit, and 500-word final
  limit.
- The same isolated `chatgpt / gpt-5.6-sol / medium` judge.

## Conditions and contrasts

Run S0, S1, S2, P, and C exactly as frozen. Repeat the six original within-run
contrasts. Add one blinded comparison for every matter and condition against
the prior `gemini-3.7-flash-medium / medium` answer, and one against the
mistaken `gemini-3.6-flash-high / high` answer.

## Scale

- 16 specialist calls.
- 20 final-auditor calls.
- 24 within-run judgments.
- 20 direct high-versus-medium judgments.
- 20 direct 3.7-high-versus-3.6-high judgments.
- 100 calls total.

## Integrity rules

- Preserve the mistaken 3.6 run. Do not overwrite or relabel it.
- Freeze every input and prior-answer hash before calls.
- Preserve every nonempty output. Retry only a genuine connection or
  provider-availability failure in a separate append-only record.
- Keep the judge blind to model, effort, condition, and answer identity.
- Read all 16 memos and 20 final answers before the behavioral conclusion.

## Stop rule

After analysis and manual review, stop for user review. Do not change the
application or promote an arm.
