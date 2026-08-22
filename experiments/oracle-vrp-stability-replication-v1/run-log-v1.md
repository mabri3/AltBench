# Oracle VRP Stability Replication — Run Log, Version 1

Status: **complete**

The JSONL manifests contain one append-only row for every started and completed
call. This table records the experiment-level sequence and all failures or
deviations.

| Date | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-19 | material validation | 1 | Deterministic source and separation gate | pass: 40/40 items and 5/5 guards | no | `preflight/material-validation-v1.json` | no |
| 2026-08-19 | independent material review | 1 | Sol High legal-material review | repair required: RB-21 voluntariness and authority gaps; RB-22 § 1002.5(c) gap | yes, before freeze | `preflight/independent-material-review-v1/attempt-1/` | no |
| 2026-08-19 | independent material review | 2 | Review after repair | repair required: RB-25 express-withdrawal authority gap; three minor findings | yes, before freeze | `preflight/independent-material-review-v1/attempt-2/` | no |
| 2026-08-19 | independent material review | 3 | Review after repair | pass with four minor repair findings | yes, before freeze | `preflight/independent-material-review-v1/attempt-3/` | no |
| 2026-08-19 | independent material review | 4 | Final review after repair | pass with no material or minor finding | no | `preflight/independent-material-review-v1/attempt-4/` | no |
| 2026-08-19 | execution probes | 1 | Luna, Gemini, Sol Medium, and Sol High endpoint/schema probes | 4/4 pass | no | `preflight/execution-probes-v1/manifest.jsonl` | no |
| 2026-08-19 | freeze | 1 | Freeze inputs, schedules, models, prompts, and blind maps | pass | no | `freeze-manifest-v1.json` | no |
| 2026-08-19 | Luna candidates | 1 | 65 draft/verifier/revision calls | 65/65 usable; one nested wrapper | no | `candidate-manifest-luna-v1.jsonl` | no |
| 2026-08-19 | Gemini candidates | 1 | 65 draft/verifier/revision calls | 65/65 usable; seven nested wrappers | no | `candidate-manifest-gemini-v1.jsonl` | no |
| 2026-08-19 | primary judgments | 1 | Ten blind Sol Medium cells | 10/10 complete; no error | no | `judge-manifest-luna-v1.jsonl`, `judge-manifest-gemini-v1.jsonl` | no |
| 2026-08-19 | second-judge trigger | 1 | Check primary top-two gap | triggered at 0.405, which is at most 0.5 | no | `analysis-v1.json` | no |
| 2026-08-19 | second-judge runner | 1 | Add mechanics-only command for frozen Sol High rule | helper created; all frozen inputs and hashes rechecked | n/a | `run_second_judge_v1.py` | yes |
| 2026-08-19 | second judgments | 1 | Ten blind Sol High cells with separate maps | 10/10 complete; no error | no | `judge-manifest-second-luna-v1.jsonl`, `judge-manifest-second-gemini-v1.jsonl` | no |
| 2026-08-19 | analysis and manual review | 1 | Reconcile calls, hashes, scores, item states, and findings | complete and valid | no | `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md` | no |

## Deviations from frozen protocol

The protocol required a Sol High second judgment when the primary gap was at
most `0.5`. The freeze included the second judge model, effort, prompts, schema,
and separate label maps. However, the frozen base runner did not expose a
second-judge command.

After the trigger, a mechanics-only helper was added to execute the frozen
rule. It used only frozen candidate answers, model, effort, prompts, schema,
and second label maps. It checked base frozen hashes before each call. It did
not change candidate materials, answers, prompts, controls, mappings, or the
primary judgments.

Helper SHA-256:
`f73cd5b77169d5a0d514853c17b7b81cd09f284851a75c9b3dcba4d2eaba6b69`.

This is a reproducibility and process defect. It is not a treatment change.
Future frozen runners must expose every pre-registered judgment phase before
candidate execution.
