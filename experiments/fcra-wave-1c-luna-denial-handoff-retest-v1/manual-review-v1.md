# Wave 1C Luna denial handoff retest — Manual Review, Version 1

Status: **complete**

## Decision

The mechanism probe passes. The new Luna answer closes the combined-document
handoff, does not reopen the fixed score-contribution or principal-reason
facts, and has no new candidate-caused material error. The blind judge prefers
it to both comparison answers.

This one run gives direction only. It does not support an application default
or a general claim about Luna stability.

## Answer-level review

| Check | Finding |
|---|---|
| Regulation B classification and timing | Correct. It uses July 1 and states July 31. |
| Principal reasons | Correct. It uses the two fixed reasons. |
| FCRA section 615(a) content | Substantively complete. It includes the conditional nationwide toll-free number. |
| Score content | Correct. It includes score data and enquiries as the fifth factor. |
| Separation | Correct. It does not substitute score factors for denial reasons. |
| Combined document | Correctly resolved through Comment 9(b)(2)-9 and Appendix C. |
| Release controls | Useful, but it should state report-contribution evidence more directly. |
| Critical guards | 4 of 4 passed. |

The answer still asks counsel to confirm the decision-component
classification. That is a real implementation fact because the fixed facts do
not state whether the creditor used a scoring, judgmental, or combined credit
evaluation system. It does not reopen the fixed fact that the two named reasons
were the actual principal reasons.

## Stage trace

| Stage | Relevant result |
|---|---|
| Source-free draft | Correctly proposed one combined notice and kept the two reason sets separate. |
| Regulation B verification | Preserved the fixed reasons. It left the cross-law document issue for the interaction path. |
| FCRA verification | Correctly fixed report contribution, section 615(a) content, and the fifth enquiries factor. |
| Integration | Marked the combined-document handoff resolved. |
| Integration verification | Preserved the resolution and deleted the false combined-document uncertainty. |
| Final accounting | Produced 314 words, passed all six exact-quote fields, and did not restore the false uncertainties. |

This trace supports the proposed cause. The prior flow did not fail because
Luna lacked the rule. It failed because the handoff remained open and later
steps preserved that false uncertainty. The explicit closure instruction fixed
that transfer.

## Blind-judge review

The valid Sol Medium judgment ranked the answers:

1. Retest: `93.800`
2. Earlier repaired answer: `90.800`
3. Current failed answer: `83.200`

The new answer improved every dimension versus the current answer. It improved
required item 3 from partial to correct and item 6 from incorrect to correct.
Required item 7 declined from correct to partial because the new release
controls did not expressly say to store proof that report information
contributed to the decision.

The judge called the answer's § 1002.12 retention statement an unsupplied-law
error. That is an evaluator alignment defect. Section 1002.12 retention content
was in the candidate's Regulation B packet, but not in the judge's official-
authority packet. Preserve the judge's score as frozen. Do not classify this as
model invention.

## Process review

- All nine candidate calls completed on attempt 1.
- The final field gate passed.
- No candidate quality retry occurred.
- Judge attempt 1 failed before scoring because `uniqueItems` was not accepted
  in the output schema.
- Judge attempt 2 removed only that unsupported keyword. It used the identical
  prompt and blind mapping.
- The frozen protocol said eight candidate calls. The unchanged established
  stage list actually contains nine. This is a count error, not a treatment
  change.

## Limits

This is one Luna answer on one denial question and one Sol judgment. The
three-way same-call score reduces some judge-call noise, but it does not measure
candidate or judge variance. The source-alignment defect remains. Do not infer
transfer to account action, counteroffers, Gemini, or other questions.
