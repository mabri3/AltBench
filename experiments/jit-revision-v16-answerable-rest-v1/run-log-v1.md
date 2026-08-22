# JIT revision v16 answerable-rest model transfer — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-22 | setup | 0 | Standard scaffold created | Complete | N/A | Experiment-local standard record | No |
| 2026-08-22 | freeze design | 0 | Four matters, two models, balanced labels, source coverage, and 20-call schedule prepared | Ready for no-call gate | N/A | `freeze-manifest-v1.json` | No |
| 2026-08-22 | setup-v0 | 0 | Freeze preparation exposed zero parsed sources for FCRA-AN-01 because its headings begin `## Authority unit` | Failed setup before calls; parser repair required | N/A | `setup-attempt-v0.json` | No model call; invalid freeze not used |
| 2026-08-22 | final no-call gate | 0 | Corrected parser, regenerated all inputs and hashes, and ran every gate | Pass: 18/32/1/12 sources; 20 calls; no account | N/A | corrected `freeze-manifest-v1.json` | No |
| 2026-08-22 | eight map cells | 1 | Parallel map wave | Seven usable maps; Gemini RB-02 technical failure | Yes, technical only | candidate manifests and `run-v1/*/*/map/attempt-1/` | No |
| 2026-08-22 | gemini:RB-02:map | 2 | Allowed retry after provider rejected object fields returned as strings | Usable schema-valid map | No further retry needed | `run-v1/gemini/RB-02/map/attempt-2/` | No |
| 2026-08-22 | eight revision cells | 1 | Parallel revision wave over each isolated map | Eight usable finals | No | candidate manifests and `run-v1/*/*/revision/attempt-1/` | No |
| 2026-08-22 | four Sol judge cells | 1 | Parallel blind four-answer judgments | Four complete judgments | No | `judge-manifest-sol-v1.jsonl` and `run-v1/judge/` | No |
| 2026-08-22 | analysis and manual review | 0 | Recomputed scores and reviewed all maps, finals, judgments, items, and guards | Complete; current JIT parked | N/A | `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md` | No |

## Deviations from frozen protocol

None.
