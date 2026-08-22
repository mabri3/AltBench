# Wave 1C isolated question guide clean rerun — Manual Review, Version 1

Status: **complete; consistent-leader gate failed**

## Review coverage

The reviewer read all five clean packets, five guides, five drafts, ten
verifier records, ten finals, five blind Sol judgments, all required items,
all guards, and every changed-item explanation. There was no sampling.

## Context integrity

- Every logical candidate call used a new client and a new two-message input.
- No prior candidate output was reused.
- No stored candidate message contained a foreign question ID.
- No draft, verifier, or final contained a frozen foreign-fact signature.
- The `FCRA-AN-01` packet changed only its first-line ID. Its operative legal
  text remained byte-identical to the source.

## Material findings

| Question | Isolated-guide result | Verifier-to-final trace | Manual conclusion |
|---|---|---|---|
| W1C-DENIAL | `+0.300`; all seven items correct and all four guards passed in both arms. | The isolated verifier kept fixed causation and reasons; the final preserved them. | Clean, small guide gain. |
| W1C-COUNTEROFFER | `+3.500`; independent FCRA item improved from partial to correct; all guards passed. | The isolated verifier made § 1681a(k)(1)(B)(iv) definite; the final preserved it. No foreign denial facts appeared. | Clean, material branch repair. |
| W1C-ACCOUNT | `-1.100`; permissible purpose improved from partial to correct and the combined notice became correctly written. | The verifier and final both state “do not rely on § 1681b(a)(3)(F)(ii).” | The guide itself contains an unsupported categorical exclusion. Both § 1681b(a)(3)(A) and the supplied (F)(ii) text can address account review. This is a treatment-caused material error. |
| RB-02 | `-0.850`; no material legal error and both guards passed. | The isolated verifier/final made the continuing completed-application notice duty less direct. | Non-material single-law loss. |
| FCRA-AN-01 | `-4.850`; no material legal error and all four guards passed. | The isolated verifier emphasized counsel review and omitted an express permissible-purpose access record; the final imposed a counsel hold and kept those omissions. | Material usefulness and coverage loss, but no foreign context. One sample cannot separate neutral-prompt effect from ordinary generation variation. |

## Required-item transitions

| Transition | Count | Examples |
|---|---:|---|
| correct → correct | 28 | All denial items and most notice content. |
| partial → correct | 2 | Counteroffer independent FCRA branch; account § 1681b(a)(3)(A) branch. |
| partial → partial | 3 | Remaining operational or notice-detail gaps. |
| correct → partial | 3 | RB-02 continuing-duty clarity; FCRA timing control and access record. |

Both arms passed all `18/18` critical guards. Control had 31 correct and 5
partial required items. Isolated had 30 correct and 6 partial items.

## Evaluator review

The Sol judgments are consistent with the supplied authority and visible
answers. Manual review agrees that the account guide's “not (F)(ii)” direction
is unsupported. The control's unexplained dual permissible-purpose citation is
imprecise, but it does not justify the isolated arm's categorical exclusion.
Manual review also agrees that the FCRA isolated answer should not hold an
already-missed notice only for counsel confirmation after required values are
verified.

## Manual gate

**Fail.** Isolation fixed the foreign-fact contamination and improved the
combined-law mean, but the exact guide is not a consistent quality leader. It
contains a treatment-caused account legal error and loses three required-item
states across the single-law safety cells.
