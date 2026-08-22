# Wave 1C bounded prompt and material bridge repairs — Run Log, Version 1

Status: **complete**

The append-only candidate and judge manifests and all per-attempt directories
are the complete call-level record. No failed attempt was deleted or replaced.

| Phase | Calls | Attempts | Outcome | Evidence | Deviation |
|---|---:|---:|---|---|---|
| No-call preflight | 0 | 1 | Passed frozen hashes, exact models, source gate, stage diffs, maps, schemas, and counts. | `preflight_check_v1.py`; `freeze-manifest-v1.json` | None. |
| Bounded prompt — Luna | 12 | 12 first attempts | 3 usable finals. | `candidate-manifest-luna-v1.jsonl`; `run-v1/luna/` | None. |
| Bounded prompt — Gemini | 12 | 12 first attempts | 3 usable finals; r2 over 700 words. | `candidate-manifest-gemini-v1.jsonl`; `run-v1/gemini/` | None; over-limit output preserved under frozen rule. |
| Material bridge — Luna | 12 | 12 first attempts | 3 usable finals; r1 malformed wrapper preserved. | Candidate manifest and run artifacts. | None. |
| Material bridge — Gemini | 12 | 12 first attempts | 3 usable finals. | Candidate manifest and run artifacts. | None. |
| Four blind Sol reviews | 4 | 4 first attempts | Four normalized six-answer judgments. | `judge-manifest-v1.jsonl`; `run-v1/judge/` | None. |

## Deviations from frozen protocol

None.
