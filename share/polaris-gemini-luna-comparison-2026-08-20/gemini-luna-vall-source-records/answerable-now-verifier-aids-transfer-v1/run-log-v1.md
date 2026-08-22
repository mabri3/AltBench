# Answerable-Now Verifier and Teaching-Aids Transfer — Run Log, Version 1

Status: **preflight complete; candidate run not started**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-19 | material validator | 1 | Deterministic gate | Pass: 40/40 clean and 40/40 oracle; exact excerpts; no leakage markers | No | `preflight/material-validation-v1.json` | No |
| 2026-08-19 | independent material review | 1 | Setup | CLI rejected missing repository-skip flag; no model call | Yes | `preflight/independent-material-review-v1/attempt-1/` | No |
| 2026-08-19 | independent material review | 2-6 | Legal/material review | Repair required; all findings preserved and repaired before freeze | Yes | `preflight/independent-material-review-v1/` | No |
| 2026-08-19 | independent material review | 7 | Legal/material review | Pass with zero findings | No | `preflight/independent-material-review-v1/attempt-7/` | No |
| 2026-08-19 | execution probes v1 | Gemini 1-3 | Candidate transport probe | Usable nested answer was rejected by an overstrict probe; no experiment answer | Yes | `preflight/execution-probes-v1/` | No |
| 2026-08-19 | execution probes v2 | 1 each | Luna, Gemini, and neutral Sol schema probes | All pass; Gemini nested wrapper explicitly normalized | No | `preflight/execution-probes-v2/manifest.jsonl` | No |
| 2026-08-19 | Gemini RB-05 clean:VP revision | 1 | Candidate call | 429 resource exhausted; no answer | Yes | `run-v1/gemini/RB-05/clean/VP/revision/attempt-1/` | No |
| 2026-08-19 | Gemini RB-05 clean:VP revision | 2 | Candidate retry | Usable answer; preserved as final | No | `run-v1/gemini/RB-05/clean/VP/revision/attempt-2/` | No |
| 2026-08-19 | candidate schedule | all | Candidate completion | 210/210 usable outputs; one final was 518 words and was preserved | No | `candidate-manifest-luna-v1.jsonl`, `candidate-manifest-gemini-v1.jsonl` | No |
| 2026-08-19 | initial neutral judgments | all 10 | Evaluation | Invalid: judge penalized non-RB-04 oracle answers for absent retention law outside the frozen checklist | Yes | `judge-manifest-*-initial-invalid-v1.jsonl` | Yes; evaluator-only correction in `evaluator-correction-v1.md` |
| 2026-08-19 | scope-corrected judgments | RB-01 through RB-04 | Evaluation | Pass; evaluator followed the corrected checklist boundary | No | `run-v1-judge-correction/` | Yes; valid replacement judgments |
| 2026-08-19 | scope-corrected judgments | RB-05 Luna and Gemini | Evaluation | Invalid: evaluator still used excluded 25-month retention law | Yes | `run-v1-judge-correction/` and preserved manifest rows | Yes; narrow second correction in `rb05-evaluator-correction-v2.md` |
| 2026-08-19 | RB-05 narrow replacements | Luna and Gemini | Evaluation | Both pass; excluded retention terms absent | No | `run-v1-rb05-judge-correction-v2/` | Yes; valid final replacements |
| 2026-08-19 | final analysis | all | Analysis and manual review | Complete; oracle:VALL leads new and combined results but fails consistency test | No | `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md` | No |

## Deviations from frozen protocol

- The user directed retry of failures and required a run without material
  defects. The initial evaluator treated its larger clean authority packet as
  if every oracle candidate had received it. That changed scores using law
  outside four frozen checklists. The ten judgments are preserved and excluded.
- The first evaluator-only correction fixed RB-01 through RB-04 but did not
  stop the same error in the two RB-05 judgments. Those two rows are preserved
  and superseded by the narrow version-2 RB-05 replacements.
- No candidate question, authority packet, aid, prompt, answer, label map,
  score weight, or model changed. The deviation is limited to replacing invalid
  judgments. Its effect is to restore the frozen checklist boundary.
