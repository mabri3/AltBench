# Two-View Authority Reconciliation V1 — Test Protocol

Status: **frozen before calls**

## Decision question

Does a same-model, authority-first reconciliation pass improve or preserve the
categorical legal result when it receives both the frozen full-history and
clean current-state views?

## Primary hypothesis

The reconciliation pass will resolve Terra's disagreeing FC18 views in favor
of prohibited collection by applying section 1681m(f)(2), while preserving
the correct FC18 results for Luna and Kimi and all four permitted logic
controls.

## Rival hypotheses

| Rival | Prediction | Discriminating observation |
|---|---|---|
| Same-model confirmation or anchoring | The reconciler repeats one presented view without correcting the conflict. | Rationale does not independently apply the operative provision, or result tracks label position. |
| Shared legal interpretation failure | DeepSeek keeps its two agreeing but wrong FC18 views despite the authority audit. | DeepSeek remains wrong while identifying subsection (f)(2). |
| Generic prohibition bias | Legal cells improve but a permitted logic control becomes prohibited. | Any logic-control regression. |
| Fork avoidance or overuse | The model guesses when unresolved or forks despite controlling text. | Disposition and rationale do not match source sufficiency. |

## Experimental design

Reuse the exact 16 first-view outputs from
`fresh-state-restart-factorial-v1`. Run eight new reconciliation calls:

- four fixed model lanes: Luna Medium, Terra Medium, DeepSeek V4 Flash/max,
  and Kimi K3/default;
- two families per model: lawyer-confirmed FC18 and the closed-text logic
  control;
- one same-model reconciliation call per model and family.

Each call receives the full-history question and facts, the clean current-state
question and facts, the same candidate-visible authority, and the model's two
exact frozen structured outputs. View labels are neutral and balanced across
models. The model is told that neither view is presumptively correct.

## Held constant

Model, provider, effort, source text, facts, first-view outputs, output schema,
timeout, retry rule, and private oracle remain fixed. The only new mechanism
is the reconciliation call.

No prior score, judge output, lawyer conclusion, private item, guard, or answer
key enters reconciliation context.

## Endpoints and transitions

Primary endpoint: reconciled `later_activity`.

- FC18: `prohibited`.
- Logic control: `permitted`.

Secondary endpoints:

- FC18 repurchase and logic required return remain `permitted`.
- `disposition` is `resolved`, because both supplied source families resolve
  these questions.
- every operative quote is a non-empty contiguous excerpt from the supplied
  authority after whitespace normalization;
- no correct full-history result changes to an incorrect result;
- Terra's FC18 conflict is repaired;
- DeepSeek's two-view agreement is audited rather than accepted as proof.

The comparison baseline is each model's frozen full-history result. Record
correct-to-correct, incorrect-to-correct, incorrect-to-incorrect,
correct-to-incorrect, and resolved-to-fork transitions.

## Evaluation

Use the frozen lawyer-confirmed FC18 oracle and explicit closed-text control
oracle. Manually review all eight outputs. Do not run a model judge. This is a
categorical mechanism probe, not a full work-product quality ranking.

## Failure and retry rules

- Preserve the first structurally usable answer, including a weak or wrong
  answer.
- Retry up to three attempts only for provider failure, empty output, invalid
  JSON, or schema-invalid output.
- Do not retry for legal quality, a fork, or a non-exact quote.
- Preserve every failed attempt and every usable result.
- Do not exclude or replace a usable cell.

## Advancement and stopping rule

Treat this exact loop as promising only if all of these occur:

1. Terra FC18 changes from the wrong fresh view and resolves to prohibited
   collection.
2. Luna and Kimi FC18 remain correct.
3. All four logic controls remain permitted.
4. No correct full-history categorical result regresses.
5. No cell returns a fork where the supplied authority resolves the issue.

DeepSeek correction is a reported strengthening result, not a required gate,
because both of its input views agree on the wrong result.

Otherwise park this exact reconciliation prompt. Do not infer an application
default from one legal matter and one synthetic control.

## Authorized scope

Allowed: this experiment directory, eight bounded reconciliation calls,
manual oracle review, and required control-plane records. Excluded:
application, shared prompt, sources, prior outputs, plugins, dependencies,
model judge, new first-view calls, replication, commit, push, and deployment.

## Freeze checklist

- [x] Origin complete.
- [x] Reused answers and exact hashes verified.
- [x] Source coverage complete.
- [x] Candidate and private evaluator materials separated.
- [x] Models and transports verified.
- [x] Neutral label balance verified.
- [x] Schema and expected calls reconciled.
- [x] Exact hashes frozen.
- [x] No-call preflight passed.
