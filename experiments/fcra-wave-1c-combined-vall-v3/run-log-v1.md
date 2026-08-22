# Wave 1C v3: Luna and Gemini combined Regulation B and FCRA VALL — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20T19:42:56-07:00 | setup | 1 | Freeze | Passed | n/a | `freeze-manifest-v1.json`; exact v2 VALL packets and derived authority-only prefixes hashed | No |
| 2026-08-20T19:42:56-07:00 | preflight | 1 | Source, separation, model, effort, schema, schedule, label, path, and count checks | Passed | n/a | Wave 1B gates pass; Luna, Gemini 3.7 Flash, and Sol are currently listed; both lane checks report 18 calls | No |
| 2026-08-20T19:57:47-07:00 | candidates | 1 | Both candidate lanes | 30/30 usable stages completed | n/a | 3 drafts, 6 verifiers, and 6 revisions per model; no retry | Gemini added one JSON wrapper in 14/15 calls; content preserved |
| 2026-08-20T19:57:47-07:00 | judges | 1 | Six blinded Sol Medium pair judgments | 6/6 complete | n/a | VALL preferred in all six pairs; balanced labels | No |
| 2026-08-20T19:57:47-07:00 | analysis | 1 | Machine analysis and complete manual legal review | Complete | n/a | Luna VALL 94.300; VALL pooled delta +8.008; manual promotion gate failed | No |

## Deviations from frozen protocol

Gemini returned usable answer JSON inside one extra wrapper for 14 of its 15
candidate stages. The frozen preserve-usable-output rule removed one wrapper,
recorded `schema_valid=false`, and kept the full answer. This was not retried
or treated as no answer. No other execution deviation occurred.
