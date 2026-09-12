# W1C Luna Partner-Prompt Replay — Protocol, Version 3

Status: **ready to freeze and run**

## Decision question

With the same three version 2 pairs, does the user's short Partner instruction
select the frozen lawyer-preferred answer?

## Contrast and endpoint

Version 3 preserves the exact version 2 questions, facts, authority, answer
bytes, A/B assignments, schema, provider, model, effort, and targets. Only the
system instruction changes to the exact text in `selector-prompt-v3.md`.

The primary endpoint is frozen-target matches. Report the version 3 choice in
each cell and its agreement with version 2. The screen passes only at `3/3`.

## Calls and failure policy

Run three `chatgpt / gpt-5.6-luna / medium` selector calls and no judge. A
schema-valid choice and non-empty reason is usable. Do not retry weak legal
work. Retry a technical, timeout, rate-limit, connection, or schema failure at
most twice. Preserve every attempt.

## Boundaries

Do not expose arm names, targets, scores, prior choices, judge findings,
private checks, or manual review. Do not change or supplement the user's exact
instruction. This is a three-old-matter prompt probe, not legal ground truth.

