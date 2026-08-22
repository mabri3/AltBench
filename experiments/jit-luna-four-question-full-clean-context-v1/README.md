# Luna four-question JIT full clean context

Status: **complete; full-clean JIT is not safe to promote**

## Decision

The full-clean run scored `94.550` mean aggregate. The automated judge reported
three material legal errors and no critical-guard breach. Manual review found
one additional material counteroffer error that the judge missed: the answer
wrongly allowed a Regulation V notice to replace an independently mandatory
FCRA notice. Keep the full-clean configuration experimental and unpromoted.

## Purpose

Measure Luna Medium JIT quality when every question receives the same complete
cleaned sections instead of question-specific official excerpts.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Prior evidence and reason for the experiment. |
| `test-protocol-v1.md` | Frozen design, calls, and failure rules. |
| `source-coverage-v1.md` | Full-clean source composition and coverage. |
| `freeze-manifest-v1.json` | Exact files, hashes, models, and schedule. |
| `run-log-v1.md` | Attempt and execution record. |
| `analysis-v1.json` | Machine-readable Sol judgment. |
| `manual-review-v1.md` | Complete map, answer, and judge review. |
| `results-v1.md` | Scores, defects, causes, and decision. |

## Scope boundary

This run changed authority context only. It did not change prompts, questions,
facts, drafts, components, schemas, models, efforts, or private controls.
