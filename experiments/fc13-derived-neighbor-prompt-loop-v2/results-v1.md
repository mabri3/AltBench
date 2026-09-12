# FC-13 Corrected Derived-Neighbor Prompt Loop — Results, Version 1

Status: **complete — corrected setup; adaptive pass; held-out fail**

## Decision

Experiment-local map prompt v17 is the observed adaptive leader. It passed all
four adaptive questions in iterations 23, 24, and 25 with identical prompt
hashes. Held-out transfer failed: FC13-N4 failed and FC13-N5 passed. Do not
promote the prompt or claim consistent transfer.

## Setup correction and integrity

Version 1 had a seed contradiction. The private control excluded both listed
address routes, while the facts excluded only the separately specified route.
Version 2 preserved version 1 and added the missing fact that support chat was
not an address provided by the furnisher and shown on the consumer report.
This correction remains `experimental_coverage_only` pending lawyer review.

Twenty-four adaptive iterations completed 288 logical calls. Iteration 13
failed preflight because it repeated the failed iteration-12 prompt; no model
call ran. The failed freeze and preflight remain preserved. Six held-out calls
then completed. All 294 logical calls ran on attempt 1.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Adaptive accuracy | Every adaptive question at least 95 | Iteration 25 minimum 98 | pass |
| Adaptive errors and guards | Zero material errors; all guards pass | Iterations 23-25 met both | pass |
| Stability | Three consecutive exact-prompt passes | Iterations 23, 24, 25 | pass |
| Held-out | Each held-out question meets the same answer gate once | N4 failed; N5 passed | fail |

## Adaptive leader scores

| Iteration | Minimum accuracy | Mean accuracy | Mean aggregate | Consecutive passes |
|---:|---:|---:|---:|---:|
| 23 | 96 | 98.00 | 97.688 | 1 |
| 24 | 97 | 98.50 | 98.075 | 2 |
| 25 | 98 | 98.50 | 98.175 | 3 |

Iteration 23 had one partial required item and no material error or guard
breach. Iterations 24 and 25 had all 33 adaptive required items correct.

## Held-out scores

| Question | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| FC13-N4 | 72 | 90 | 74 | 84 | 92 | 80.7 | fail |
| FC13-N5 | 99 | 100 | 98 | 99 | 95 | 98.65 | pass |

FC13-N4 had three material deadline errors, two incorrect required items, one
partial item, and guard FC13-N4-G2 breached. FC13-N5 had all eleven required
items correct and no material error or guard breach.

## Cause analysis

The held-out N4 failure was a legal-application and transfer failure, not
missing input. The complete packet supplied the incorporated deadline. The
map itself incorrectly measured the 30-day period from the furnisher's receipt
of agency notice. The final preserved that error and told counsel to calendar
from the wrong event. The correct start event is the consumer reporting
agency's receipt of the consumer dispute.

The adaptive success shows stable transfer within the four adaptive questions.
The N4 failure shows that the same prompt did not preserve the indirect-dispute
deadline on a held-out route. N5's pass is positive but does not cure that
failure.

## Resources

The run used 294 logical calls: 196 Luna map/revision calls and 98 Sol
judgments. Summed provider-reported call latency was 15,144,530 ms. Stored
manifests do not report tokens or monetary cost, so both remain missing.

## Limits and next step

This is an experimental process-transfer probe. The corrected seed and
generated questions are not lawyer-reviewed legal truth. The held-out failure
does not reopen adaptive training under the frozen rule. Any prompt change
based on FC13-N4 requires a new experiment version that relabels it as
training. Do not repeat iteration 13 or treat this result as promotion evidence.
