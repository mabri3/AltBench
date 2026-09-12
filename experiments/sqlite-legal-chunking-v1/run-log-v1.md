# SQLite legal-structure chunking probe — Run Log, Version 1

Status: **not run**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-24 | design | 0 | Standard scaffold and protocol created. | Ready for no-call preflight; no plugin or retrieval run exists. | n/a | `test-protocol-v1.md` | No. |
| 2026-08-24 | preflight-design | 0 | Reconciled the lossless-partition rule with frozen control behavior and pre-registered the legal marker grammar. | Control retains blank-separator gaps; treatments may omit only the same separators. | n/a | `legal-boundary-grammar-v1.md` | No; corrected before freeze. |
| 2026-08-24 | plugin-focused-tests | 0 | Fail-first suite against the copied current implementation. | 6 failed and 2 passed because `chunk_mode` was not implemented. | n/a | Focused pytest output. | No. |
| 2026-08-24 | plugin-focused-tests | 1 | First three-mode implementation. | 7 passed and 1 failed. The test expected `(i)` not to match paragraph mode, contrary to the pre-registered lowercase-letter grammar. | No retry; correct the pre-freeze test expectation. | Focused pytest output. | No; measurement correction before freeze. |
| 2026-08-24 | plugin-focused-tests | 2 | Corrected the test expectation to the pre-registered grammar. | 8 passed. Plugin marked ready for explicit selection. | n/a | Focused pytest output. | No. |
| 2026-08-24 | control-parity | 1 | Ran four current-mode parity probes through the real host. | Artifact reported four failures because the runner removed host `retriever` identity only from historical candidates. Direct inspection confirmed source IDs, offsets, text, ranks, and scores match. | One corrected pre-freeze attempt is allowed because no treatment ran and plugin identity is expressly excluded. | `preflight-control-parity-v1.json` | No protocol change; comparison implementation defect. |
| 2026-08-24 | control-parity | 2 | Corrected normalization to remove host plugin identity from both sides. | Four of four question controls match prior S1 exactly. | n/a | `preflight-control-parity-v2.json` | No. |
| 2026-08-24 | partition-tests | 1 | Checked all 13 sources under all three modes. | Five checks passed; the size check found one inherited C0 chunk of 1,801 characters because a newline occurs exactly at the fallback boundary. | Correct the test to preserve the verified frozen behavior. | Focused pytest output. | No; pre-freeze test correction. |
| 2026-08-24 | no-call-preflight | 2 | Re-ran source partitions, separation, schedules, host path, inherited hashes, and corrected parity checks. | 6 passed; frozen-file assertion intentionally deferred until hashes were written. | n/a | Focused pytest output and `preflight-control-parity-v2.json`. | No. |
| 2026-08-24 | freeze | 1 | Froze exact inputs, plugin, grammar, schedule, scripts, preflight attempts, settings, and expected outputs. | 15 tests passed; direct runner check reported `frozen; not run`. | n/a | `freeze-manifest-v1.json` | No. |
| 2026-08-24 | scored-run | 1 | Executed all 12 frozen cells once. | 12 result sets, 120 candidates, and 36 host events written. No retry or replacement. | n/a | `raw-results-v1.json`; `host-trace-v1.json` | No. |
| 2026-08-24 | post-run-check | 1 | Ran the frozen direct checker. | Failed because it expected 42 events. The trace contains the complete three-event lifecycle for each of 12 calls: 12 starts, 12 operations, and 12 successful finishes. | No rerun. Reconcile the checker constant without changing frozen code or outputs. | `run-validation-reconciliation-v1.json` | Yes; frozen validation constant corrected in a separate record. |
| 2026-08-24 | analysis | 1 | Applied unchanged qrels, interval coverage, budget, and transition rules. | C0 `0.283333`; P1 `0.261111`; S1 `0.138889`. Decision: no useful chunking improvement. | n/a | `analysis-v1.json` | No. |
| 2026-08-24 | manual-review | 1 | Reviewed all 120 candidates, 141 qrel-cell evaluations, gains, losses, partial overlaps, and named split units. | Confirmed analyzer. Neither treatment recovers a named split evaluation; both cause material retrieval losses. | n/a | `manual-review-v1.md` | No. |
| 2026-08-24 | repository-verification | 1 | Ran full Python suite, frontend build, analyzer recomputation, and local browser smoke. | 167 tests pass; build passes; analyzer matches; starter matter, selectors, panels, and Harness editor load. Saved Harness uses `builtin:lexical`. | n/a | Test/build output and browser observation. | No; no model or network run was started. |

## Deviations from frozen protocol

None. The protocol is not frozen.
