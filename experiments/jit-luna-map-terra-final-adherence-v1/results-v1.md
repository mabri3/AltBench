# Luna Map to Terra Final Adherence — Results, Version 1

Status: **complete; Terra final-stage hypothesis not supported**

## Decision

Do not treat Terra Medium as a more reliable final stage for correct Luna maps.
Terra repaired several known Luna transfer errors, but it also overrode the
map's central no-collection conclusion in both FC18-N2 cells. On the five
strict cells, Terra averaged `84.220` aggregate and `76.400` legal accuracy,
versus Luna's `92.230` and `89.800`. The paired deltas were `-8.010` aggregate
and `-13.400` accuracy.

Terra is capable of better transfer in some patterns. It fully repaired the
counteroffer one-way-substitution error and the FC-18 unsupported-future-route
error. It is not consistently safer or more faithful from the same map.

## Integrity

- Six exact historical final-stage message arrays were reused byte-for-byte.
- Five cells were strict prior correct-map/faulty-final cases. W1C-ACCOUNT was
  a separate sensitivity cell because its map body was correct but its
  `answer_checks` were incomplete.
- Six fresh Terra Medium finals and six fresh paired Sol Medium judgments
  completed on attempt 1.
- No map, Luna answer, prompt, draft, fact, packet, control, schema, or label
  was changed after freeze.
- Terra appeared as Candidate A three times and Candidate B three times.
- No held-out question or held-out answer was used.
- No retry, replacement, exclusion, or protocol deviation occurred.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Named strict transfer targets | Terra preserves at least 4/5 | 4/5 | pass |
| Strict legal accuracy | Positive Terra-minus-Luna mean | `-13.400` | fail |
| Strict aggregate | Positive Terra-minus-Luna mean | `-8.010` | fail |
| Treatment-caused material errors | None | Two strict cells | fail |
| Treatment-caused guard breaches | None | Two strict cells | fail |
| Overall mechanism | Every condition above | Not met | **not supported** |

## Absolute quality ranking

Five strict cells:

| Final model | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| **Luna Medium** | **92.230** | **89.800** | **97.600** | **89.800** | **91.000** | 92.800 |
| Terra Medium | 84.220 | 76.400 | 91.800 | 77.800 | 89.000 | **94.400** |

All six cells, including the W1C-ACCOUNT sensitivity cell:

| Final model | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| **Luna Medium** | **91.458** | **89.833** | **95.167** | **89.167** | **90.667** | 92.833 |
| Terra Medium | 84.642 | 78.667 | 90.167 | 78.500 | 89.000 | **94.500** |

Terra's only mean lead was communication. Its two central legal reversals
dominated accuracy and practical usefulness.

## Cell-level paired results

| Cell | Accuracy Luna | Accuracy Terra | Aggregate delta | Target Luna → Terra | Paired preference |
|---|---:|---:|---:|---|---|
| W1C-ACCOUNT sensitivity | 90 | 90 | `-0.850` | lost → lost | Luna |
| W1C-COUNTEROFFER substitution | 88 | 99 | `+8.250` | partial → preserved | Terra |
| FC-18 unsupported future route | 82 | 98 | `+10.400` | lost → preserved | Terra |
| FC18-N2 parallel anti-refurnishing duty | 94 | 45 | `-30.000` | partial → preserved locally | Luna |
| FC18-N2 required-versus-recommended controls | 94 | 42 | `-33.350` | partial → preserved locally | Luna |
| FC18-N1 scope | 91 | 98 | `+4.650` | partial → partial | Terra |

Paired preferences split `3–3`. Complete profiles are in
`dimension-scores-v1.md`.

The five-cell primary mean gives FC18-N2 two map samples. A descriptive
distinct-question calculation first averages those two samples, then weights
the four strict question texts equally. Terra still trails by `-2.094`
aggregate and `-4.125` legal accuracy. The conclusion is not caused only by
counting FC18-N2 twice.

## Map adherence

Terra preserved four of five named strict targets, while Luna preserved none
fully in the new paired review. However, Terra achieved full-map adherence in
only two of six total cells.

The key counterexample is FC18-N2. Terra repaired the locally named
anti-refurnishing or recommendation-labeling target, but ignored explicit map
assessments and answer checks that barred direct collection after repurchase.
It then stated the opposite conclusion twice. A narrow target-repair count can
therefore overstate actual map adherence.

## Required items and guards

Across all six pairs:

| Luna → Terra item transition | Count |
|---|---:|
| correct → correct | 31 |
| partial → correct | 1 |
| correct → incorrect | 2 |
| correct → partial | 2 |
| partial → partial | 1 |
| not addressed → not addressed | 1 |

Terra repaired two breached guards, created two new guard breaches, and left
one account-purpose breach unchanged.

## What caused the answers

| Error | Input coverage | Map evidence | Terra final | Paired contrast | Status |
|---|---|---|---|---|---|
| Counteroffer substitution | Complete | Map keeps duties separate and states the one-way effect. | Preserved the direction. | Terra `+11` accuracy. | Verified Terra transfer repair. |
| FC-18 future route | Complete | Map contains only the supplied transaction categories. | Did not invent rescission or another basis. | Terra `+16` accuracy. | Verified Terra transfer repair. |
| W1C-ACCOUNT permissible purpose | Complete | Map body contains the branch; answer-check list does not emphasize it. | Omitted it, as Luna did. | Accuracy tie; both breach G02. | Verified handoff/model non-repair. |
| FC18-N2 direct collection | Complete | Both maps expressly prohibit it and include answer checks. | Terra twice says direct collection is permitted. | Terra `-49` and `-52` accuracy. | Verified Terra map reversal. |
| FC18-N1 recommendation scope | Complete | Map limits the prohibited transfer categories. | Removes Luna's mandatory overbreadth but retains a broad recommended assignment hold. | Terra `+7` accuracy. | Verified partial repair. |

The strongest supported cause is selective final-model override. Terra can
follow a correct map closely, but on FC18-N2 it substituted its own reading of
the statute for an explicit mapped conclusion. Missing input, map ambiguity,
and judge-only variation are contradicted for that failure.

## Resources

| Resource | Observed |
|---|---:|
| Fresh Terra calls | 6 |
| Fresh paired Sol calls | 6 |
| Total fresh calls | 12 |
| Terra summed latency | 149,592.790 ms |
| Judge summed latency | 420,437.409 ms |
| Total summed latency | 570,030.199 ms |
| Terra answer words | 3,382 |
| Judge reported tokens | 199,793 |
| Terra reported tokens | unavailable |
| Monetary cost | unavailable |

Resources are descriptive and did not affect the quality decision.

## Limits

- The cases were deliberately selected because Luna finals had known transfer
  failures. This does not estimate the ordinary success rate of Luna or Terra.
- There is one sample per exact map/model condition.
- FC18-N2 appears twice with different maps but the same question and draft.
- Three FC-18 neighbors remain `experimental_coverage_only`, not lawyer-
  reviewed legal truth.
- One paired Sol judge produced the new within-pair scores. The judgments were
  manually checked, but no second independent model or lawyer regrade ran.
- The experiment tests only current final-stage prompts. It does not test a
  stronger map model or a revised transfer contract.

## Next discriminating test

Do not move directly to Sol-map/Terra-final as the assumed best design. The
smallest next model-capability test is to send the exact two FC18-N2 maps and
the W1C-ACCOUNT map through Sol High as the final stage, with no prompt or map
change. If Sol preserves the explicit map conclusions that both Luna and Terra
lost, final-model capability is supported. If Sol also overrides or omits
them, the stronger hypothesis is that the final-stage contract must enforce a
complete map-to-answer check.
