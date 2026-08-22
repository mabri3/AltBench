# Wave 1C v2: Combined Regulation B and FCRA VALL smoke — Origin

Status: **complete**

## Decision at stake

Decide whether the corrected bounded Regulation B, FCRA, and Regulation V
materials are ready for the later routing-only experiment.

## Discussion summary

The user authorized Wave 1C v1 on 2026-08-20, but its source gate failed before
any model call. The user then authorized a fresh three-family Wave 1B build and
this v2 run only if both validators and independent review passed. Wave 1B v5
now passes both validators and independent source-grounded review after focused
corrections. This version therefore tests answer quality rather than setup.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Wave 1C v1 | Correctly stopped at failed setup with zero calls. | Strong integrity evidence. | No answer-quality result. |
| Wave 1B v5 | Both validators pass; final independent review scores all eight categories 2/2. | Exact source and legal review. | Bounded to three families. |
| Earlier Regulation B VALL work | Verification and revision often improve source-grounded answers. | Repeated local experiments. | Different question set and sometimes different model. |

## Unresolved question

Can the full combined VALL treatment produce usable and legally strong answers
across all three issue families, or does the first failure occur in drafting,
verification, revision, or final transfer?
