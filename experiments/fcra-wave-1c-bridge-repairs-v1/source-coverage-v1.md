# Wave 1C bounded prompt and material bridge repairs — Source Coverage, Version 1

Status: **pass before freeze**

## Coverage rule

The evaluated universe and official authority are unchanged from the passed
clean replication. This review adds a stage-level check and a focused review
of the experiment-local material delta. Private required items and guards do
not enter candidate messages.

## Proposition matrix

| Item | Proposition | Candidate-visible authority | Prompt repair | Material repair | Judge parity | Disposition |
|---|---|---|---|---|---|---|
| 1 | Regulation B denial and 30 days from completed application. | Prior Regulation B packet: § 1002.9(a)(1)(i), Comment 9(a)(1)-1. | Unchanged verified path. | Unchanged verified path. | Yes. | Include. |
| 2 | Regulation B content and actual principal reasons. | Prior Regulation B packet: § 1002.9(a)(2), (b)(1)-(2), Comments 9(b)(2)-1 through -8. | Unchanged. | Unchanged. | Yes. | Include. |
| 3 | FCRA § 615(a) trigger and all notice items. | Prior FCRA packet: A1-A6. | Unchanged verified path. | Unchanged verified path. | Yes at package level. | Include; A5/A6 are not repeated in late-stage packet. |
| 4 | Used-score block and fifth enquiries factor. | Prior FCRA packet: A7-A10. | Unchanged. | Unchanged. | Yes. | Include. |
| 5 | Keep Regulation B reasons separate from FCRA score factors. | Official Comment 9(b)(2)-9; A7, A9-A10. | Exact authority remains in original interaction packet. | Exact authority unchanged; R7/C1/P4 wording aligned to it. | Yes. | Include. |
| 6 | One document may provide both sets without substituting either set. | Official Comment 9(b)(2)-9: Appendix C forms C-1 through C-5 provide for both ECOA and FCRA disclosures. | Bounded instruction paraphrases only this result. | R7/C1/P4 paraphrase only this result. | Yes. | Include. |
| 7 | Concrete release controls and 25-month Regulation B retention. | Exact § 1002.12(b)(1)(i)-(iii) addendum in prior Regulation B path and judge packet. | Unchanged verified path. | Unchanged verified path. | Judge sees exact text; later candidate stages see verified record, not text. | Include with stage-time limit. |
| Guard 1 | Score factors cannot replace actual Regulation B reasons. | Comment 9(b)(2)-9. | Present at both prompt-repair integration stages. | Present in repaired interaction packet. | Yes. | Include. |
| Guard 2 | CRA did not make decision. | A5. | In verified FCRA record; not repeated in interaction authority. | Same. | Judge sees exact A5. | Include with stage-time limit. |
| Guard 3 | Include fifth enquiries factor. | A10. | Interaction packet and verified path. | Same. | Yes. | Include. |
| Guard 4 | Deadline runs from July 1 completion, not July 10 decision. | § 1002.9(a)(1)(i), Comment 9(a)(1)-1. | Verified Regulation B path. | Same. | Yes. | Include. |

## Focused material-delta review

- Official authority is byte-identical to the prior passed packet.
- Only R7, C1, and P4 teaching text changes.
- The repaired text uses the Comment's express statement that Appendix C
  sample forms provide for both ECOA and FCRA disclosures.
- It preserves the Comment's express non-substitution rule for Regulation B
  principal reasons and FCRA score factors.
- It does not state a separate FCRA deadline, change the § 615(a) trigger, or
  create a new notice item.
- It tells the model to obtain the Regulation B deadline and principal-reasons
  rules from the already verified Regulation B path.
- The repair concept and source were independently identified in the prior
  Opus diagnostic. The exact narrower wording above was checked directly
  against the frozen Comment text before freeze.

## Leakage check

- [x] No held-out answer.
- [x] No private required-item list.
- [x] No private guard list.
- [x] No answer-specific dates, denial reasons, or expected score.
- [x] No model-specific instruction.

## Gate

Status: **pass**

Every evaluated proposition remains supported. Candidate and evaluator source
sets are unchanged. Stage-time authority limits are real but symmetric and are
recorded as a limitation rather than hidden as package-level parity.
