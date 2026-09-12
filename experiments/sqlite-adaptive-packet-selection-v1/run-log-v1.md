# SQLite Adaptive Packet Selection V1 — Run Log, Version 1

Status: `complete; does not advance`

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-25 | Stage 1 orientation | 1 | Inspected the private qrel JSON container keys and four per-question counts before the selectable-unit output existed. | No qrel IDs, labels, source IDs, offsets, spans, hashes, or text were read. No model call occurred. | No retry needed. | Preserved here before unit construction. | Yes |
| 2026-08-25 | Stage 1 units | 1 | Built and froze 160 exact non-overlapping units. | W1C-DENIAL 44; W1C-COUNTEROFFER 45; RB-02 36; FCRA-AN-01 35. | Not applicable. | `selectable-units-v1.json` | No |
| 2026-08-25 | Stage 1 feasibility | 1 | Ran exact private subset enumeration after unit freeze. | Adequate packets exist for all four questions. RB-02 needs 6,272 characters for all 5 qrels. | Not applicable. | `feasibility-analysis-v1.json` | No |
| 2026-08-25 | Stage 2 preflight | 1 | Verified stored hashes, prompt, full resolved inputs, schema, model availability, separation, output paths, and call count. | Pass; 10 focused tests pass. No model call made. | Not applicable. | `preflight-v1.json` | No |
| 2026-08-25 | Four S1 calls | 1 | Ran four concurrent selection-only Luna Medium calls. | 4/4 valid packets; four calls; no retry or error. | No retry needed. | `model-trace-v1.json`, `selected-packets-v1.json` | No |
| 2026-08-25 | Private evaluation | 1 | Froze 12 cells, then evaluated 141 qrel cells and 94 transitions. | A1 leads at 0.583333; S1 0.497222; B0 0.283333. | Not applicable. | `analysis-v1.json`, `qrel-review-v1.json` | No |
| 2026-08-25 | Manual loss review | 1 | Reviewed every recovered-to-missed transition. | Several material losses; S1 does not advance. | Not applicable. | `manual-review-v1.md`, `results-v1.md` | No |
| 2026-08-25 | Final verification | 1 | Ran focused tests, the full Python suite, frontend build, and diff check. | 10 focused tests passed; 167 repository tests passed; production build and diff check passed. | Not applicable. | Command outputs preserved in task trace. | No |

## Deviations from frozen protocol

The early metadata-only inspection was not required by the protocol. The unit
builder has no private-data path. Its inputs are limited to the stored B0
packets, adaptive trace, and public source manifest. Focused tests must prove
that every unit boundary and byte comes only from those inputs. The deviation
does not expose substantive evaluator content, but it remains a procedural
departure and will be reported in the final integrity decision.
