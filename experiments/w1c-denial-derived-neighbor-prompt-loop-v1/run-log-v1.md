# W1C-DENIAL Derived-Neighbor Prompt Loop — Run Log, Version 1

Status: **failed setup; no hypothesis result**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | setup | 1 | Historical source audit | FULL01-FULL13 are used as coarse source units; no atomic map or separate seed package review exists. | no | Seed config and source coverage | no |
| 2026-08-23 | question_generator | 1 | Sol High generation | Five questions and the frozen 2/1/2 split passed validation. | no | `corpus-build/question-generator/attempt-1/` | no |
| 2026-08-23 | reference_builder:N1-N5 | 1 | Five isolated Sol High builds | All five private packages completed and coverage validation passed. | no | `private/reference-records/`, `validation/derived-coverage-check-v1.json` | no |
| 2026-08-23 | draft_freeze | 1 | No-call input freeze | Failed with `KeyError: 'draft'`; frozen historical prompt record has no required draft prompt. | no | `validation/setup-failure-v1.json` | no |

## Deviations from frozen protocol

No deviation was made. A repository-local draft prompt exists, but substituting
it after the corpus freeze would change a frozen input. A new version requires
authorization. No candidate or judge call ran.
