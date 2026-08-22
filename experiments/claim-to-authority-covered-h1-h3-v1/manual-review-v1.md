# Covered H1-H3 Claim-to-Authority Replication — Manual Review

Status: complete

## Conclusion

The result is usable evidence against integration. Full rule coverage removed
the H4 source-packet confound, but the two-call verifier still did not produce
a reliable general lift. It improved H1, was nearly neutral on H2, and harmed
H3.

## Review by question and model

| Model | H1 | H2 | H3 |
|---|---|---|---|
| Luna | Fixed the false completeness caveat, but still omitted the 30-day response period in the optional reasons-request procedure. | Correct but longer and less direct than S0. | Reopened the fixed signing-and-draw facts, changed a clear answer to “likely,” and added the incorrect statement that oral reasons must be provided if requested. |
| Gemini | Completed the reasons-request procedure. It still omitted the requested product-record control. | Correct and narrowly better. | Correct and effectively tied with S0. |
| DeepSeek | Added the missing federal-agency notice element, but its optional reasons-request procedure omitted contact details. | Preserved the control's over-narrow future trigger and completed-application notice statement. | Repaired the three named acceptance/use items, but added an unsupported statutory-damages statement and was less useful than S0. |

## Error categories

1. **Ledger coverage error.** A ledger did not always identify every required
   subpart. Luna H1 missed the 30-day reasons-response period. DeepSeek H2
   reproduced an incomplete future-trigger rule.
2. **Fixed-fact reopening.** Luna H3 treated the supplied signing and draw as
   unresolved. This converted a direct conclusion into a conditional answer.
3. **Ledger-to-answer transfer loss.** Gemini H1's ledger called for record
   controls, but its final answer omitted them.
4. **New unsupported material.** Luna H3 added an incorrect oral-reasons rule.
   DeepSeek H3 added statutory-damages language outside the supplied packet.
5. **Instruction compliance.** DeepSeek H1 used 586 words and DeepSeek H2 used
   520 words, above the 500-word limit.

No exact new material legal error repeated across two cells. The broader error
types did repeat, but the frozen no-repeat gate concerned the same incorrect
rule.

## Required-item transitions

- Four non-correct S0 items became correct.
- One correct S0 item became incorrect: Luna H3 issue 4.
- Net correct items increased from `61/69` to `64/69`.
- H1 improved from `18/24` to `21/24`.
- H2 stayed at `17/18`.
- H3 stayed at `26/27`, but the error moved from DeepSeek to Luna.

The unchanged H3 total is important. The mechanism repaired DeepSeek's fixed-
fact application but caused Luna to lose the same required item.

## Integrity notes

- DeepSeek H2 verifier attempt one had a read timeout. The one allowed retry
  returned a usable answer.
- The first nine Sol requests were rejected because the temporary output
  schema used unsupported `uniqueItems`. No judgment was produced. The schema
  was corrected, and all nine failed judgments were retried successfully.
- All candidate output was preserved, including answers over the word limit.
- No repository application code changed. No Opus call occurred.
