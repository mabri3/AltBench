# Wave 1C clean interaction-resolution-only replication — Run Log, Version 1

Status: **complete**

Entries are append-only after execution begins.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-21 | no-call preflight | 1 | Verify exact source excerpt, source coverage, separation, models, schemas, stage diff, schedules, hashes, and counts. | Pass; experiment frozen. | No | `freeze-manifest-v1.json` | No |
| 2026-08-21 | Luna candidate lane | 1 | Run 39 logical cells across three matched replicates. | 39/39 answered; 0 retries; 6 finals. | Technical only | `candidate-manifest-luna-v1.jsonl`, `run-v1/luna/` | No |
| 2026-08-21 | Gemini candidate lane | 1 | Run 39 logical cells across three matched replicates. | 39/39 answered; 0 retries; 6 finals. | Technical only | `candidate-manifest-gemini-v1.jsonl`, `run-v1/gemini/` | No |
| 2026-08-21 | Luna field gates | 1 | Check final word limit, inner wrapper, exact evidence quotes, and source boundary. | 2 usable arms passed; 4 usable arms had recorded mechanical defects. | No legal repair | `run-v1/luna/rep-*/**/final/field-gate.json` | No |
| 2026-08-21 | Gemini field gates | 1 | Check final word limit, inner wrapper, exact evidence quotes, and source boundary. | 4 usable arms passed; 2 usable arms had recorded mechanical defects. | No legal repair | `run-v1/gemini/rep-*/**/final/field-gate.json` | No |
| 2026-08-21 | Luna six-answer blind judge | 1 | Sol Medium scores all six Luna answers independently, then ranks. | Answered; no retry. | Technical only | `run-v1/judge/luna/attempt-1/` | No |
| 2026-08-21 | Gemini six-answer blind judge | 1 | Sol Medium scores all six Gemini answers independently, then ranks. | Answered; no retry. | Technical only | `run-v1/judge/gemini/attempt-1/` | No |

## Deviations from frozen protocol

None. Malformed or over-limit but non-empty candidate outputs were preserved
and scored exactly as the frozen protocol required.
