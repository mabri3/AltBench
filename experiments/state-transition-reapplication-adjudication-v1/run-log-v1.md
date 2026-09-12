# State-Transition Reapplication Adjudication V1 — Run Log

Status: **complete**

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Deviation? |
|---|---|---:|---|---|---|---|
| 2026-08-25 | Preflight | 0 | No-call integrity check | Passed: 4 cells, 2 adjudicators, 8 calls, unchanged schema and labels, 0 new Sol calls | No | No |
| 2026-08-25 | DeepSeek Luna FC-18 | 1 | Legal adjudication | Usable; selected direct | No | No |
| 2026-08-25 | DeepSeek Luna FC18-N2 | 1 | Legal adjudication | Usable; selected direct | No | No |
| 2026-08-25 | DeepSeek Luna W1 N4 | 1 | Provider transport | Incomplete chunked response | Yes, technical | No |
| 2026-08-25 | DeepSeek Luna W1 N4 | 2 | Technical retry | Usable; selected direct | No | No |
| 2026-08-25 | DeepSeek Terra FC18-N2 | 1 | Legal adjudication | Usable; selected direct | No | No |
| 2026-08-25 | Kimi Luna FC-18 | 1 | Legal adjudication | Usable; selected direct | No | No |
| 2026-08-25 | Kimi Luna FC18-N2 | 1 | Legal adjudication | Usable; selected direct | No | No |
| 2026-08-25 | Kimi Luna W1 N4 | 1 | Legal adjudication | Usable; selected direct | No | No |
| 2026-08-25 | Kimi Terra FC18-N2 | 1 | Legal adjudication | Usable; selected direct | No | No |

## Deviations

None. The DeepSeek W1 retry was required by the frozen technical-retry rule.
