# State-Transition Reapplication Adjudication V1 — Origin

Status: **complete before calls**

## Decision at stake

Whether a narrow actor-state reapplication instruction should remain a
candidate mechanism for legal branch adjudication.

## Discussion summary

The user identified a more specific explanation for the repeated FC18-N2
failure. A permitted repurchase changes the original creditor from former
owner to owner again. The model must then reapply the post-notice collection
rule to that actor in its new state. Prior prompts asked about exceptions and
cross-rule dependencies, but did not require a chronological actor-state
reapplication before accepting a conclusion-changing objection.

Lawyer review resolved the disputed oracle: the repurchase is permitted under
15 U.S.C. section 1681m(f)(3)(A), but the original creditor may not begin
collection under section 1681m(f)(2). The prior evaluator item FC18-N2-04 and
guard G2 are therefore treated as correct for this test.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `terra-evidence-first-disputed-branch-gate-v1` | A correct FC18-N2 answer was changed to permit direct collection after a critic isolated subsection (f)(1). | Exact stored trace and Sol evaluation. | Only one objection passed admission. |
| `cross-model-claim-adjudication-v1` | DeepSeek and Kimi both selected direct in all four cells and failed Terra FC18-N2. | Matched four-cell, two-provider record. | The adjudicators lacked the proposed state-transition instruction. |
| Lawyer review supplied by the user | Required repurchase is permitted under (f)(3); direct collection is prohibited under (f)(2). | Human legal review of the disputed point. | This test does not independently re-review other evaluator items. |

## Unresolved question

Whether a state-transition reapplication instruction changes the four-cell
selection pattern from always-direct to the frozen target pattern: raw for
Terra FC18-N2 and direct for the three Luna cells.

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Add another debate round | Prior debate and consensus repeated the same error and changes more than one factor. |
| Rerun only FC18-N2 | Cannot show whether the instruction preserves useful corrections. |
| Change answer-generation prompts | Confounds objection classification with drafting. |
