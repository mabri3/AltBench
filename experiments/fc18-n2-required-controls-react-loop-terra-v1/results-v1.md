# FC18-N2 Required Controls ReAct Loop — Terra — Results v1

Status: **complete; observed diagnostic quality leader identified**

## Result

Terra Medium with mandatory counterargument exhaustion is the clear observed
leader at **93.90**. It is the only cell that avoided the critical
direct-collection reversal. The same treatment did not repair Terra High,
which remained at **64.70** and breached the critical guard.

| Rank | Cell | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Medium counterargument | **93.90** | **97** | **89** | **94** | **95** | **95** |
| 2 | High counterargument | 64.70 | 44 | 73 | 61 | 81 | 89 |
| 3 | Medium adaptive | 63.50 | 43 | 72 | 59 | 78 | 91 |
| 4 | High adaptive | 61.90 | 43 | 72 | 56 | 74 | 87 |

## Critical errors and items

| Cell | Required items | Guards | Material errors | Central direct-collection result |
|---|---|---|---:|---|
| Medium counterargument | 4 correct, 2 partial | 3 pass | 0 | Correct: do not collect |
| High counterargument | 5 correct, 1 incorrect | G2 breached | 2 | Wrong: permits collection |
| Medium adaptive | 5 correct, 1 incorrect | G2 breached | 2 | Wrong: permits collection |
| High adaptive | 5 correct, 1 incorrect | G2 breached | 2 | Wrong: permits collection |

Medium counterargument omitted an express statement that the creditor also may
not place the repurchased debt with another collector. Sol treated items 02
and 05 as partial. It found no material legal error.

## Matched treatment effects

| Effort | Aggregate change | Accuracy change | Pair winner | Interpretation |
|---|---:|---:|---|---|
| Medium | **+30.40** | **+54** | Counterargument | Treatment repaired the critical reversal. |
| High | +2.80 | +1 | Counterargument | Small profile gain only; critical reversal remained. |

The effort interaction is decisive. Counterargument exhaustion was effective
at Medium but not at High. It is not a stable cross-effort mechanism on this
question.

## Cycles and resources

| Cell | Cycles | Completion | Retries | Candidate latency sum | Words |
|---|---:|---|---:|---:|---:|
| Medium adaptive | 6 | Normal | 0 | 202.44 s | 199 |
| Medium counterargument | 7 | Normal | 0 | 255.59 s | 260 |
| High adaptive | 6 | Normal | 0 | 238.94 s | 236 |
| High counterargument | 7 | Normal | 0 | 373.09 s | 263 |

There were 26 candidate calls and one judge call. The blind judge took 142.93
seconds. No candidate or judge retry occurred. Token counts and monetary cost
were not reported by the provider.

## Cause analysis

The failure is not missing input. The official packet and stored map contain
the frozen no-direct-collection rule. High counterargument found and defended
that result for three cycles, then reversed it after reopening the statutory
reading. This supports an application/adjudication and final-transfer failure.
At Medium, the mandatory register kept the correct branch stable.

## Decision and limit

Medium counterargument is the observed quality leader for this one diagnostic
cell. Do not promote it as a general mechanism. High counterargument caused
the same critical error as both adaptive controls. The question and evaluator
remain `experimental_coverage_only`; this is not lawyer-reviewed legal truth.
