# Focused Specialists DeepSeek Max Protocol, Version 1

Status: authorized fallback; freeze required before model calls

## Purpose

Complete the requested DeepSeek max lane after OpenCode Go rejected the model
with a regional opt-in HTTP 403.

## Candidate setting

`deepseek / deepseek-v4-flash / max`

The official DeepSeek documentation lists `high` and `max` for both
`deepseek-v4-flash` and `deepseek-v4-pro`. This experiment sends
`reasoning_effort: max` and `thinking: {type: enabled}` directly to
`https://api.deepseek.com/chat/completions`.

References:

- `https://api-docs.deepseek.com/api/create-chat-completion`
- `https://api-docs.deepseek.com/guides/thinking_mode`

## Fixed design

- Same JR-01 through JR-04 matters.
- Same exact stored prior DeepSeek A drafts.
- Same authority, rules, playbook, casebook, prompts, and word limits.
- Same S0, S1, S2, P, and C paths.
- Same six within-run contrasts.
- Same Sol Medium judge.
- One direct new-versus-prior comparison for each condition and matter.

## Scale

- `16` specialist calls.
- `20` final-auditor calls.
- `24` within-run judgments.
- `20` direct new-versus-prior judgments.
- `80` calls total.

## Interpretation limit

The prior answers used NeuralWatt at default effort. The new answers use the
official DeepSeek provider at max. Provider and effort both change. The result
tests the requested higher-deliberation path, but it cannot assign any movement
to effort alone.

## Integrity and stop rules

Preserve every attempt. Do not replace usable output. Retry only genuine
connection or provider-availability failures under a separate record. Stop
after automated analysis and manual review. Do not change the application or
promote a condition.
