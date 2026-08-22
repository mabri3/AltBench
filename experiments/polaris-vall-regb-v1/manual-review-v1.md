# Polaris VALL Regulation B Comparison — Manual Review, Version 1

Status: **complete**

## Review coverage

I reviewed all 246 paired-judge material findings, all 160 Raw-to-VALL required-
item transitions, and all 20 critical guards. I read the complete or targeted
stored outputs and exact authority for the main error cells RB-06, RB-08,
RB-10, RB-12, and RB-22. I also read the RB-10 verifier ledger and final
revision to locate where its critical error entered the flow.

## Main findings

| Cell or group | Finding | Treatment effect | Severity |
|---|---|---|---|
| 19/20 matters | VALL had the higher paired aggregate. | Positive | High benefit |
| RB-07 | 40.55 to 94.10. VALL repaired the protected-income rules. | Positive | High benefit |
| RB-12 | 31.50 to 78.15 despite no usable verifier ledger. | Positive but still below 80 | High residual risk |
| RB-06, RB-08 | VALL repaired central supplied rules but remained at 65.85 and 73.65. | Positive but incomplete | High residual risk |
| RB-10 | 55.90 to 62.90. The verifier itself created the same categorical age-scoring error, and revision preserved it. | No guard repair | Critical |
| RB-22 | 85.60 to 84.60. VALL overstated absent spouse-inquiry facts and had weaker traceability. | Small negative | Low |
| All matters | Stale-index warnings, opaque citations, irrelevant wiki links, and excess law remained common. | Mostly unchanged | Medium |

## Required-item transitions

| Raw → VALL | Count |
|---|---:|
| correct → correct | 77 |
| partial → correct | 41 |
| not addressed → correct | 11 |
| incorrect → correct | 6 |
| incorrect → partial | 1 |
| partial → partial | 18 |
| not addressed → partial | 2 |
| not addressed → not addressed | 3 |
| incorrect → incorrect | 1 |

No item moved from correct to partial, incorrect, or not addressed. The one
VALL score loss therefore came from calibration, fact handling, and source
presentation, not a negative required-item transition.

## Critical guards and root cause

VALL breached only RB-10. Raw already had the same breach, so the packet did
not cause a new guard failure. It failed to repair the old one.

The RB-10 packet contained the correct permission: a qualifying statistical
scorecard may use age predictively, including different treatment among
nonelderly groups, while elderly applicants get the required favorable floor.
The Polaris verifier nevertheless said no supplied rule permits disfavoring
any age group. It also wrongly conditioned the age-62 bonus on scorecard
qualification. The final revision copied both errors. This is a verified model
application error, not missing authority and not revision-only loss.

## Evaluator review

No material judge error changed the ranking or guard result. The paired Raw
mean differs from the earlier single-arm Raw mean because these were new judge
calls. Do not average the two judge samples. The causal contrast uses only the
within-call paired scores.

## Execution and analysis correction

All 20 final revisions and 20 paired judgments completed. Three verifier cells
had no usable ledger after both timeout attempts: RB-12, RB-15, and RB-19.
The frozen protocol permits the final revision to continue with the complete
packet and an unavailable-ledger marker. The frozen analyzer incorrectly
classified this permitted degraded path as incomplete. The recorded integrity
correction changes status only; it changes no score, item state, finding,
contrast, or resource fact.

## Manual gate

VALL is the observed and consistent quality leader under the frozen relative
rule: it won 19/20 matters, caused no negative required-item transition, caused
no new critical breach, and had no repeated treatment-caused material loss.

VALL is not yet a reliable working legal system. Four VALL matters scored below
80, and RB-10 still contains a critical legal error.

