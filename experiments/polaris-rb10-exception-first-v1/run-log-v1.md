# Polaris RB-10 Exception-First Verifier — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20 | preflight | 1 | Reused RB-10 material gate, checked candidate/evaluator separation, model access, paths, hashes, labels, schemas, and call counts. | Passed; ready to freeze. | No | `freeze-manifest-v1.json` | No |
| 2026-08-20 | candidate batch | 1 | Ran six paired VALL flows with at most two Polaris calls active. | Six final answers completed; four of six verifier ledgers usable. | Per frozen rule | `candidate-manifest-v1.jsonl`, `run-v1/` | No |
| 2026-08-20 | r1 ordinary verifier | 1 | Polaris verifier call. | Timed out; retry 2 answered. | Yes | Candidate manifest and raw attempt record. | No |
| 2026-08-20 | r1 exception-first revision | 1 | Polaris revision call. | Timed out; retry 2 answered. | Yes | Candidate manifest and raw attempt record. | No |
| 2026-08-20 | r2 both verifiers | 1 | Both Polaris verifier calls. | Both timed out; treatment retry answered; ordinary retry also timed out. | Yes, then exhausted | Candidate manifest and raw attempt records. | No; ordinary used frozen degraded path. |
| 2026-08-20 | r3 exception-first verifier | 1–2 | Polaris verifier call and retry. | Both timed out. | Exhausted | Candidate manifest and raw attempt records. | No; treatment used frozen degraded path. |
| 2026-08-20 | r3 exception-first revision | 1 | Polaris revision call. | Timed out; retry 2 answered. | Yes | Candidate manifest and raw attempt record. | No |
| 2026-08-20 | judge batch | 1 | Ran three sequential blind Sol Medium paired judgments. | Three completed; no judge retry. | No | `judge-manifest-v1.jsonl`, `run-v1/*/judge/` | No |
| 2026-08-20 | frozen analyzer | 1 | Ran the frozen analyzer. | It incorrectly rejected two permitted degraded-verifier cells. | No | Preserved terminal error; `analyze_experiment_v1.py` | Yes; analysis-only bug. |
| 2026-08-20 | integrity correction | 1 | Applied protocol's explicit degraded-verifier rule. | Analysis completed; no answer, score, item state, or finding changed. | No | `correct_analysis_integrity_v1.py`, `analysis-v1.json` | Analysis classification only. |

## Deviations from frozen protocol

The frozen analyzer required all six verifier stages to answer, contrary to the
frozen degraded-verifier rule. The separate correction applies that rule and
changes only integrity classification. It does not alter model outputs,
judgments, scores, item states, or the decision gates.
