# JIT v6/v17 answerable-rest model replication — Origin

Status: **complete before calls**

## Decision at stake

Determine whether the updated generic JIT prompts repair the prior transfer
losses across both candidate models and four previously tested matters. This
can support further replication or parking. It cannot set an application
default.

## Discussion summary

The prior v16 transfer experiment used the same stored Luna draft for Luna and
Gemini. Luna JIT averaged `92.763`; Gemini JIT averaged `88.138`. Both failed
the independent FCRA branch on the counteroffer matter. A later prompt-only
Luna loop changed only generic prompt rules. Map v6 and revision v17 reached
`97` legal accuracy on that matter. The user now authorized the direct
four-matter replication with both models, fresh run-level context, and maximum
safe parallel work.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Prior v16 transfer | Control `93.362`, isolated `93.287`, Luna JIT `92.763`, Gemini JIT `88.138`. | Verified four-matter run. | One sample per cell. |
| Counteroffer prompt loop | v6/v17 scored `96.950` aggregate and `97` accuracy. | Verified one-matter Luna probe. | No cross-matter or Gemini evidence. |

## Unresolved question

Do the updated prompts improve each model under a same-judge comparison without
causing new losses on the other three matters?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Judge only the new answers | It would make prompt deltas depend on separate historical judge calls. |
| Rerun controls and isolated-guide arms | Their immutable answers can be rescored in the same six-answer judgment without candidate calls. |
| Add more prompt rules | The user asked to test the current updated prompts first. |
