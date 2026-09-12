# W1C Counteroffer N4 Adaptive Counterargument Loop — Run Log v1

Status: **complete**

The append-only call-level record is `candidate-manifest-v1.jsonl`; the judge
record is `judge-manifest-sol-four-way-v1.jsonl`. All 25 logical calls used
attempt 1. No failed or replacement attempt occurred.

| Cell | Iterations | Completion | Calls | Summed latency | Final artifact | Deviation |
|---|---:|---|---:|---:|---|---|
| medium:adaptive | 6 | normal | 6 | 296.6 s | `run-v1/candidate/medium/adaptive/final-answer.md` | none |
| medium:counterargument | 6 | normal; exhaustion gate passed | 6 | 260.5 s | `run-v1/candidate/medium/counterargument/final-answer.md` | none |
| max:adaptive | 6 | normal | 6 | 896.3 s | `run-v1/candidate/max/adaptive/final-answer.md` | none |
| max:counterargument | 6 | normal; exhaustion gate passed | 6 | 1,198.7 s | `run-v1/candidate/max/counterargument/final-answer.md` | none |
| Sol Medium four-way judge | 1 | complete | 1 | 154.5 s | `run-v1/judge/attempt-1/judgment-normalized.json` | none |

## Deviations

None. The candidate calls ran concurrently as authorized. All cells stopped at
the frozen minimum after satisfying their applicable completion gate; the
20-iteration ceiling remained available but unused.
