# W1C Denial N5 Terra ReAct Loop — Results

Status: **complete; adaptive and counterargument effects differ by effort**

Terra Medium adaptive is the observed leader on this question. It scored
**89.80 aggregate**, passed all five guards, and had no material legal error.
Mandatory counterargument exhaustion helped at High but harmed at Medium.

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Terra Medium adaptive | **89.80** | **91** | **89** | **90** | 87 | **92** |
| Terra High counterargument | 87.45 | 88 | 86 | 89 | 85 | 90 |
| Terra Medium counterargument | 83.60 | 85 | 82 | 84 | 80 | 88 |
| Terra High adaptive | 79.35 | 74 | 80 | 80 | **89** | 78 |

At Medium, counterargument minus adaptive was **-6.20 aggregate** and **-6
accuracy**. At High, it was **+8.10 aggregate** and **+14 accuracy**. The
counterargument treatment won the High blind pair and lost the Medium blind
pair. There is no consistent treatment leader on this one matter.

## Critical and material findings

| Configuration | Required items | Guards | Material errors |
|---|---|---|---:|
| Medium adaptive | 8 correct, 3 partial | 5 passed | 0 |
| High counterargument | 6 correct, 5 partial | 4 passed, G02 breached | 0 |
| Medium counterargument | 6 correct, 5 partial | 5 passed | 0 |
| High adaptive | 4 correct, 6 partial, I10 incorrect | 5 passed | 1 |

All four answers repaired the historic G01 error. Each selected approval and
the Regulation V risk-based-pricing path instead of leaving Regulation B
adverse action and FCRA section 615(a) open.

High adaptive made one material error. It said score factors are required only
on the adverse-action branch. The ordinary score-bearing risk-based-pricing
notice also requires them. High counterargument repaired that error, but
breached G02 because its final answer omitted parts of the required substitute
content. The intermediate state had the complete content. Both defects are
supported transfer failures from intermediate work into the final answer.

## Resources and integrity

All four cells returned usable answers. Medium adaptive and High adaptive used
6 cycles each. Medium counterargument used 7. High counterargument used 10.
The run used **29 candidate calls**, one blind Sol Medium judge call, and zero
retries. Candidate latency summed to 1,371,843.513 ms. Judge latency was
172,539.881 ms. No frozen input changed and no protocol deviation occurred.

This is one generated `experimental_coverage_only` question. It supports the
finding that the ReAct loop repaired the old branch error, but it does not
establish a stable counterargument-treatment winner or legal truth.
