# Luna JIT with supplied full Regulation B, Regulation V, and FCRA texts — Run Log, Version 1

Status: **not run**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| | | | | | | | |
| 2026-08-22 | corrected source gate | 1 | Added user-supplied September 2018 FCRA compendium to the two complete regulation files | Pass; all 30 items and 14 guards source-supported | N/A | `source-coverage-v1.md` | No |
| 2026-08-22 | runner preflight | 1 | Load corrected experiment wrapper | Failed before bundle, freeze, or model call because wrapper referenced the nested base module at the wrong level | Yes; no-call setup correction | `AttributeError: ... has no attribute 'base'` | No experimental call |
| 2026-08-22 | freeze and preflight | 2 | Correct wrapper reference; hash prompts, sources, questions, drafts, schemas, component, and records; check leakage and schedule | Pass; 3 sources; 1,045,669-character bundle; planned waves `4/4/4` | N/A | `freeze-manifest-v1.json` | No |
| 2026-08-22 | Luna map wave | 1 | Four map calls started in parallel | All four rejected as non-retryable `input_too_large`; actual inputs 1,075,852–1,076,713 characters against 1,048,576 maximum | No | `candidate-manifest-luna-v1.jsonl`; `run-v1/luna/*/map/attempt-1/` | No |
| 2026-08-22 | revision wave | — | Planned four revisions | Not started because no map produced usable output | No | None | No |
| 2026-08-22 | judge wave | — | Planned four judgments | Not started because no final answer existed; no score was invented | No | None | No |

## Deviations from frozen protocol

[Record who authorized each deviation, when, why, and its effect on validity.]
