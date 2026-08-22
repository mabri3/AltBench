# Polaris Raw Regulation B Baseline — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-19 | authorization | 1 | User directed sequential no-packet Polaris answers and scoring. | accepted | n/a | `origin-v1.md` | no |
| 2026-08-19 | credential check | 1 | Check allowlisted process and PlayMaker external `.env` without reading or logging a value. | blocked: `POLARIS_API_KEY` unavailable | yes, after user configures key | `/Users/bharris/Programs/PlayMaker/.env` | no |
| 2026-08-19 | credential check | 2 | Recheck only whether the allowlisted value is available after user update. | pass | no | value not printed or persisted | no |
| 2026-08-19 | Polaris endpoint probe | 1 | One plain-text health call to the exact fixed provider endpoint. | pass: non-empty text | no | `preflight/probe-v1.json` | no |
| 2026-08-19 | Sol Medium schema probe | 1 | One isolated single-candidate scoring call. | pass | no | `preflight/judge-probe/` | no |
| 2026-08-20 | RB-01 and RB-02 | 1 | Original strict sequential execution. | both candidates and judgments complete | no | `run-v1/RB-01/`, `run-v1/RB-02/` | no |
| 2026-08-20 | scheduling | 1 | User first authorized candidate work while Sol scores, then authorized at most two simultaneous Polaris calls. | accepted | n/a | `execution-amendment-v1.md` | yes: scheduling only |
| 2026-08-20 | RB-03 | 1 | Original runner began the next candidate before the scheduling switch stopped it. | interrupted before provider text returned | yes: user-authorized clean recovery | preserved started record | yes: mechanics recovery |
| 2026-08-20 | RB-03 through RB-25 | recovery and first attempts | Resumed with at most two Polaris calls while one Sol judgment ran. | 18/18 remaining candidates and judgments complete; no provider or judge error | no | `candidate-manifest-v1.jsonl`; `judge-manifest-v1.jsonl`; `run-v1/` | authorized scheduling only |
| 2026-08-20 | analysis and manual review | 1 | Reconciled all cells and reviewed all material and guard findings. | Complete; aggregate 63.33; one RB-10 guard breach | no | `analysis-v1.json`; `manual-review-v1.md`; `results-v1.md` | no |

## Deviations from frozen protocol

The user authorized a scheduling-only amendment after RB-01 and RB-02. The
remaining run permits two concurrent Polaris candidates and one concurrent Sol
judge. RB-03 attempt 1 was interrupted without output during the switch and may
be recovered once. See `execution-amendment-v1.md`.
