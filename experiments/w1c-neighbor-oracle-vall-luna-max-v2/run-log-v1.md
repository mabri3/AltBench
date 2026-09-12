# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison V2 — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-24 | V1 predecessor | 1 | Review preserved first Max attempt | Failed execution; excluded | n/a | One verifier answered, four timed out at 600 seconds, later calls were cancelled, and the runner did not retry `timed out` | V2 starts all calls fresh |
| 2026-08-24 | V2 design | 1 | Correct technical retry matching and Max execution bounds | Complete | n/a | Concurrency two; 1,200-second timeout; exact content inputs unchanged | no |
| 2026-08-24 | V2 preflight and freeze | 1 | Validate identity, source coverage, schedules, labels, and hashes | Passed | n/a | 195 frozen artifacts; 30 expected new calls; blind labels balanced 5/5 | no |
| 2026-08-24 | Max verifier calls, 10 cells | 1 | Run Luna Max verifier over every frozen draft and packet | 10 usable answers | no | `candidate-manifest-luna-max-v1.jsonl`; all schema-valid | no |
| 2026-08-24 | Max revision calls, 10 cells | 1 | Run Luna Max revision over every draft, packet, and fresh ledger | 10 usable finals | no | `candidate-manifest-luna-max-v1.jsonl`; 450-547 words | Three finals exceeded the 500-word instruction: 505, 536, and 547 words. They remained usable under the frozen rule. |
| 2026-08-24 | Paired judge calls, 10 cells | 1 | Blindly compare stored Medium with fresh Max | 10 schema-valid judgments | no | `judge-manifest-sol-paired-v1.jsonl`; Max labels A/B balanced 5/5 | no |
| 2026-08-24 | Automated analysis | 1 | Validate all cells and calculate paired results | Complete pending manual review | n/a | Max +7.71 mean aggregate; Max preferred 10/10 | no |
| 2026-08-24 | Manual review and reconciliation | 1 | Read all answers, ledgers, judgments, keys, and relevant sources | Complete | n/a | Two Max class corrections; final manual classes 4 Green, 2 Yellow, 4 Red | no |
| 2026-08-24 | Final repository verification | 1 | Revalidate frozen hashes through the analyzer, run preflight, tests, build, and diff check | Passed | n/a | Analyzer complete; preflight PASS; 167 pytest tests; frontend production build; `git diff --check` | no |

## Deviations from frozen protocol

V1 is a separate failed attempt and is not pooled. In V2, three non-empty Max
finals exceeded the 500-word instruction. The frozen usable-output rule
required scoring them without retry. No other frozen-protocol deviation
occurred.
