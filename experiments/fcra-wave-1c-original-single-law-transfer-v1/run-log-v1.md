# Wave 1C original and single-law transfer — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-21 | FCRA-AN-01 review | 1 | Independent issue map and material review | Fail: score definition and operational values were not fixed; packet imported another law and unsupported content | Yes | `preflight/fcra-an-01-review/review-result.json` | No |
| 2026-08-21 | FCRA-AN-01 review | 2 | Focused review after question and packet repair | Fail: circular release gate, electronic-delivery boundary, and multiple-source ambiguity | Yes | `preflight/fcra-an-01-review-v2/review-result.json` | No |
| 2026-08-21 | FCRA-AN-01 review | 3 | Focused review after second repair | Fail: unsupported electronic-consent condition and overbroad multiple-source wording | Yes | `preflight/fcra-an-01-review-v3/review-result.json` | No |
| 2026-08-21 | FCRA-AN-01 review | 4 | Focused review after third repair | Pass: Answerable Now; source complete; candidate and evaluator aligned; 9/9 items and 4/4 guards supported | N/A | `preflight/fcra-an-01-review-v4/review-result.json` | No |
| 2026-08-21 | Luna candidate lane | 1 | Run four frozen questions | 34/34 calls answered; 4/4 final answers usable; no retries | `candidate-manifest-luna-v1.jsonl`, `run-v1/luna/` | No |
| 2026-08-21 | Gemini candidate lane | 1 | Run four frozen questions | 34/34 calls answered; 4/4 final answers usable; no retries | `candidate-manifest-gemini-v1.jsonl`, `run-v1/gemini/` | No |
| 2026-08-21 | W1C-DENIAL judge | 1 | Blind Sol Medium score | Gemini 90.30; Luna 82.20 | `run-v1/judge/W1C-DENIAL/attempt-1/` | No |
| 2026-08-21 | W1C-ACCOUNT judge | 1 | Blind Sol Medium score | Luna 93.00; Gemini 88.15 | `run-v1/judge/W1C-ACCOUNT/attempt-1/` | No |
| 2026-08-21 | RB-02 judge | 1 | Blind Sol Medium score | Luna 90.95; Gemini 82.90 | `run-v1/judge/RB-02/attempt-1/` | No |
| 2026-08-21 | FCRA-AN-01 judge | 1 | Blind Sol Medium score | Luna 97.85; Gemini 93.80 | `run-v1/judge/FCRA-AN-01/attempt-1/` | No |

## Deviations from frozen protocol

No execution deviation. Post-run manual review found a preflight limitation:
the candidate Regulation B packets included § 1002.12 teaching content, but
the judge authority packets did not. This affects interpretation of related
source-support penalties; it did not change or rerun any score.
