# JIT prompt-change account rerun — Manual Review, Version 1

Status: **complete; map improved, final still fails**

## Review coverage

The reviewer read the full 15-branch map, final answer, exact source packet,
seven map items, six map guards, and four prior answer guards. No Sol judgment
or comparator answer was generated or reviewed for a new score.

## Map findings

| Item | Finding | Result |
|---|---|---|
| Regulation B classification, exclusions, and timing | Complete. | Pass |
| Written content, actual reasons, and separate score factors | Complete. | Pass |
| FCRA permissible purpose | The map created a separate issue, used A24 and A25 for account review, used A26 as a conditional continued-terms path, connected A2, and preserved uncertainty about the exact review purpose. | Pass |
| FCRA § 615(a) | Complete, including A6's 60-day free-report period. | Pass |
| Regulation V | Correct APR-increase condition and separate A20 exception. | Pass |
| Combined notice | Complete and kept Regulation B reasons separate from FCRA factors. | Pass |
| Answer checks and controls | The checks covered notice, reasons, score data, combination, and prompt delivery. They did not require preservation of permissible purpose and did not clearly require complete purpose, record, and delivery controls. | **Partial / fail** |

All six map guards passed. The map was non-empty version 2 JSON and passed all
supplied-reference checks.

## Map-to-final transfer

The final preserved Regulation B, § 615(a), the 60-day right, Regulation V,
combined-notice treatment, reason separation, and strong record and delivery
controls. It omitted the map's complete permissible-purpose analysis and did
not add a report-access purpose control.

This omission breaches prior answer guard 2. The final contains no material
unsupported rule, invented fact, or source-boundary breach.

## Cause

The primary failure is map-to-final transfer. Unlike version 2, the map
selected and correctly applied the missing branch. The final lost it. A
supporting cause is the map's own `answer_checks` list: it did not tell the
revision to preserve permissible purpose even though the issue appeared in the
map body.

The changed prompt and the observed selection improvement are associated in
this one rerun. One stochastic sample does not prove that the wording change
caused the improvement or that it is stable.

## Gate

Fail. Six of seven map items passed fully and all six map guards passed, but
the final breached one of four answer guards by omitting permissible purpose.
