# Wave 1C Gemini denial handoff safety test — Manual Review, Version 1

Status: **complete**

## Decision

The strict safety gate fails. The closure treatment scored `94.350` versus
`95.700` for the exact stored Gemini answer in the same blind judgment.

The effect is small and not a critical legal failure. Both answers covered all
seven required items and passed all four critical guards. The closure bundle
should still not become a shared Gemini default because it added no target
repair and produced lower accuracy, usefulness, and source support.

## Review coverage

Review covered both full final answers, all nine fresh Gemini intermediate
answers, the final field gate, the blind Sol judgment, the exact question and
facts, all three candidate packets, the judge authority packet, and the
§ 1002.12 evaluator supplement.

## Dimension result

| Dimension | Stored control | Closure treatment | Change |
|---|---:|---:|---:|
| Legal accuracy | 92 | 90 | -2 |
| Material issue coverage | 99 | 99 | 0 |
| Practical usefulness | 98 | 96 | -2 |
| Source support | 95 | 92 | -3 |
| Communication | 95 | 96 | +1 |
| Weighted aggregate | 95.700 | 94.350 | -1.350 |

## Item and guard review

All seven items remained correct. All four guards passed in both answers.
There was no treatment-caused item loss, missing branch, changed fixed fact, or
guard breach.

Both answers kept the actual Regulation B reasons separate from the score
factors, included enquiries fifth, used July 1 for the July 31 deadline, and
correctly allowed one complete and clear document.

## Material and source findings

Both answers preserve the same timing error. The stored answer says FCRA
disclosures are “governed by” July 31. The treatment says July 31 “harmonizes
with the FCRA timing standard.” The supplied FCRA text gives no numeric timing
standard. Sending the combined notice by July 31 is a sound operational
instruction, but Regulation B does not become an FCRA timing rule.

The treatment also adds more unsupported peripheral content:

- it says appraisal disclosure rules do not apply without supplied appraisal
  authority;
- it tells counsel to review E-SIGN compliance without supplied E-SIGN law;
  and
- it cites § 1002.9(a)(2)(i) for the statement of action taken, although that
  subparagraph is the specific-reasons option.

The judge classified these as source and citation defects, not new material
legal errors. The treatment's § 1002.12 retention statement is supported by
the evaluator supplement and is not a defect.

## Mechanism trace

The treatment did exactly what it was designed to do: it kept fixed facts
closed and marked the combined-document handoff resolved. But Gemini's stored
control already did both. The treatment therefore repaired nothing on this
matter.

The E-SIGN issue appeared in the fresh source-free draft. The Regulation B
path repeated it. Integration verification did not remove it, and final prose
kept it. The final structural gate then used the E-SIGN/state-law sentence as
the exact quote for `source_boundary`. This confirms that the current gate
checks field presence, not whether the field is legally source-bound.

The paired decline is verified. One run cannot prove that the closure wording,
rather than ordinary Gemini variation, caused the peripheral additions.

## Evaluator review

The judge used the aligned § 1002.12 supplement correctly and no longer
penalized the retention rule. The exact stored control moved from historical
`90.300` to `95.700`. That shows meaningful judge-call and evaluator-package
variation. The same-call paired result is therefore the primary evidence.

The judge's seven-correct result is reasonable. The question asks for the
actual principal reasons, and both answers give them directly. Full detail for
the optional request-for-reasons route is not material when the recommended
answer uses direct reasons.

## Integrity

- Nine of nine candidate calls completed on attempt 1.
- Gemini double-wrapped all nine outputs. Full answer text was preserved.
- The final answer was 617 words and passed the six-field structural gate.
- One blind Sol judgment completed on attempt 1.
- No quality or technical retry occurred.
- Candidate packets were unchanged. No protocol deviation occurred.

## Manual gate

Fail under the frozen no-lower-aggregate rule. Do not use this two-rule bundle
as a shared Gemini default based on this result. The answer remains legally
strong and did not suffer a critical error.
