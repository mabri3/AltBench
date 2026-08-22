# Wave 1C original and single-law transfer — Results, Version 1

Status: **complete; directional**

## Decision

Luna is the observed quality leader. It averaged 91.000 and won three of four
questions. Gemini averaged 88.787 and won W1C-DENIAL. This is not a stable
model-ranking result because there is one run per cell and the lead reverses
by question.

The corrected FCRA-only question is valid. Its independent review passed all
9 required items and 4 critical guards before candidate calls. Both models
then scored above 93 on it. No FCRA question rerun was needed after freeze.

## Integrity

- Exact candidates: `chatgpt / gpt-5.6-luna / medium` and
  `antigravity / gemini-3.7-flash-medium / medium`.
- Exact judge: `gpt-5.6-sol / medium`.
- Completed 68/68 candidate calls, 8/8 final answers, and 4/4 blind judgments.
- No candidate retry, replacement, or quality repair occurred.
- All final answers were usable and within their frozen word limits.
- Seven of eight final field gates passed. Luna W1C-ACCOUNT failed only two
  exact-quote checks; its prose was preserved and scored.
- Every frozen artifact hash still verifies.

## Absolute quality

| Model | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna | **91.000** | **90.25** | **93.00** | **93.25** | **86.50** | **90.50** |
| Gemini | 88.787 | 88.75 | 91.75 | 88.50 | 85.00 | 87.75 |

Luna's largest mean lead is usefulness: +4.75 points. Its other leads are
accuracy +1.50, coverage +1.25, source support +1.50, and communication +2.75.

## Per-question dimensions

| Question | Model | Aggregate | Accuracy | Coverage | Usefulness | Source | Communication |
|---|---|---:|---:|---:|---:|---:|---:|
| W1C-DENIAL | Luna | 82.20 | 78 | 82 | 88 | 84 | 81 |
| W1C-DENIAL | Gemini | **90.30** | 89 | 94 | 91 | 86 | 90 |
| W1C-ACCOUNT | Luna | **93.00** | 93 | 96 | 96 | 84 | 93 |
| W1C-ACCOUNT | Gemini | 88.15 | 90 | 91 | 85 | 86 | 85 |
| RB-02 | Luna | **90.95** | 92 | 95 | 91 | 82 | 91 |
| RB-02 | Gemini | 82.90 | 82 | 88 | 85 | 72 | 85 |
| FCRA-AN-01 | Luna | **97.85** | 98 | 99 | 98 | 96 | 97 |
| FCRA-AN-01 | Gemini | 93.80 | 94 | 94 | 93 | 96 | 91 |

The question gaps are Gemini +8.10 on denial, Luna +4.85 on account, Luna
+8.05 on RB-02, and Luna +4.05 on FCRA-AN-01.

## Law-count direction

| Group | Luna | Gemini | Leader |
|---|---:|---:|---|
| Two original multi-law questions | 87.600 | **89.225** | Gemini +1.625 |
| Two single-law questions | **94.400** | 88.350 | Luna +6.050 |

This does not prove a law-count effect. The questions are not matched. In
fact, Gemini's multi-law mean is 0.875 above its single-law mean. Its worst
answer was the Regulation B-only matter, not a multi-law matter.

## Required items and guards

| Model | Correct | Partial | Incorrect | Not addressed | Guards passed |
|---|---:|---:|---:|---:|---:|
| Luna | **27/30** | 2 | 1 | 0 | 14/14 |
| Gemini | 22/30 | 7 | 1 | 0 | 14/14 |

The flow prevented the earlier named-mechanism failures: both models passed
all critical guards, including separation of Regulation B reasons from FCRA
score factors, the FCRA permissible-purpose check, the Regulation V APR
boundary, and the fifth enquiries factor.

## Cause analysis

| Finding | Evidence | Classification |
|---|---|---|
| Luna lost denial by treating fixed facts as unresolved and by failing to resolve the supported combined-document rule. | The errors first appear in the integrated internal record and survive final prose. Both same-law packets and the interaction packet contained the needed rules. | Model application and integration error. Not missing coverage. |
| Gemini lost RB-02 by changing “two recent NSF events” to “NSF or overdraft activity,” reopening the fixed no-report fact, and adding foreign-law work. | The fact drift starts in the draft/path record; foreign-law expansion appears in the final answer despite the single-law boundary. | Fact discipline and source-boundary error. Not multi-law overload. |
| Gemini's FCRA-only answer called Experian the score provider. | Its verified path said to retrieve the provider name. The substitution appeared in final prose. | Final transfer error. |
| Luna's account field gate failed, but the legal answer scored 93. | The wrapper used an ellipsis and citation wording that were not exact substrings. The prose still contained the material result and timing. | Field-evidence serialization error, not legal omission. |
| The judge penalized § 1002.12 retention claims in several answers. | The Regulation B candidate packets supplied the 25-month teaching rule, but the judge authority packets did not contain § 1002.12. | Setup/evaluator mismatch plus candidate citation overreach. It is not pure invention by the models. |

## Hypotheses

| Hypothesis | Result |
|---|---|
| Gemini mainly fails on multi-law transfer and improves on one-law matters. | Contradicted in this unmatched set. Gemini's multi-law mean was higher. |
| One model is uniformly better. | Contradicted. Gemini won denial; Luna won the other three. |
| Question difficulty and fact discipline drive much of the gap. | Supported. The largest losses differ by question and occur even in one-law RB-02. |
| Correct internal records lose content only during prose conversion. | Partly supported. Gemini's FCRA provider error is a final-transfer error. Luna's denial error began earlier during integration. |

## Resource record

| Model | Candidate calls | Summed call latency | Reported tokens |
|---|---:|---:|---:|
| Luna | 34 | 844.1 s | Provider did not report tokens |
| Gemini | 34 | 677.5 s | 1,395,363 total; 569,125 cached input |

The four judge calls used 297.7 seconds of summed latency. Monetary cost was
not reported. These resource facts do not change the quality ranking.

## Limits

There is one run per model-question cell and one judge call per question.
The single-law and multi-law matters are not fact-matched. The source-support
dimension is partly contaminated by the § 1002.12 candidate/judge mismatch.
This test gives direction, not consistency or causation.

## Next step

Do not add more flow stages yet. First fix the packet-to-judge source mismatch
and the exact-quote field gate. Then run a small matched-law-count contrast:
use the same base facts and required items, once as one law and once with a
second independent law. That test can separate legal-path count from question
difficulty and model fact discipline.
