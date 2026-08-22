# Wave 1C v2: Combined Regulation B and FCRA VALL smoke — Run Log, Version 1

Status: **preflight**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20 | W1B-GATE | 1 | Check both validators, exact source coverage, and final independent review | Pass | No | `experiments/fcra-wave-1b-question-first-v5/` | No |
| 2026-08-20 | DESIGN | 1 | Fix three matters, VALL stages, default candidate, Sol Medium judge, schemas, retry rules, and 12-call schedule | Complete | No | `test-protocol-v1.md` | No |
| 2026-08-20 | FREEZE | 1 | Generate exact combined packets and freeze all input hashes | Pass; packet sizes 86,537, 102,837, and 91,532 characters | No | `freeze-manifest-v1.json`; `packets/` | No |
| 2026-08-20 | PREFLIGHT | 1 | Verify frozen hashes, model identities, question set, and call counts | Pass | No | `run_wave1c_v2.py --phase check` | No |
| 2026-08-20 | CANDIDATE | 1 | Run draft, verifier, and revision for all three matters | 9/9 answered; all wrappers valid; no retry | No | `run-v1/`; `run-manifest-v1.jsonl` | No |
| 2026-08-20 | JUDGE | 1 | Run one identity-free Sol Medium judgment per final answer | 3/3 complete; no retry | No | `run-v1/*/judge/`; `run-manifest-v1.jsonl` | No |
| 2026-08-20 | ANALYSIS | 1 | Compute quality, item, guard, selection, and resource facts | Complete; mean 81.917; 8 correct, 9 partial, 2 not addressed; 11 guards passed, 1 breached | No | `analysis-v1.json` | No |
| 2026-08-20 | MANUAL-REVIEW | 1 | Audit every draft, ledger, revision, judgment, and material source | Corpus-integrity pass; answer-reliability fail | No | `manual-review-v1.md`; `results-v1.md` | No |
| 2026-08-20 | FINAL-VERIFY | 1 | Recheck frozen hashes, JSON integrity, both Wave 1B validators, full Python suite, and frontend build | Pass; 139 tests and Vite build | No | `analysis-v1.json`; verification commands | No |

## Deviations from frozen protocol

None.
