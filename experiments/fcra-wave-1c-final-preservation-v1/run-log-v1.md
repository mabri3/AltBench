# Wave 1C verified integration and final prose preservation — Run Log

Status: **complete**

| Time | Call | Attempt | Outcome | Artifact |
|---|---|---:|---|---|
| 2026-08-21 | Luna candidate flow, 10 calls | 1 | 10 usable answers; no retry | `run-v1/luna/W1C-COUNTEROFFER/` |
| 2026-08-21 | Gemini candidate flow, 10 calls | 1 | 10 usable answers; no retry; all double-wrapped but preserved | `run-v1/gemini/W1C-COUNTEROFFER/` |
| 2026-08-21 | Blind Sol comparison, Luna | 1 | complete; prior preferred | `run-v1/luna/W1C-COUNTEROFFER/judge/attempt-1/` |
| 2026-08-21 | Blind Sol comparison, Gemini | 1 | complete; better flow preferred | `run-v1/gemini/W1C-COUNTEROFFER/judge/attempt-1/` |

There were no candidate or judge retries. The Gemini adapter returned usable
text inside an extra answer wrapper. The runner preserved that text and logged
the schema issue. Luna did not report token counts. The small judge execution
helper was written after candidate freeze. It only materialized the already
frozen paired comparison, model, schema, and blind maps. Every resolved judge
prompt is preserved beside its output.
