# Luna and Terra Exact Historical-Judge-Context Comparison — Protocol v3

Status: **frozen before calls**

Compare Luna Medium and Terra Medium under two judge contexts:

1. The reviewed compact evaluator package already run in version 2.
2. The exact historical Sol Medium judge input and output schema, byte-for-byte.

The historical context includes six answers per question, full official
authority, private required items, private guards, five dimensions and weights,
neutral labels, and the historical prompt. Only model identity changes.

Run one call per model and question for the exact historical context: eight new
calls. Reuse, do not rerun, the eight package-only calls from version 2. Analyze
the same 12 selected answers used in the calibration corpus, while preserving
the six-answer call context. Historical Sol outputs, scores, dimensions,
rankings, and findings remain the reference.

Retry only an empty output or retryable technical failure. Preserve every
attempt. Do not replace a usable judgment. No new Sol or candidate call.
