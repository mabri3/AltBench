# JIT v24 clean-packet new-question Luna transfer — Run Log, Version 1

Status: **complete**

## Pre-call record

- Initial RB-20 selection failed the unseen gate. Zero model calls ran.
- The user approved FC-18 as the replacement.
- Independent material review v1 failed. Zero model calls ran.
- The user approved the narrow CX-17 higher-report fact clarification.
- Focused material review v2 failed. Zero model calls ran.
- Final version-3 material review passed.
- Freeze manifest records 95 immutable artifacts and 16 expected successful
  calls.
- No-call preflight passed 16 checks. It reported zero model calls.
- Planned waves: four drafts, four maps, four revisions, and four blinded
  judgments. Every logical call uses a fresh client or ephemeral context.

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-22 | preprocessing-v1 | 1 | independent review | failed; repaired before freeze | no | `validation/independent-source-review-v1.md` | no |
| 2026-08-22 | preprocessing-v2 | 1 | focused independent rereview | failed; repaired before freeze | no | `validation/independent-source-rereview-v2.md` | no |
| 2026-08-22 | preprocessing-v3 | 1 | final focused independent rereview | passed | no | `validation/independent-source-rereview-v3.md` | no |
| 2026-08-22 | freeze-v1 | 1 | freeze | 95 artifacts; 16 planned calls | no | `freeze-manifest-v1.json` | no |
| 2026-08-22 | preflight-v1 | 1 | no-call preflight | 16 checks passed; zero calls | no | `preflight/preflight-v1.json` | no |
| 2026-08-22 | Luna drafts | 1 | four parallel calls | four usable schema-valid drafts | no | `run-v1/luna/*/draft/attempt-1/` | no |
| 2026-08-22 | Luna maps | 1 | four parallel calls | four valid maps; FC-13 has one unknown-source-ID warning | no | `run-v1/luna/*/map/attempt-1/` | no |
| 2026-08-22 | Luna revisions | 1 | four parallel calls | four usable schema-valid finals; FC-13 returned 695 words against the 650-word instruction | no | `run-v1/luna/*/revision/attempt-1/` | output-length deviation recorded; answer preserved |
| 2026-08-22 | Sol judgments | 1 | four parallel blinded calls | four complete five-dimension profiles | no | `run-v1/judge/*/attempt-1/` | no |
| 2026-08-22 | analysis-v1 | 1 | deterministic analysis | four complete profiles; mean 94.237 | no | `analysis-v1.json` | no |
| 2026-08-22 | manual-review-v1 | 1 | complete legal and judge review | primary safety hypothesis failed in CX-17; no judge miss | no | `manual-review-v1.md` | no |

## Deviations from frozen protocol

The user-approved CX-17 fact clarification occurred before freeze and is part
of the frozen public question. FC-13 returned 695 words despite the frozen
650-word instruction. The output was non-empty and usable, so the protocol
required preservation and barred a quality retry. This affects communication
and resource findings but not sample selection.
