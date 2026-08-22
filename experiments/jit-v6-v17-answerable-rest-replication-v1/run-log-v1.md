# JIT v6/v17 answerable-rest model replication — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-22 | setup | 0 | Standard scaffold created | Complete | N/A | Experiment-local standard record | No |
| 2026-08-22 | freeze design | 0 | Exact prior inputs, updated prompts, six-arm labels, and 20-call schedule prepared | Ready for no-call gate | N/A | `freeze-manifest-v1.json` | No |
| 2026-08-22 | setup-v0 | 0 | First no-call gate found that its label counter read mapping values instead of label names | Failed before calls; gate corrected and freeze rebuilt | N/A | `preflight_check_v1.py` | No model call; no experiment effect |
| 2026-08-22 | final no-call gate | 0 | Rebuilt freeze and ran all source, identity, hash, isolation, schema, label, and path checks | Pass; 20 calls authorized | N/A | `freeze-manifest-v1.json` | No |
| 2026-08-22 | eight map cells | 1 | Parallel map wave | Eight usable maps; all contract-valid | No | candidate manifests and `run-v1/*/*/map/attempt-1/` | No |
| 2026-08-22 | luna:W1C-COUNTEROFFER:map | 1 | Reference audit | Non-blocking warnings for fact IDs `F1`, `F3`, and `F4` in source references; map remained usable | No | map manifest and branch map | No |
| 2026-08-22 | eight revision cells | 1 | Parallel revision wave | Eight usable, schema-valid final answers | No | candidate manifests and `run-v1/*/*/revision/attempt-1/` | No |
| 2026-08-22 | four Sol judge cells | 1 | Parallel blind six-answer judgments | Four complete judgments | No | judge manifest and `run-v1/judge/` | No |
| 2026-08-22 | analysis and manual review | 0 | Recomputed scores and traced all new maps, finals, items, guards, and findings | Complete; prompts not consistent across models and matters | N/A | `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md` | No |

## Deviations from frozen protocol

None.
