# Wave 1C v2: Combined Regulation B and FCRA VALL smoke — Manual Review, Version 1

Status: **complete**

## Review coverage

Reviewed all three source-free drafts, all three verifier ledgers, all three
final revisions, all three Sol judgments, the required-item and guard controls,
and the cited packet authority. No sampling was used. This is an experiment
audit, not outside-lawyer review.

## Material answer findings

| Cell | Final result | Material miss | Where the miss first appears | Source evidence | Severity |
|---|---|---|---|---|---|
| W1C-DENIAL | Correct main denial, timing, score-factor, and combined-document path | FCRA content omits that the CRA cannot give the creditor's specific reasons and omits disputes about completeness; final also drops the exact four-overdraft and 48% facts | Draft omits the FCRA details; verifier does not identify them. The exact reason values were in the draft but were weakened after verifier wording. | A5-A6; frozen Reg B comment 9(b)(2)-9 | Material omission; no guard breach |
| W1C-COUNTEROFFER | Correctly separates accepted Regulation B approval from additive FCRA adverse action and selects actual § 615(a) delivery before consummation | Omits the specific-terms exception analysis and full fallback § 1022.73 content; says the FCRA notice “satisfies” rather than invokes a Regulation V exception; invents that the unknown Reg B deadline is already due | Draft has major Reg B and timing errors. Verifier repairs those but never checks the specific-terms branch or full fallback content. Revision preserves those misses. | A15-A20; § 1002.9(a)(1)(i) | Material coverage and precision errors; guards pass |
| W1C-ACCOUNT | Correctly classifies the line decrease, 30-day Reg B deadline, FCRA trigger, no-APR Regulation V result, and combined notice | Omits permissible purpose, one FCRA disclaimer, explicit reason/factor separation, and the pre-access purpose control | Draft omits permissible purpose. Verifier receives A24-A26, R8, C16-C17, and P5 but never flags the omission. Revision preserves it. | A24-A26; A5; R8; P5 | Critical guard breach |

## Verifier-to-final transfer

| Matter | Repaired | Preserved | Lost | New error |
|---|---|---|---|---|
| W1C-DENIAL | Correct deadline distinction, reason/factor separation, combined format, delivery controls | Missing complete FCRA disclaimer and dispute right | Exact overdraft count and 48% DTI were weakened to generic labels | Unnecessary follow-up asks whether a notice was sent despite the fixed fact |
| W1C-COUNTEROFFER | Regulation B accepted-counteroffer result; additive FCRA trigger; pre-consummation Regulation V timing; actual-delivery exception | Missing specific-terms analysis, full fallback content, and complete CRA disclaimer | None material | “Already due” without an application date; “satisfies” instead of “invokes the exception” |
| W1C-ACCOUNT | Removed false substantive ECOA prohibition; corrected Reg V APR basis; corrected generic score range and combination support | Missing permissible purpose and complete CRA disclaimer | None material | Imprecise statement that Regulation B timing “governs” FCRA timing; minor typo |

The first common failure is verifier coverage. The exact rules were present in
the combined packet, but the verifier did not check every required branch. The
revision repaired findings that the verifier made. It usually preserved
material omissions that the verifier missed.

## Required items and guards

- Required items: 8 correct, 9 partial, 2 not addressed, total 19.
- Critical guards: 11 passed and 1 breached.
- The breached guard is W1C-ACCOUNT guard 2: do not omit the account-review
  permissible-purpose check.
- No candidate output was absent or excluded.

## Evaluator review

- Sol marked the denial answer `answer_usable=false` despite a nonempty,
  reviewable 499-word answer and a complete score. Under the frozen protocol,
  that answer is usable. This judge field is overridden for integrity only;
  no score or substantive finding changes.
- The counteroffer judge appropriately penalized missing exception and fallback
  analysis. Its statement that pre-consummation § 615(a) delivery was presented
  as the only theoretical route is stronger than necessary. The answer did
  select the safest product route, but its wording should still distinguish a
  notice exception from substantive notice equivalence.
- No unsupported evaluator-only legal rule was needed to score an item.

## Manual gate

**Pass for corpus integrity; fail for lawyer-ready answer reliability.** The
source package contains the missing law and passed independent review. The
observed omissions are selection and transfer failures, not a systematic
corpus defect. This permits the separately authorized sequence to consider a
routing-only test, but this VALL configuration is not ready for unsupervised
product use or promotion.
