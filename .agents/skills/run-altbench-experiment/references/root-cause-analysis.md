# Root-cause analysis for AltBench experiments

## Contents

1. Evidence ladder
2. Failure taxonomy
3. Required analysis tables
4. Next-test selection

## Evidence ladder

For every material error or surprising gain, inspect these layers in order.

1. **Input availability** — Was the controlling fact and exact legal rule in
   candidate-visible context? Were definitions, exceptions, and cross-
   references present?
2. **Selection** — Did the model cite, quote, retrieve, or otherwise identify
   the controlling item?
3. **Application** — Did it connect the rule to the fixed facts correctly and
   preserve unresolved branches?
4. **Transfer** — If an intermediate memo or ledger was correct, did the final
   answer preserve it?
5. **Delivery** — Did a wrapper, schema, parser, length limit, or retry policy
   change what the user saw?
6. **Measurement** — Did the checklist and judge classify the answer correctly
   using only the allowed authority?
7. **Counterfactual** — In the matched arm, model, matter, and draft, did the
   changed factor alter the error?
8. **Replication** — Does the pattern repeat across materially distinct
   matters, models, or independent reviewers?

Do not skip directly from an error to an attention, capability, or prompt
hypothesis.

## Failure taxonomy

Use one primary category and any needed secondary categories.

| Category | Testable meaning |
|---|---|
| Setup invalidity | The experiment does not isolate the named factor. |
| Missing input | Candidate context lacks a fact or rule needed for the scored item. |
| Selection failure | The item is present, but the model does not identify it. |
| Application failure | The model identifies the rule but applies or combines it wrongly. |
| Branch loss | The model closes an unresolved condition or omits a parallel path. |
| Transfer failure | Intermediate work is correct, but the final answer loses or reverses it. |
| New-content failure | Revision introduces unsupported law, facts, or advice. |
| Delivery failure | Usable legal work is hidden or damaged by schema or wrapper behavior. |
| Evaluation failure | A check, judge, source boundary, or answer key is wrong or incomplete. |
| Stability failure | A treatment works only in isolated cells or changes sign by model or matter. |

## Required analysis tables

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|

Use `verified`, `supported`, `plausible`, `contradicted`, or `unknown` in the
status column.

### Item transition table

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | | |
| incorrect → correct | | |
| missing → correct | | |
| incorrect → incorrect | | |
| missing → missing | | |
| correct → incorrect | | |
| correct → missing | | |

Correct-to-incorrect and correct-to-missing transitions are treatment-caused
losses. Review each one manually.

### Hypothesis disposition table

| Hypothesis | Prediction | Evidence for | Evidence against | Discriminating observation | Status |
|---|---|---|---|---|---|

Include the original hypothesis and the strongest credible rivals. A cause is
not supported merely because it can explain the result.

## Next-test selection

Rank unresolved causes by:

- number and severity of affected legal items;
- recurrence across distinct matters or lanes;
- evidence strength;
- product importance;
- cost of a discriminating test;
- risk of overfitting to the benchmark.

Choose the smallest test that changes one mechanism at the point of failure.
Examples:

- missing input → repair and verify source coverage, then rerun a new version;
- selection failure → compare bounded selection with full context;
- application failure → compare an explicit claim-to-authority check with an
  equal-budget generic revision;
- transfer failure → test an enforced correction handoff, not more source text;
- evaluation failure → regrade frozen outputs with a corrected blind instrument;
- stability failure → replicate on distinct questions before product work.

State the finding that would support the hypothesis and the finding that would
falsify it.

