# Focused Specialists Higher-Deliberation Protocol, Version 1

Status: authorized; freeze required before model calls

## Question

Do higher-deliberation candidate settings materially improve the five-arm
specialist results, and do they change which specialist treatment is useful?

## Fixed inputs

- The four frozen JR-01 through JR-04 answerable-now matters.
- The exact repetition-two A draft previously used for each model and matter.
- The same official authority, matched rules, casebook, playbook, core prompt,
  specialist prompts, audit prompt, 250-word memo limit, and 500-word answer
  limit.
- The same isolated `chatgpt / gpt-5.6-sol / medium` judge.

The stored first draft remains fixed. Therefore, this experiment tests higher
deliberation in the specialist and final-auditor calls. It does not test a new
high-deliberation first draft.

## New candidate settings

| Lane | Prior setting | New setting | Interpretation limit |
|---|---|---|---|
| Luna | `chatgpt / gpt-5.6-luna / medium` | `chatgpt / gpt-5.6-luna / xhigh` | Clean effort change, apart from ordinary sample variation. |
| Gemini | `antigravity / gemini-3.7-flash-medium / medium` | `antigravity / gemini-3.6-flash-high / high` | Model version and effort both change. |
| DeepSeek | `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default` | `opencode-go / deepseek-v4-flash / max` | Provider path and effort both change. |

NeuralWatt's model metadata marks DeepSeek V4 Flash reasoning effort as
unsupported. The official API documentation says only models with
`capabilities.reasoning_effort: true` honor graded effort. Therefore, a
NeuralWatt `max` run would be false labeling. The requested max lane uses the
available OpenCode Go setting and is reported as a provider-confounded test.

## Conditions

| ID | Associate context | Final auditor context |
|---|---|---|
| S0 | None | Authority, rules, exact stored A draft |
| S1 | Question and matched rules | Same context plus decision memo |
| S2 | Independent decision and challenge associates, each with question and matched rules | Same context plus both memos |
| P | Question, matched rules, and playbook | Same context plus playbook-associate memo |
| C | Question, matched rules, and casebook | Same context plus casebook-associate memo |

Associates never receive the stored draft or official corpus. The final
auditor never receives the full playbook or casebook.

## Comparisons

Repeat the original paired comparisons:

1. `S1-S0`
2. `S2-S1`
3. `P-S1`
4. `C-S1`
5. `S2-S0`
6. `P-C`

Add one blinded direct comparison between the new and prior answer for every
model, matter, and condition. These 60 comparisons are the primary evidence
for overall higher-setting improvement. The repeated within-run contrasts show
whether specialist effects change at the higher setting.

## Scale

- `48` specialist calls.
- `60` final-auditor calls.
- `72` repeated within-run judgments.
- `60` direct new-versus-prior judgments.
- `240` calls total.

## Integrity rules

- Freeze every input, model selection, prior answer hash, execution order, and
  judge label mapping before calls.
- Preserve every nonempty output. Do not replace or retry usable output.
- Retry only a genuine connection or provider-availability failure under a
  separate append-only record, as the user directed.
- Do not pool the three lanes as if they were equally clean effort changes.
- Keep the judge blind to provider, model, effort, condition, and old/new
  identity.
- Report all calls, failures, word-limit violations, tokens, latency, cost when
  available, and answer length.
- Read all 48 memos and 60 final answers before the legal-behavior conclusion.

## Stop rule

After automated analysis and manual review are preserved, stop for user
review. Do not change the application or promote a specialist path.
