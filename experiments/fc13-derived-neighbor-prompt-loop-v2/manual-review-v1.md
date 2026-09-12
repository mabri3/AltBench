# FC-13 Corrected Derived-Neighbor Prompt Loop — Manual Review, Version 1

Status: **complete**

## Review coverage

Reviewed the experiment summaries, all reported score and error records, the
iteration 13 failed preflight, the three adaptive leader analyses, both
held-out final answers and judgments, the FC13-N4 map, and source coverage.
No held-out artifact was sampled out.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| Version 1 setup | seed | Chat did not use any qualifying address route | Frozen facts excluded only one route while the private control excluded two | Address-route authority | n/a | setup-invalid |
| Iteration 13 | preflight | A failed prompt may repeat only after a passing iteration | Frozen iteration repeated the failed iteration-12 prompt | Frozen runner rule | n/a | setup failure; no call |
| Held-out FC13-N4 | map v17 | Furnisher finishes before the CRA's incorporated deadline measured from CRA receipt of the consumer dispute | Map and final measured 30 days from furnisher receipt of CRA notice | Complete indirect-dispute packet | no adaptive counterfactual | material |
| Held-out FC13-N5 | map v17 | Business-address fallback triggers duties | No material error or omission | Complete direct-dispute packet | no | pass |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | dominant in leader stability runs | Iterations 24 and 25 had all 33 adaptive required items correct. |
| incorrect → correct | observed | Earlier address, timing, and branch-role errors were absent in iterations 23-25. |
| missing → correct | observed | The prompt series restored required direct-dispute details across passing batches. |
| incorrect → incorrect | observed before leader | Several early iterations repeated timing and address-role errors. |
| missing → missing | not quantified | No claim made. |
| correct → incorrect | observed before leader | Passing batches before iteration 23 were not stable. |
| correct → missing | held-out only | FC13-N4 left deadline items incorrect or partial despite correct adaptive timing answers. |

## Evaluator review

No stored evidence shows a judge or private-control error. The FC13-N4
deadline finding matches the supplied text: the incorporated period begins
when the consumer reporting agency receives the consumer dispute, not when the
furnisher later receives agency notice.

## Manual gate

Adaptive gate passed in iterations 23-25. Held-out gate failed because FC13-N4
had three material errors and breached guard FC13-N4-G2.
