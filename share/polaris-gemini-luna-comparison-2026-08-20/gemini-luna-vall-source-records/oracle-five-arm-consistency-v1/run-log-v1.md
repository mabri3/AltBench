# Oracle Five-Arm Consistency Replication — Run Log, Version 1

Status: **complete**

## Pre-call freeze correction

- The first generated manifest exposed stale status labels that still said
  “ready to freeze.” No candidate or judge call had started.
- The status labels and freeze script were corrected, and the manifest was
  regenerated before execution. The final manifest is the only candidate-run
  freeze. No question, authority, aid, prompt, model, schedule, or decision
  rule changed in this correction.

## Events

| Date | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-19 | Materials | 1 | Independent review | Repair required: RB-10 authority gap and overbroad prompts | Yes, before freeze | `preflight/independent-material-review-v1/attempt-1/` | No |
| 2026-08-19 | Materials | 2 | Independent review after repair | Pass; no material or minor findings | Not needed | `preflight/independent-material-review-v1/attempt-2/` | No |
| 2026-08-19 | Execution probes | 1 | Luna, Gemini, Sol Medium, Sol High schemas and identities | 4/4 pass | Not needed | `preflight/execution-probes-v1/` | No |
| 2026-08-19 | Freeze | Final | Hash and schedule freeze | 110 candidate calls and balanced judges frozen | No | `freeze-manifest-v1.json` | No |
| 2026-08-19 | Luna candidates | 1 | 55 candidate cells | 55 usable answers | Not needed | `candidate-manifest-luna-v1.jsonl` | No |
| 2026-08-19 | Gemini candidates except noted retry | 1 | 55 unique candidate cells | 54 first-attempt answers plus the later recovered cell | As frozen | `candidate-manifest-gemini-v1.jsonl` | No |
| 2026-08-19 | Gemini RB-06 oracle:VC revision | 1 | Provider call | Network connection error; no usable output | Yes | Preserved provider-error row and attempt directory | No |
| 2026-08-19 | Gemini RB-06 oracle:VC revision | 2 | Exact-input retry | Usable answer | Not needed | `run-v1/gemini/RB-06/oracle/VC/revision/attempt-2/` | No |
| 2026-08-19 | Primary judges | 1 | Ten blind Sol Medium judgments | 10/10 complete | Not needed | `judge-manifest-{luna,gemini}-v1.jsonl` | No |
| 2026-08-19 | Analysis trigger | 1 | Primary pooled top-two gap check | 0.305; second judge required | Required | `analysis-v1.json` | No |
| 2026-08-19 | Second judges | 1 | Ten fresh blind Sol High judgments | 10/10 complete | Not needed | `judge-manifest-second-{luna,gemini}-v1.jsonl` | No |
| 2026-08-19 | Final analysis | 1 | Absolute, dimension, model, item, paired, and cumulative analysis | Complete | Not needed | `analysis-v1.json` | No |
| 2026-08-19 | Manual review | 1 | All profiles and all flagged cells | Complete; VALL gate failed | Not needed | `manual-review-v1.md` | No |

## Deviations from frozen protocol

None.

The only failed model call was retried under the frozen technical retry rule.
The required second judge was run because the frozen 0.5-point trigger fired.
No output was replaced for quality, and no post-freeze candidate input changed.
