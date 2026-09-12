# Wave 1C audit-addendum preservation hook — Manual Review, Version 1

Status: **complete**

## Review coverage

Reviewed all six control answers, five non-empty hook addenda, six audit
ledgers, six paired judgments, required-item transitions, guard transitions,
and every listed material error, omission, citation finding, and changed fact.

## Material findings

| Cell | Hook effect | Treatment-caused finding | Severity |
|---|---|---|---|
| Luna denial | `-10.200` | The stale ledger called already-present FCRA content and product controls missing. Items 3 and 7 changed from correct to partial. | Material reliability and clarity loss |
| Luna counteroffer | `-10.450` | The ledger called already-present Regulation V and FCRA content missing. It added no positive item transition. | Material clarity and actionability loss |
| Luna account | `-7.550` | The ledger identified the real permissible-purpose gap but did not resolve it, while calling other present content missing. | Material clarity loss; no repair |
| Gemini denial | `0.000` | The passed-audit hook returned the exact control bytes. | None |
| Gemini counteroffer | `-4.250` | The ledger did not add the missing specific-terms analysis or full Regulation V content. It contradicted the final answer's timing qualification and controls. | Material reliability loss; no repair |
| Gemini account | `-2.600` | The ledger repeated already-resolved corrections and did not repair permissible purpose or delivery controls. | Clarity loss; no repair |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 26 | Core Wave 1C results usually remained in the unchanged main answer. |
| partial → partial | 9 | Account permissible purpose and counteroffer content stayed incomplete. |
| not addressed → not addressed | 1 | Gemini counteroffer specific-terms exception remained absent. |
| correct → partial | 2 | Luna denial FCRA content and product controls became ambiguous because the addendum contradicted the main answer. |
| positive transition | 0 | None. |

All 24 critical guards remained passed. That does not rescue the treatment:
the hook caused no repair, created two required-item losses, and introduced
conflicting release instructions.

## Evaluator review

The judgments consistently tied the score losses to exact appended text.
There is no evidence that label position caused the result: control occupied
Candidate A in three cells and Candidate B in three cells, yet won every
non-identical pair. The identical Gemini denial pair tied as expected.

Exact-string comparison overcounts some newly worded material-error entries,
so the decision does not rely on raw error-list set differences. The manual
finding is narrower: the addenda made false claims about what the final answer
contained and did not repair any frozen required item.

## Root cause

The hook preserved the wrong state boundary. Each audit ledger reviewed the
pre-revision integrated answer. The later final revision had already repaired
some ledger items. Appending the earlier delta after that revision converted
resolved findings into new contradictions.

This is a stale-state and delivery failure. It is not evidence that all hooks
or structured preservation must fail.

## Manual gate

Fail. The exact hook caused five aggregate losses, zero positive item
transitions, and two correct-to-partial transitions. Park it.
