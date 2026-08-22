# Wave 1C isolated legal paths versus combined VALL — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20 | packet review | 1 | Independent legal review | Fail before candidate calls | Yes, after exact corrections | `validation/legal-review-v1.md` | No |
| 2026-08-20 | packet review | 2 | Focused independent legal rereview | Pass | N/A | `validation/legal-review-v2.md` | No |
| 2026-08-20 | freeze-v1 | 1 | Freeze and runner dry preflight | Technical record mismatch: Markdown still stated pre-review gate; no model call | Yes, corrected freeze version | `freeze-manifest-v1.json` | Yes; setup only |
| 2026-08-20 | freeze-v2 | 1 | Corrected freeze and runner dry preflight | Pass | N/A | `freeze-manifest-v2.json` | No |
| 2026-08-20 | Luna candidate lane | 1 | 3 shared drafts, 6 combined-VALL calls, and 25 isolated-path calls | 34/34 usable; all directly schema-valid | N/A | `candidate-manifest-luna-v1.jsonl` | No |
| 2026-08-20 | Gemini candidate lane | 1 | 3 shared drafts, 6 combined-VALL calls, and 25 isolated-path calls | 34/34 usable; 28 nested JSON wrappers and 6 direct answer objects | N/A | `candidate-manifest-gemini-v1.jsonl` | Yes; usable wrapper deviation preserved |
| 2026-08-20 | Luna judge lane | 1 | 3 blind Sol Medium judgments | 3/3 complete | N/A | `judge-manifest-luna-v1.jsonl` | No |
| 2026-08-20 | Gemini judge lane | 1 | 3 blind Sol Medium judgments | 3/3 complete | N/A | `judge-manifest-gemini-v1.jsonl` | No |
| 2026-08-20 | analysis | 1 | Machine analysis and resource report | Complete; pooled isolated-minus-combined `+0.533` | N/A | `analysis-v1.json` | No |
| 2026-08-20 | manual review | 1 | All final answers, judgments, and material stage traces | Fail for promotion | N/A | `manual-review-v1.md` | No |

## Deviations from frozen protocol

The first freeze is superseded before any model call because its hashed protocol
and source-coverage files still described the pre-review state. The corrected
freeze changes only experiment-record status text and the active manifest name.
Candidate packets, models, prompts, questions, controls, schedules, and planned
calls are unchanged. This has no answer-level effect.

Gemini returned non-empty answer text in every call. Twenty-eight calls placed
the answer object inside one additional JSON object. The runner removed only
that wrapper, preserved the candidate text, and recorded the shape. No content
retry or answer replacement occurred.

Artifact-development time and monetary cost were not captured. Provider token
usage was available for Gemini candidate calls only. Exact calls, latency,
reported usage, output hashes, and artifact paths are in the candidate and
judge manifests.
