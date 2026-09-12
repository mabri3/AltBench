# Luna JIT with supplied full Regulation B and Regulation V texts — Results, Version 1

Status: **failed setup; no hypothesis result**

## Decision

Do not run or score version 1. The two supplied files do not contain all law
required by the four-question evaluator. This result says nothing about
whether the complete regulations are too large for Luna or require reduction.

## Integrity

- Candidate calls: 0 of 8 planned.
- Judge calls: 0 of 4 planned.
- Retries, replacements, and exclusions: 0.
- The failure occurred during the required no-call source-coverage gate.
- Candidate and evaluator content remained separate.

## Gate result

| Gate | Required | Observed | Result |
|---|---|---|---|
| Regulation B coverage | Operative text for all Regulation B items | Present | Pass |
| Regulation V coverage | Operative text for all Regulation V items | Present | Pass |
| FCRA coverage | Operative §§ 1681a, 1681b, 1681g, and 1681m | Cross-references only; operative text absent | Fail |
| Candidate/evaluator alignment | No evaluator-only legal rules | FCRA rules would be evaluator-only | Fail |

## Why this matters

A low FCRA score in this setup could be caused by missing law rather than by
the 804,500-character context. It would therefore be unsafe to conclude that
the regulations need reduction. Running only RB-02 would test one regulation
and one question, not the requested four-question path.

## Smallest valid repair

Keep the two supplied files unchanged and add complete candidate-visible FCRA
statutory text covering §§ 1681a, 1681b, 1681g, and 1681m. Then create a new
frozen version with the same four questions, v24/v19 prompts, Luna Medium,
one run per question, parallel waves, and the same judge instrument. That run
would test whether the full uncut legal texts are usable without source
reduction.
