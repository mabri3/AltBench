# Wave 1C Luna denial handoff retest — Results, Version 1

Status: **complete**

## Decision

The retest worked. The new Luna answer scored `93.800`. It beat the exact
current failed answer by `10.600` points in the same blind Sol judgment.

The mechanism probe passes. The explicit fixed-fact and interaction-closure
rules fixed the diagnosed failure without a new legal stage or new source.
This is one-run direction. Do not promote it as a general default yet.

## Absolute quality ranking

| Answer | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| New retest | **93.8** | **94** | **95** | 93 | **91** | **96** |
| Earlier repaired answer | 90.8 | 89 | 91 | **94** | 89 | 92 |
| Current failed answer | 83.2 | 80 | 86 | 84 | 86 | 80 |

The earlier scores of `82.200` and `93.500` came from different judge calls.
The table above is the primary comparison because one judge scored all three
answers together and independently.

## What got better

| Dimension | Retest minus current |
|---|---:|
| Legal accuracy | **+14** |
| Material issue coverage | **+9** |
| Practical usefulness | **+9** |
| Source support | **+5** |
| Communication | **+16** |
| Weighted aggregate | **+10.6** |

The largest gain was communication. The answer became 314 words instead of
494 words and removed false uncertainty. Accuracy also rose sharply because it
gave a direct, supported combined-document answer.

## Required items and guards

- Required item 3 improved from partial to correct. The retest includes the
  conditional nationwide toll-free number.
- Required item 6 improved from incorrect to correct. The retest applies
  Comment 9(b)(2)-9 and allows one complete, clear document.
- Required item 7 declined from correct to partial. The controls should say
  more directly to store proof that report information contributed to the
  denial.
- All three answers passed all four critical guards.

## Cause finding

The result supports the mechanical diagnosis.

The current failed answer had the needed law. It lost quality because a legal
path marked fixed facts and the combined-document issue as unresolved. Later
steps were told to preserve unresolved items. The false uncertainty became
sticky.

The retest made fixed facts immutable and told integration to close the
combined-document handoff using the authority already in the interaction
packet. Integration did so. Verification and final prose kept the correction.

This evidence weakens the theory that the low score was normal Luna quality.
It also shows that the interaction rule does not need to be copied into every
law packet if the integration handoff is explicit and verified.

## Important scoring caveat

Sol penalized the retest for citing the Regulation B retention rule in
§ 1002.12 because the judge packet omitted that section. The candidate packet
did contain the retention rule. This is evaluator misalignment, not a model-
invented rule. The frozen `93.800` score remains unchanged.

## Integrity and resources

| Measure | Result |
|---|---:|
| Luna candidate calls | 9 of 9 completed |
| Candidate retries | 0 |
| Usable final answers | 1 |
| Final words | 314 |
| Candidate latency | 240.140 seconds |
| Completed Sol judgments | 1 |
| Judge latency | 83.298 seconds |
| Critical guards | 4 of 4 passed |

The frozen protocol miscounted the unchanged stage list as eight calls. It has
nine. The first judge request also failed before scoring because the API
rejected one schema keyword. The permitted technical retry removed only that
keyword and kept the prompt and blind mapping unchanged.

## Next step

Keep the closure rule as the leading configuration hypothesis. Before any
promotion, fix the judge-source alignment and run a small repeat across the
denial question and at least one other cross-law question. Do not add another
analysis stage. The failure was transfer closure, not missing analysis depth.
