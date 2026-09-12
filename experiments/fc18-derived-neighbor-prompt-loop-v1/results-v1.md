# FC-18 Derived-Neighbor Prompt Loop — Results, Version 1

Status: **complete — adaptive pass; held-out fail**

## Decision

The experiment-local map prompt v5 is the observed adaptive leader. It passed
all four adaptive questions in iterations 7, 8, and 9 with the exact same
prompt hash. The held-out set did not fully transfer: FC18-N4 passed, but
FC18-N5 failed. Do not promote the prompt or claim consistent transfer.

## Integrity

All 108 adaptive logical calls and six held-out logical calls completed on
attempt 1. There was no model retry, missing answer, or schema failure. One
local iteration-4 setup command failed before preflight and before any model
call; the unchanged planned freeze then passed and ran once.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Adaptive accuracy | Every adaptive question at least 95 | Iteration 9 minimum 98 | pass |
| Adaptive errors and guards | Zero material errors; all guards pass | Iterations 7-9 met both | pass |
| Stability | Three consecutive exact-prompt passes | Iterations 7, 8, 9 | pass |
| Held-out | Each held-out question meets the same answer gate once | N4 passed; N5 failed | fail |

## Adaptive leader scores

| Iteration | Minimum accuracy | Mean accuracy | Mean aggregate | Consecutive passes |
|---:|---:|---:|---:|---:|
| 7 | 98 | 98.50 | 98.413 | 1 |
| 8 | 96 | 98.00 | 97.788 | 2 |
| 9 | 98 | 98.75 | 98.688 | 3 |

All required items and critical guards passed in these three iterations.

## Held-out scores

| Question | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| FC18-N4 | 99 | 100 | 98 | 100 | 96 | 98.9 | pass |
| FC18-N5 | 86 | 96 | 92 | 94 | 93 | 91.6 | fail |

FC18-N5 reached all eight required-item results. It still made two material
errors, omitted the limited legal role of the transfer category, and breached
guard FC18-N5-G1.

## Cause analysis

Source coverage was complete. The adaptive leader repaired prior errors by
requiring the final answer to label non-statutory implementation steps as
recommendations and to keep those recommendations within the mapped legal
scope. This cause is supported by the transition from iteration 6 to 7 and
three exact-prompt passing runs.

The held-out N5 failure was an application and transfer failure. The map and
final reached the immediate transaction results, but the final described a
rule of construction as affirmative permission and suggested that removal of
a related block could end a notification-triggered prohibition. The supplied
authority contained the needed limits. Missing input is contradicted.

## Resources

The run used 114 logical calls: 76 Luna map/revision calls and 38 Sol
judgments. Summed provider-reported call latency was 4,570,748 ms. The stored
manifests do not report tokens or monetary cost, so both remain missing.

## Limits and next step

This is an experimental process-transfer probe. Generated questions are not
lawyer-reviewed legal truth. The held-out failure does not reopen adaptive
training under the frozen rule. Any prompt change based on FC18-N5 requires a
new experiment version that relabels that question as training. Do not use
this record as prompt-promotion evidence.
