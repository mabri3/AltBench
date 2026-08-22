# Wave 1B v4: Question-first indexed legal aids — Run Log, Version 1

Status: **complete — failed result preserved**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20 | v4-build | 1 | Fresh public build | Completed with 7 selected clean sources, 26 authority units, 4 rules, 6 examples, 4 modules, and 3 packets. | No | `forward-run-v1/` | Yes: exceeded predeclared artifact-count and one-packet bounds. |
| 2026-08-20 | structural-validator | 1 | Public structural validation | Passed. | No | `forward-run-v1/validation/structural-validation.json` | No. |
| 2026-08-20 | authored-validator | 1 | Question-first authored-aid validation | Passed under the contemporaneous schema. Packet totals were PK1 3,387, PK2 3,866, and PK3 2,435. | No | Frozen validator output was not retained after the independent review record replaced the validation slot. | No. |
| 2026-08-20 | public-review | 1 | Independent source-grounded review | Failed for material omissions, false mortgage exclusion, routing mismatch, and the then-current complete-question size rule. | No | `forward-run-v1/validation/authored-aids-review.md` | No. |
| 2026-08-20 | requirement-correction | 1 | User corrected the context rule | A 4,000-word ceiling applies to each retrieval packet, not the repository or all material needed for one question. The legal and routing failures remain. | No | `results-v1.md`; Wave plan; skill contract | Yes: supersedes one frozen endpoint after the result. |
| 2026-08-20 | readiness-validator | 1 | Temporary replay with revised validator | Correctly rejected the preserved v4 plan because it lacks resolved branch facts and an empty path-changing-unknown list. | No | Temporary diagnostic; repository build was not changed. | Post-result diagnostic only. |

## Deviations from frozen protocol

The fresh build exceeded the frozen count and one-packet limits. Preserve that
as a failed primary hypothesis. After review, the user expressly superseded the
one-packet and complete-question size interpretation. This does not repair the
legal-content result. It changes the design rule for future builds only.
