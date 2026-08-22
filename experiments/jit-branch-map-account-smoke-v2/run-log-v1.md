# JIT version 2 account stored-run comparison — Run Log, Version 1

Status: **not run**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-21 | setup | 0 | Starting-state gate | Authorized hashes, version, focused tests, default-registration, and new-path checks passed. | No call made. | `jit-branch-map-v2-account-smoke.handoff-progress.md` | No. |
| 2026-08-21 | preflight | 0 | No-call gate | Input byte parity, exact models and calls, schema, generic prompt, source coverage, private-check separation, comparator hashes, disabled default registration, absent outputs, and frozen four-label map passed. | No call made. | `freeze-manifest-v1.json` and preflight output | No. |
| 2026-08-21 | `luna:W1C-ACCOUNT:jit_branch_map` | 1 | Luna Medium map | Non-empty parsed version 2 map; reference validation passed; `61,251.941` ms. | No. | `run-v1/luna/W1C-ACCOUNT/map/attempt-1/` | No. |
| 2026-08-21 | `luna:W1C-ACCOUNT:exact:jit:revision` | 1 | Luna Medium unchanged revision | Non-empty schema-valid final; `394` words; `24,357.871` ms. | No. | `run-v1/luna/W1C-ACCOUNT/exact/jit/revision/attempt-1/` | No. |
| 2026-08-21 | `sol:W1C-ACCOUNT:four_way_judge` | 1 | Blind Sol Medium judgment | Complete four-answer profile; repaired guide led at `96.150`; JIT ranked fourth at `87.900`; `102,781.325` ms. | No. | `run-v1/sol/W1C-ACCOUNT/judge/attempt-1/` | No. |
| 2026-08-21 | review | 0 | Manual legal and mechanism review | JIT failed: 4/7 map items passed fully, 6/6 map guards passed, 3/4 answer guards passed; primary cause was selection failure. | No call made. | `manual-review-v1.md`, `analysis-v1.json`, `results-v1.md` | No. |
| 2026-08-21 | record | 0 | Artifact-role correction | Moved the pre-call README hash from immutable `frozen_artifacts` to `pre_call_mutable_artifacts`, as the standard defines README as mutable; no candidate or judge input changed. | No call made. | `freeze-manifest-v1.json` | No protocol deviation. |
| 2026-08-21 | acceptance | 0 | Repository verification | `149 passed`; frontend production build passed; `git diff --check` passed. | No call made. | Required acceptance commands | No. |

## Deviations from frozen protocol

None.
