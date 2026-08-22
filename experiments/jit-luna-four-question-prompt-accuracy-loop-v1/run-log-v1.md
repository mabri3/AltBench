# Luna four-question JIT prompt accuracy loop — Run Log, Version 1

Status: **complete**

| Iteration | Prompt pair | Calls | Attempts | Result | Next action |
|---:|---|---:|---|---|---|
| 1 | map v6 / revision v17 | 12 | All first | Accuracy 94/94/98/99 | Add source and list precision to revision. |
| 2 | map v6 / revision v18 | 12 | All first | Accuracy 98/89/97/98 | Close fixed facts and bounded exceptions in map. |
| 3 | map v7 / revision v18 | 12 | All first | Accuracy 94/97/97/99 | Stop reopening express classifications and causes. |
| 4 | map v8 / revision v18 | 12 | All first | Accuracy 97/78/99/100 | Prevent false choice between mandatory and avoided duties. |
| 5 | map v8 / revision v19 | 12 | All first | Accuracy 97/96/97/99 | Stop rule met; no further call. |

Each iteration ran four maps in parallel, then four revisions in parallel,
then four judgments in parallel. Each call used fresh run-level context.
Candidate and judge manifests preserve each start and completion event, full
inputs, outputs, schemas, latency, hashes, and diagnostics.

## Deviations from frozen protocol

None.
