# W1C Oracle Source Graph V3 — Results

Status: **complete terminal record; no three-question hypothesis conclusion**

## Decision

No overall legal-quality conclusion exists for the three-question experiment.
Only COUNTEROFFER reached an all-supported graph and completed a matched
judgment. DENIAL stopped after supported-item mutation and an increased defect
set. ACCOUNT reached the four-version maximum without an all-supported audit.

## Integrity

The three V2 authority packets and source-selection audit were verified. All
model attempts were preserved in unique directories. DENIAL and ACCOUNT had no
answer calls. COUNTEROFFER completed two intermediate calls, two Luna finals,
and one blind judge. Timeout and stream-disconnect attempts were retained.

## Terminal graph states

| Question | Terminal graph | Result | Answer calls |
|---|---:|---|---:|
| DENIAL | v3 | stopped: supported item changed; defect set increased | 0 |
| COUNTEROFFER | v4 | passed: 36 nodes and 33 edges all supported | 5 |
| ACCOUNT | v4 | stopped: revise findings remained at maximum | 0 |

## Matched COUNTEROFFER judgment

| Arm | Accuracy | Coverage | Usefulness | Source support | Communication | Aggregate |
|---|---:|---:|---:|---:|---:|---:|
| Treatment | 26.5/30 | 21.5/25 | 18.5/20 | 13.5/15 | 8.5/10 | 88.5 |
| Control | 27/30 | 23/25 | 19/20 | 14/15 | 9/10 | 92.0 |

Control was preferred. Both guard sets passed and neither answer had a
material error. Treatment had minor completeness and uncertainty issues.

## Resources and limits

The passing pair used five answer/judge calls plus graph calls. Exact per-call
latency and provider metrics are in the run-v3 attempt status files. The
sample is one question, one model configuration, and one judge. Runtime and
cost are not quality weights.

## What went wrong

The frozen runner terminated on a preservation-check implementation defect
after the DENIAL audit. The remaining graph lifecycle was completed with a
no-protocol-change continuation using the same frozen inputs and contracts.
This execution deviation is recorded in the run log. It does not create a
legal-quality result for stopped questions.

## Next step

Do not promote the graph mechanism. If testing continues, first repair the
runner preservation bookkeeping in a new version, then narrow the graph
contract findings before another answer comparison.
