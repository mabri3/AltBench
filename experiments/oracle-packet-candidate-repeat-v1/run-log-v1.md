# Oracle Packet Candidate Repeat Stability — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Date | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-19 | authorization | 1 | User authorized the repeat test and limited evaluation to one Sol Medium judge. | accepted | n/a | `origin-v1.md` | no |
| 2026-08-19 | material reuse gate | 1 | Compare all reused candidate materials with the prior valid package. | pass: 22/22 exact files, 40/40 items, 5/5 guards | no | `preflight/material-validation-v1.json` | no |
| 2026-08-19 | Luna probe | 1 | Exact candidate endpoint and answer schema. | pass | no | `preflight/execution-probes-v1/manifest.jsonl` | no |
| 2026-08-19 | Gemini probe | 1 | Exact candidate endpoint and answer schema. | pass | no | `preflight/execution-probes-v1/manifest.jsonl` | no |
| 2026-08-19 | Sol Medium probe | 1 | Exact six-way judgment schema in a neutral directory. | pass | no | `preflight/execution-probes-v1/manifest.jsonl` | no |
| 2026-08-20 | freeze | 1 | Freeze inputs, two schedules, models, one judge, and expected calls. | pass at `2026-08-20T05:19:15.291550Z` | no | `freeze-manifest-v1.json` | no |
| 2026-08-20 | R2 Luna candidates | 1 | Run 5 drafts, 30 verifier calls, and 30 revisions. | 65/65 usable; no error or retry | no | `candidate-manifest-r2-luna-v1.jsonl` | no |
| 2026-08-20 | R2 Gemini candidates | 1 | Run 5 drafts, 30 verifier calls, and 30 revisions. | 65/65 usable; five nested wrappers preserved | no | `candidate-manifest-r2-gemini-v1.jsonl` | no |
| 2026-08-20 | R3 Luna candidates | 1 | Run 5 drafts, 30 verifier calls, and 30 revisions. | 65/65 usable; no error or retry | no | `candidate-manifest-r3-luna-v1.jsonl` | no |
| 2026-08-20 | R3 Gemini candidates | 1 | Run 5 drafts, 30 verifier calls, and 30 revisions. | 65/65 usable; three nested wrappers preserved | no | `candidate-manifest-r3-gemini-v1.jsonl` | no |
| 2026-08-20 | R2 Luna judge | 1 | Five blind six-way Sol Medium judgments. | 5/5 complete; no retry | no | `judge-manifest-r2-luna-v1.jsonl` | no |
| 2026-08-20 | R2 Gemini judge | 1 | Five blind six-way Sol Medium judgments. | 5/5 complete; no retry | no | `judge-manifest-r2-gemini-v1.jsonl` | no |
| 2026-08-20 | R3 Luna judge | 1 | Five blind six-way Sol Medium judgments. | 5/5 complete; no retry | no | `judge-manifest-r3-luna-v1.jsonl` | no |
| 2026-08-20 | R3 Gemini judge | 1 | Five blind six-way Sol Medium judgments. | 5/5 complete; no retry | no | `judge-manifest-r3-gemini-v1.jsonl` | no |
| 2026-08-20 | analysis | 1 | Reconcile calls, ranks, dimensions, contrasts, items, R1-R3 stability, and resources. | valid; no missing cell | no | `analysis-v1.json` | yes: analyzer written after freeze |
| 2026-08-20 | manual review | 1 | Read every final answer, judgment, material finding, critical guard, and correct-to-lower transition. | complete; no incorrect item or critical breach | no | `manual-review-v1.md` | no |
| 2026-08-20 | post-run freeze check | 1 | A verification command passed `--check` to the one-shot freeze script. | refused with `RuntimeError: already frozen`; manifest remained frozen and unchanged | no | terminal validation output | no experimental deviation |

## Deviations from frozen protocol

The analysis script was written after freeze. It used only frozen candidate and
judge outputs and did not change an input, label, judgment, or decision rule.
The script SHA-256 is
`412fae75975d27bf0b5e6aea040d003a715698f66d9b1908625eb4ef3f7a831a`.
Future runs must freeze the analyzer with the other execution artifacts.

There were no execution deviations. No second judge, Sol High, Opus, DeepSeek,
application code, routing, default, commit, push, or deployment action occurred.
