# Wave 1C audit-addendum preservation hook — Run Log, Version 1

Status: **complete**

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-26 | freeze v1 | 1 | Frozen input and runner hashes | Complete | No | `freeze-manifest-v1.json` | No |
| 2026-08-26 | deterministic build | 1 | Generated six hook outputs | Gemini denial received an addendum although its audit expressly said `PASSED` | No | `run-v1/gemini/W1C-DENIAL/answers/hook-metadata.json` | Setup defect; no model or judge call ran |
| 2026-08-26 | freeze v2 | 1 | Corrected passed-audit detection and superseded v1 | No-call preflight passed | No | `freeze-manifest-v2.json` | Authorized protocol correction before calls |
| 2026-08-26 | deterministic build | 2 | Regenerated all six outputs | Five addenda; Gemini denial exact-control parity passed | No | `run-v1/*/*/answers/hook-metadata.json` | No |
| 2026-08-26 | six judge cells | 1 | Blind paired Sol Medium judgments | Six complete; zero retries | No | `judge-manifest-v1.jsonl` | No |
| 2026-08-26 | analysis and manual review | 1 | Recomputed dimensions, transitions, resources, and causes | Control leads; hook parked | No | `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md` | No |
| 2026-08-26 | repository verification | 1 | Compile, preflight, manifests, JSON, tests, build, and diff checks | Pass; 167 tests | No | command output in task record | No |

## Deviations from frozen protocol

Version 1 did not implement the frozen passed-audit rule. The defect was found
by deterministic output inspection before any judge call. Version 2 changes
only that condition, preserves version 1, regenerates all six outputs, and
requires a fresh preflight before judging. No candidate input or legal text
changed.
