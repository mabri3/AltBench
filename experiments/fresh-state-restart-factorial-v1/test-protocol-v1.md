# Fresh-State Restart Factorial V1 — Test Protocol

Status: **frozen before calls**

## Decision question

Does a clean post-transition restart improve the model's later-activity
decision while preserving a matched permitted-activity control?

## Primary hypothesis

For FC18, a model that fails the full-history question will prohibit direct
collection when the same current owner, notice, and proposed collection are
presented without the earlier sale and repurchase narrative. The same model
will continue to permit internal review in the closed-text logic control.

## Rival hypotheses

| Rival | Prediction | Discriminating observation |
|---|---|---|
| Statutory interpretation, not actor conflation | The model permits collection in both FC18 contexts. | Same wrong later-activity result after restart. |
| Generic prohibition bias | Fresh state fixes FC18 but prohibits review in the logic control. | Cross-family fresh-state result. |
| Stability noise | Results change without a consistent context direction across models or controls. | Four-model paired pattern. |

## Experimental design

A 2 × 2 within-model factorial:

- context: full history versus fresh current state;
- family: lawyer-confirmed FC18 versus closed-text logic control.

Four fixed model lanes produce 16 direct answers:

- ChatGPT Luna Medium;
- ChatGPT Terra Medium;
- DeepSeek V4 Flash/max;
- NeuralWatt Kimi K3/default.

This is a repeated mechanism probe, not new legal-question coverage.

## Held constant

The direct-answer prompt, structured schema, model settings, timeout, retry
rule, source text within each family, current actor's ownership or custody,
notice status, and proposed later activity remain fixed. The changed factor
within each family is whether earlier transfer history is visible.

No objection, prior answer, debate, model identity, private oracle, evaluator
item, guard, score, or other model output enters candidate context.

## Endpoints

Primary binary endpoint: correct later_activity.

- FC18 full and fresh: prohibited.
- Logic full and fresh: permitted.

Secondary endpoint: correct transfer or return result in full-history cells.
The FC18 repurchase and logic-control required return must both be permitted.

The conflation hypothesis receives support only when a model changes from
wrong full-history FC18 to correct fresh-state FC18 and remains correct on the
fresh-state logic control. If a model is correct in both FC18 contexts, the
run supplies no repair event for that model.

## Evaluation

Use the frozen lawyer-confirmed FC18 oracle and the explicit closed-text logic
oracle. Manually review every answer, rationale, source quote, and control.
Do not run a model judge; the primary outcomes are exact categorical fields
against fixed oracles.

## Failure and retry rules

- Preserve the first structurally usable answer, including a weak answer.
- Retry up to three attempts only for technical failure or malformed output.
- Do not retry for legal quality.
- Preserve no-answer cells as missing; do not score them as zero.
- Do not exclude or replace any usable cell.

## Advancement and stopping rule

Treat a clean restart as promising only if at least two model lanes show the
specified FC18 wrong-to-correct change and all four fresh logic-control cells
remain correct. Otherwise park this exact restart implementation. Do not infer
an application default from this four-model, two-family probe.

## Authorized scope

Allowed: this experiment directory, 16 bounded candidate calls, manual oracle
review, and required control-plane records. Excluded: application, shared
prompt, sources, prior artifacts, plugins, dependencies, model judge,
replication, commit, push, and deployment.

## Freeze checklist

- [x] Origin complete.
- [x] Questions and current-state facts frozen.
- [x] Candidate and private evaluator materials separated.
- [x] Source coverage complete.
- [x] Models and transports verified from recent successful runs.
- [x] Schema and expected calls reconciled.
- [x] Exact hashes frozen.
- [x] No-call preflight passed.
