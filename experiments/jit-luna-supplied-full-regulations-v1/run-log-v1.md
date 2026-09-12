# Luna JIT with supplied full Regulation B and Regulation V texts — Run Log, Version 1

Status: **failed setup; zero model calls**

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-22 | promotion | 1 | Promote map v24 to canonical `prompts/jit-branch-map.md` | Exact SHA-256 match; focused tests passed | N/A | `prompts/jit-branch-map.md` | No |
| 2026-08-22 | source preflight | 1 | Inspect exact two-file packet against 30 items and 14 guards | Failed: operative FCRA statutory text absent for three matters | No model retry | `source-coverage-v1.md` | No |

## Deviations from planned protocol

None. The predeclared source gate stopped the run before any model call.
