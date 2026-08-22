# JIT v6/v17 answerable-rest model replication — Manual Review, Version 1

Status: **complete**

## Review result

I reviewed all eight new maps, eight new finals, four judgments, exact packets,
required items, guards, and matched old answers. The updated prompts are not a
consistent two-model improvement. Updated Luna improved denial and
counteroffer, but lost quality on both single-law matters. Updated Gemini
improved denial and RB-02, but materially regressed on counteroffer and
FCRA-only.

## Map-to-final trace

| Matter | Luna map and final | Gemini map and final | Cause class |
|---|---|---|---|
| W1C-DENIAL | The map found both laws, July 31, actual reasons, separate score factors, fifth enquiries, and the combined-form rule. The final preserved them. | The map found the same core branches. The final changed guidance that more than four reasons is usually unhelpful into an “up to four” cap and gave thinner release controls. | Luna: successful transfer. Gemini: unsupported final content. |
| W1C-COUNTEROFFER | The map definitively applied the independent FCRA branch and standard Regulation V rule. The map and final also reopened § 1022.74(e) as a new possible program despite fixed facts. | The map quoted § 1681a(k)(1)(B)(iv), but did not apply it. The final expressly said no § 615(a) notice was required. | Luna: target repair plus over-broad exception path. Gemini: map legal-application failure preserved in final. |
| RB-02 | The map correctly found the no-bureau result and actual reasons, but reopened scoring, judgmental, combined-system, and automatic-denial classifications. The final made the fixed reasons conditional on scoring. | The map and final stayed focused. The final changed no score ordered or used to no score calculated. | Luna: unnecessary map branches transferred. Gemini: minor factual overstatement. |
| FCRA-AN-01 | The map and final covered all main legal duties. The record list did not expressly preserve the access event and purpose evidence. | The map omitted permissible purpose and assumed Experian was the score provider. The final preserved both defects and called records a statutory § 1681m(a) duty. | Luna: small operational omission. Gemini: map omission and invented fact, plus unsupported final duty. |

## Required items and guards

| Arm | Correct | Partial | Incorrect | Not addressed | Guards passed | Guards breached |
|---|---:|---:|---:|---:|---:|---:|
| Updated Luna | 27 | 3 | 0 | 0 | 14 | 0 |
| Updated Gemini | 22 | 6 | 1 | 1 | 13 | 1 |
| Previous Luna, rescored | 28 | 1 | 1 | 0 | 13 | 1 |
| Previous Gemini, rescored | 22 | 7 | 1 | 0 | 13 | 1 |
| Prior control | 24 | 6 | 0 | 0 | 14 | 0 |
| Prior isolated guide | 27 | 3 | 0 | 0 | 14 | 0 |

## Evaluator review

The four judgments match the supplied authority on the decisive outcomes. Sol
correctly separated Regulation B from the broader FCRA counteroffer branch,
treated “considered or scored” as alternatives on RB-02, and rejected the
assumed score provider and unsupported record duty on FCRA-only.

Some deductions are strict but not ranking-changing. Examples are small
delivery-form wording and “no score was calculated.” New and old answers were
in the same judgment, so these points do not invalidate the primary paired
prompt contrasts.

## Causal conclusions and gate

- Verified: map v6 repaired Luna's counteroffer FCRA selection, and v17
  transferred it to the final.
- Verified: Gemini's counteroffer map saw the independent branch but failed to
  apply it. The final then rejected the required notice.
- Supported: the branch rules help Luna more than Gemini. Gemini still merged
  the later independent branch into the first framework.
- Verified: the prompts can add unnecessary branches. Luna reopened fixed
  classifications on RB-02 and a currently excluded § 1022.74(e) program.
- Unknown: stability. There is one sample per model and matter.

Manual gate: **fail**. The updated lanes have model-specific and matter-specific
material harm.
