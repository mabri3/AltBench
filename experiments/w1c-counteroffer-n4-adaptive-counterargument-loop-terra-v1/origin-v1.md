# W1C Counteroffer N4 Adaptive Counterargument Loop — Terra — Origin

Status: **complete; run authorized**

## Decision at stake

Test whether an adaptive, persistent plan-and-work loop improves legal branch
selection, and whether mandatory counterargument exhaustion adds value beyond
adaptive iteration alone. This is a one-question mechanism probe. It cannot
select an application default or establish legal truth.

## Discussion origin

The direct N4 baseline scored Luna Medium at 88.50 and Luna Max at 66.45.
Luna Medium reached the correct product result but omitted timing and an independent
FCRA branch. Luna Max covered more issues but misapplied that branch, required an
unnecessary section 615(a) notice, and advised a closing hold. The earlier VALL
Luna Max answer made the same error. The user observed that prior methods were
mostly one-shot or fixed one/two-pass prompts and requested a true loop in
which the model plans, chooses what to do next, and incrementally builds its
work. The user then required the loop to ask for counterarguments until it
finds no new material counterargument. The user authorized this matched Terra
Medium/Terra High replication, with the same iteration range and Sol Medium
review.

## Prior evidence and limits

| Evidence | Observation | Limit |
|---|---|---|
| Direct N4 baseline | Luna Medium 88.50; Luna Max 66.45 | One direct sample per effort |
| N4 VALL comparison | Luna Max 61.75 and same central FCRA error | Fixed verifier/revision path, not adaptive |
| Matched-budget pass history | A second fixed pass did not reliably improve quality | Different questions and mechanism |

## Alternatives not selected

- Another fixed verifier and revision would not test model-chosen next steps.
- Comparing only against the stored one-shot answers would confound adaptation
  with call count. Stored baselines remain contextual only.
- An unbounded loop would make termination and resource use non-auditable.
