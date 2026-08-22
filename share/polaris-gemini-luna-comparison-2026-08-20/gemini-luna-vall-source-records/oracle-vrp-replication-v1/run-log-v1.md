# Oracle Rules-Plus-Playbook Replication — Run Log, Version 1

Status: **complete**

Entries are append-only. Failed setup versions remain under `preflight/`.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-19 | material review | 1 | Independent legal review | Repair required | yes, after repair | Missing or incomplete current rule branches and aids too close to tested answers | no |
| 2026-08-19 | material review | 2 | Review of repaired package | Pass for that version | later materials changed | Preserved as attempt 2 | no |
| 2026-08-19 | material review | 3 | Expanded review | Pass for that version | later materials changed | Preserved as attempt 3 | no |
| 2026-08-19 | material review | 4 | Review after further changes | Repair required | yes, after repair | Critical guards were absent from judge assembly; two private rules were too broad | no |
| 2026-08-19 | material review | 5 | Review after guard repair | Repair required | yes, after repair | RB-12 omitted the § 1002.4(d) written-disclosure form rule | no |
| 2026-08-19 | material review | 6 | Review after authority repair | Repair required | yes, after repair | RB-12 form wording and RB-15/RB-18 applicant facts needed correction | no |
| 2026-08-19 | material review | 7 | Review after fact repair | Repair required | yes, after repair | Deterministic RB-15 validator produced a false failure | no |
| 2026-08-19 | material review | 8 | Review of final package | Pass, no findings | n/a | Frozen output hash recorded | no |
| 2026-08-19 | deterministic gate | 1 | Coverage, law, leakage, and source validation | Pass: 40/40 items and 5/5 guards | n/a | `preflight/material-validation-v1.json` | no |
| 2026-08-19 | execution probes | 1 | Luna, Gemini, Sol Medium, and Sol High model/schema checks | 4/4 pass | n/a | `preflight/execution-probes-v1/manifest.jsonl` | no |
| 2026-08-19 | freeze | 1 | Freeze exact inputs, schedule, and hashes | Pass | n/a | `freeze-manifest-v1.json` | no |
| 2026-08-19 | Luna candidates | 1 | Draft, verifier, and revision calls | 65/65 usable | not needed | `candidate-manifest-luna-v1.jsonl` | no |
| 2026-08-19 | Gemini candidates | 1 | Draft, verifier, and revision calls | 65/65 usable | not needed | `candidate-manifest-gemini-v1.jsonl` | four usable wrapper deviations |
| 2026-08-19 | Luna primary judge | 1 | Blind Sol Medium six-way judgments | 5/5 complete | not needed | `judge-manifest-luna-v1.jsonl` | no |
| 2026-08-19 | Gemini primary judge | 1 | Blind Sol Medium six-way judgments | 5/5 complete | not needed | `judge-manifest-gemini-v1.jsonl` | no |
| 2026-08-19 | trigger decision | 1 | Compare pooled top two | Gap 0.635; Sol High not triggered | n/a | `analysis-v1.json` | no |
| 2026-08-19 | manual review | 1 | Read all 60 answers and ten judgments | Pass | n/a | `manual-review-v1.md` | no |

## Deviations from frozen protocol

Gemini returned four verifier outputs as a valid answer JSON object inside a
second answer wrapper. The runner preserved each raw output and unwrapped it
once under the frozen usable-output rule. The affected cells were RB-12 VALL,
RB-14 V, RB-15 VP, and RB-18 VR. No legal answer was regenerated or replaced.

There were no provider failures, retries, missing cells, model substitutions,
or scope changes. The Sol High judge was not run because its frozen trigger was
not met.
