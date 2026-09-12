# Gemini 3.7 Flash Selector Historical Top-Pair Replay V1 — Results

Status: **complete**

## Decision

Gemini 3.7 Flash Medium selected the stored higher historical Sol Medium
aggregate in **36/56** cells (64.3%). This is the same count as Luna Medium.
Gemini selected a different answer in 18 cells, but its nine gains exactly
offset its nine losses against Luna.

The frozen 45/56 historical-score-recovery screen is not met. This does not
show that Gemini or Luna gave a legally wrong answer. It measures agreement
with an old five-dimension Sol Medium score, not legal truth or the separate
question whether review tightens the low-end score range.

## Integrity

- 56/56 Gemini selector calls completed on attempt 1.
- There were no provider errors, retries, replacements, new candidate answers,
  or new judge calls.
- The exact upstream source schedule and answer hashes passed preflight.
- Candidate A was the historical winner in 28 cells and Candidate B in 28.

## Historical-score selection result

| Selector | Higher-score selections | Rate | Selected historical-score mean | Mean loss from pair best |
|---|---:|---:|---:|---:|
| Luna Medium | 36/56 | 64.3% | 95.698 | 0.492 |
| Gemini 3.7 Flash Medium | 36/56 | 64.3% | 95.769 | 0.421 |

Gemini's selected historical-score mean was 0.071 points higher than Luna's,
but this came from different choices, not more recovered winners. The run is
too small and uses a historical target, so it does not support a quality leader
claim between the two reviewers.

## Result by source benchmark

| Historical benchmark | Gemini selections | Rate | Mean historical-score loss |
|---|---:|---:|---:|
| Answerable-now verifier-aids transfer | 6/9 | 66.7% | 0.217 |
| Oracle five-arm consistency | 5/8 | 62.5% | 0.719 |
| Oracle packet candidate repeat | 13/20 | 65.0% | 0.315 |
| Oracle VRP replication | 7/10 | 70.0% | 0.550 |
| Oracle VRP stability replication | 5/9 | 55.6% | 0.456 |

The VRP stability replication did not establish a stable packet winner. It is
preserved here only because it was pre-included in the upstream historical
schedule. It must not be used alone to claim the selector performed poorly.

## Comparison with Luna

| Relationship | Cells |
|---|---:|
| Same selected answer | 38 |
| Different selected answer | 18 |
| Both matched historical target | 27 |
| Luna only matched | 9 |
| Gemini only matched | 9 |
| Both missed historical target | 11 |

## Limits and next test

This is a retrospective Regulation B selection replay. It does not compare the
review process against original answer generation, use a new blind judge, or
measure the minimum, lower-tail score, or score range of the reviewed outputs.
The next test for the user's downside-control hypothesis must predefine that
distributional endpoint and compare the review process with the original
methods on the same fresh matters.
