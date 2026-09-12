# Luna Map to Terra Final Adherence — Run Log, Version 1

Status: **complete**

| Date | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | no-call preflight | 0 | Freeze and validate | Pass: six exact cells, hashes, private separation, models, schemas, labels, and 12-call count. | No | `preflight-v1.json` | No |
| 2026-08-23 | `terra:account-purpose:final` | 1 | Terra final | Answered; 18,340.067 ms. | No | `run-v1/terra/account-purpose/attempt-1/` | No |
| 2026-08-23 | `terra:counteroffer-substitution:final` | 1 | Terra final | Answered; 27,809.134 ms. | No | `run-v1/terra/counteroffer-substitution/attempt-1/` | No |
| 2026-08-23 | `terra:fc18-future-route:final` | 1 | Terra final | Answered; 27,610.160 ms. | No | `run-v1/terra/fc18-future-route/attempt-1/` | No |
| 2026-08-23 | `terra:fc18-n2-parallel-duty:final` | 1 | Terra final | Answered; 28,140.814 ms. | No | `run-v1/terra/fc18-n2-parallel-duty/attempt-1/` | No |
| 2026-08-23 | `terra:fc18-n2-required-controls:final` | 1 | Terra final | Answered; 25,495.005 ms. | No | `run-v1/terra/fc18-n2-required-controls/attempt-1/` | No |
| 2026-08-23 | `terra:fc18-n1-scope:final` | 1 | Terra final | Answered; 22,197.610 ms. | No | `run-v1/terra/fc18-n1-scope/attempt-1/` | No |
| 2026-08-23 | `sol:account-purpose:paired` | 1 | Blind paired judgment | Complete; 81,636.878 ms; 29,464 reported tokens. | No | `run-v1/judge/account-purpose/attempt-1/` | No |
| 2026-08-23 | `sol:counteroffer-substitution:paired` | 1 | Blind paired judgment | Complete; 75,985.267 ms; 32,027 reported tokens. | No | `run-v1/judge/counteroffer-substitution/attempt-1/` | No |
| 2026-08-23 | `sol:fc18-future-route:paired` | 1 | Blind paired judgment | Complete; 56,159.243 ms; 34,036 reported tokens. | No | `run-v1/judge/fc18-future-route/attempt-1/` | No |
| 2026-08-23 | `sol:fc18-n2-parallel-duty:paired` | 1 | Blind paired judgment | Complete; 54,735.992 ms; 34,013 reported tokens. | No | `run-v1/judge/fc18-n2-parallel-duty/attempt-1/` | No |
| 2026-08-23 | `sol:fc18-n2-required-controls:paired` | 1 | Blind paired judgment | Complete; 82,603.017 ms; 35,054 reported tokens. | No | `run-v1/judge/fc18-n2-required-controls/attempt-1/` | No |
| 2026-08-23 | `sol:fc18-n1-scope:paired` | 1 | Blind paired judgment | Complete; 69,317.012 ms; 35,199 reported tokens. | No | `run-v1/judge/fc18-n1-scope/attempt-1/` | No |
| 2026-08-23 | complete manual review | 0 | Read six maps, 12 answers, six judgments, and target controls. | Judge findings accepted; primary hypothesis not supported. | No | `manual-review-v1.md` | No |

## Deviations from frozen protocol

None. All 12 fresh calls completed on attempt 1. No answer, judgment, map,
prompt, source, control, label, model, or schema was replaced.
