# Wave 1C Luna denial handoff retest — Run Log, Version 1

Status: **complete**

Entries are append-only. Failed attempts remain preserved.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-21 08:26–08:31 PDT | Luna W1C-DENIAL | 1 | Nine-stage candidate flow | 9 answered calls; usable 314-word final; field gate passed | No quality retry | `candidate-manifest-luna-v1.jsonl` | Frozen count said 8; established flow has 9 |
| 2026-08-21 08:31 PDT | Sol blind judgment | 1 | Provider request | Failed before scoring: API rejected `uniqueItems` in schema | Yes, technical | `run-v1/judge/W1C-DENIAL/attempt-1/stderr.txt` | Mechanics failure |
| 2026-08-21 08:32–08:33 PDT | Sol blind judgment | 2 | Same prompt and mapping; schema keyword removed | Complete; retest preferred at 93.8 | No | `run-v1/judge/W1C-DENIAL/attempt-2/normalized.json` | Authorized frozen technical retry |

## Deviations from frozen protocol

The protocol's expected call count was wrong. Its listed stage sequence has
nine calls. Execution kept that exact sequence, so the causal treatment did
not change.

Judge attempt 1 produced no judgment. Attempt 2 removed only the unsupported
`uniqueItems` schema keyword. It did not change the question, answers, blind
mapping, authority, rubric, model, effort, or prompt.
