# FCRA-AN-01 Derived-Neighbor Prompt Loop — Run Log, Version 1

Status: **failed setup**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | v1 corpus | 1 | generator plus five references | six complete Sol High calls; mechanical validation passed | no | root corpus artifacts | no |
| 2026-08-23 | v1 drafts | 1 | assemble source-free drafts | failed before Luna call with `KeyError: 'draft'` | corrected in v2 | historical prompt record lacked required key | yes |
| 2026-08-23 | v2 corpus generator | 1 | generate frozen neighbor set | complete | no | `v2/corpus-build/question-generator/attempt-1` | no |
| 2026-08-23 | v2 references N1-N4 | 1 | build Sol High references | four complete | no | `v2/corpus-build/reference-builder/` | no |
| 2026-08-23 | v2 reference N5 | 1 | build Sol High reference | no completed output; interrupted at 979,597.256 ms | not in this run | `v2/corpus-build-calls-v1.jsonl` | yes |

## Deviations from frozen protocol

The authorized lane allowed a corrected experiment-local setup. Version 2 used
an existing full-clean prompt source with a `draft` field. The N5 call was
interrupted after more than 16 minutes without a completed output. This leaves
the corpus incomplete and prevents a valid adaptive run.
