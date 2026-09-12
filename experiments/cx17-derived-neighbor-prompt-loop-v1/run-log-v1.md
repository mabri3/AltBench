# CX-17 Derived-Neighbor Prompt Loop — Run Log, Version 1

Status: **complete**

Detailed call events are append-only in the corpus, draft, iteration, and
held-out JSONL manifests. This table records the experiment-level events.

| Date | Cell or call group | Event | Outcome | Artifact or error | Deviation? |
|---|---|---|---|---|---|
| 2026-08-23 | Corpus generator | One Sol High neighbor-set call | Complete | `corpus-build-calls-v1.jsonl` | No |
| 2026-08-23 | Reference/control builder | Five isolated Sol High calls | Complete | `corpus-build-calls-v1.jsonl` | No |
| 2026-08-23 | Coverage validator v1 | Validate generated controls | Failed correctly: grouped coverage labels did not match atomic IDs | `validation/derived-coverage-check-v1.json` | No candidate call had started |
| 2026-08-23 | Coverage validator v2 | Normalize coverage from frozen authority IDs | Pass for all five derived questions | `validation/derived-coverage-check-v2.json` | Repair was frozen; no model output changed |
| 2026-08-23 | Frozen drafts | Five Luna draft calls | Complete | `draft-build/candidate-manifest-luna-v1.jsonl` | No |
| 2026-08-23 | Adaptive iterations 1-9 | 108 scheduled calls | Complete | `iterations/001/` through `iterations/009/` | No |
| 2026-08-23 | Adaptive iteration 10 | 12 scheduled calls | Complete | `iterations/010/` | One judge process was resumed after its first local wait ended; no answer or judgment was replaced |
| 2026-08-23 | Adaptive iterations 11-16 | 72 scheduled calls | Complete | `iterations/011/` through `iterations/016/` | No |
| 2026-08-23 | Adaptive stop | Apply frozen gate | Pass at iteration 16 after v10 passed three times | `iteration-summary-v1.jsonl` | No |
| 2026-08-23 | Held-out N4 and N5 | Six scheduled calls | Complete; N4 failed, N5 passed | `heldout-v1/analysis-v1.json` | No |

## Call reconciliation

| Role | Completed calls |
|---|---:|
| Neighbor generation | 1 |
| Derived reference/control generation | 5 |
| Frozen Luna drafts | 5 |
| Adaptive Luna map and revision stages | 128 |
| Adaptive Sol Medium judgments | 64 |
| Held-out Luna map and revision stages | 4 |
| Held-out Sol Medium judgments | 2 |
| Total | 209 |

All scheduled outputs are present. There were no retries for a low score and
no replacement of usable model output.

## Deviations from frozen protocol

The corpus validator was versioned before candidate scoring because version 1
mistook grouped source-coverage labels for atomic item IDs. Version 2 used the
already-frozen authority IDs on each item and guard. It changed validation
logic only. It did not change a question, reference answer, evaluator control,
source, model output, or scoring rule.

The iteration-10 judge process for N3 outlived the first local runner wait. The
same frozen cell was resumed to completion. It used the same stored answer and
prompt. It was a technical recovery, not a new sampled judgment.
