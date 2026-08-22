# Wave 1A: Regulation B + FCRA source extraction fidelity — Source Coverage, Version 1

Status: **passed for the extraction unit; frozen**

This is an extraction test. The scored items are source units, not candidate
legal conclusions. The exact ordered strings are frozen in
`run_extraction_fidelity_v1.py` and are visible in the raw official sources.

| Source | Required unit types | Why it is included |
|---|---|---|
| 15 USC 1681b | heading; written-instructions route; credit-transaction route; § 1681b(f) | FCRA permissible-purpose branches. |
| 15 USC 1681m | heading; adverse-action notice; score disclosure; CRA identity | FCRA notice fields. |
| 12 CFR 1002.6 | heading; age rule and scoring exception | Regulation B evaluation rule and exception. |
| 12 CFR 1002.7 | heading; qualified-applicant rule; secured-credit signature exception | Regulation B spouse-signature rule and exception. |
| 12 CFR 1002.9 | heading; timing; ECOA notice; specific-reasons rule | Regulation B notice duties. |
| Appendix C to Part 1002 | appendix heading; FCRA disclosure form notes | Combined ECOA/FCRA form material. |
| CFPB Regulation B page | title; current-version indicator; routing labels | Navigation and current-version metadata. |

There are no candidate prompts, evaluator controls, held-out answers, or
private legal rules in this experiment. The candidate/evaluator separation
gate is therefore not applicable and passes by absence of model evaluation.
