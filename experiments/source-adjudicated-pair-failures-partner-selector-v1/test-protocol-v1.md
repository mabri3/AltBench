# Source-Adjudicated Pair Failures Partner Selector — Protocol

Status: **ready to freeze and run**

## Decision question

How consistently does Luna Medium with the exact short Partner instruction
select the source-adjudicated preferred answer across the known distinct
two-option failure corpus?

## Corpus and endpoint

The primary unit is one exact answer pair. Include seven deduplicated pairs
across six issue identities. Freeze the original question, facts, candidate-
visible authority, and answer bytes. Use balanced neutral labels.

The primary endpoint is target matches out of seven. Report accuracy by source
family and issue, all misses, and label counts. The screen requires at least
`6/7`, no lawyer-confirmed miss, and no label selected in more than `5/7`.

## Model, prompt, and failure policy

Use `chatgpt / gpt-5.6-luna / medium`. The complete system instruction is the
exact sentence in `selector-prompt-v1.md`. Run seven selector calls and no
judge. Retry only technical, connection, timeout, rate-limit, empty, or schema-
invalid output, at most twice. Never retry weak legal work.

Do not expose targets, prior selections, scores, arm names, required items,
guards, references, reviews, or conclusions.

## Limits

This is a selected failure corpus. It estimates recovery on known hard pairs,
not general legal accuracy. Most targets are source-adjudicated model records,
not lawyer-reviewed legal truth.
