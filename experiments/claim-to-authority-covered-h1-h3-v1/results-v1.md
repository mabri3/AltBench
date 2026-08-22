# Covered H1-H3 Claim-to-Authority Replication — Results

Status: **complete; fails the replication screen**

## Result

H1, H2, and H3 had full rule coverage in the supplied packet. H4 did not and
was excluded before calls.

The claim verifier did not replicate the H5 lift. It reached `64/69` correct
items, gained only `+0.21` points on average, and improved `5/9` cells. The
frozen screen required `67/69`, `+2.00`, and `6/9`.

Do not integrate this mechanism into the application. Keep the experiment
artifacts, but park this version of the mechanism.

## Cell results

| Model | Question | S0 | Verifier | Change | Preferred | Correct items, S0 → V |
|---|---|---:|---:|---:|---|---:|
| Luna | H1 | `90.40` | `95.25` | `+4.85` | V | `6/8 → 7/8` |
| Luna | H2 | `98.55` | `97.10` | `-1.45` | S0 | `6/6 → 6/6` |
| Luna | H3 | `98.25` | `94.25` | `-4.00` | S0 | `9/9 → 8/9` |
| Gemini | H1 | `95.60` | `96.65` | `+1.05` | V | `6/8 → 7/8` |
| Gemini | H2 | `98.15` | `98.60` | `+0.45` | V | `6/6 → 6/6` |
| Gemini | H3 | `97.85` | `97.75` | `-0.10` | Tie | `9/9 → 9/9` |
| DeepSeek | H1 | `93.05` | `94.40` | `+1.35` | V | `6/8 → 7/8` |
| DeepSeek | H2 | `86.35` | `87.90` | `+1.55` | V | `5/6 → 5/6` |
| DeepSeek | H3 | `95.50` | `93.65` | `-1.85` | S0 | `8/9 → 9/9` |
| **Mean / total** | | **`94.86`** | **`95.06`** | **`+0.21`** | **V 5; S0 3; tie 1** | **`61/69 → 64/69`** |

## By model

| Model | Mean change | Correct items, S0 → V | Blind preferences |
|---|---:|---:|---|
| Luna | `-0.20` | `21/23 → 21/23` | V 1; S0 2 |
| Gemini | `+0.47` | `21/23 → 22/23` | V 2; tie 1 |
| DeepSeek | `+0.35` | `19/23 → 21/23` | V 2; S0 1 |

## By question

| Question | Mean change | Correct items, S0 → V |
|---|---:|---:|
| H1 | `+2.42` | `18/24 → 21/24` |
| H2 | `+0.18` | `17/18 → 17/18` |
| H3 | `-1.98` | `26/27 → 26/27` |

H3 shows the main reliability problem. The verifier repaired DeepSeek's
acceptance/use items, but it caused Luna to reopen the same fixed facts and
lose one correct item.

## Frozen gates

| Gate | Required | Observed | Result |
|---|---:|---:|---|
| Final required items correct | at least `67/69` | `64/69` | Fail |
| Mean aggregate gain | at least `+2.00` | `+0.21` | Fail |
| Positive cells | at least `6/9` | `5/9` | Fail |
| DeepSeek H3 issues 4, 5, and 6 | All correct | All correct | Pass |
| Repeated new material incorrect rule | None | None exact | Pass |

## Main errors

- Luna H1 omitted the creditor's 30-day period to provide requested reasons.
- Luna H3 reopened fixed acceptance/use facts and stated an incorrect oral-
  reasons rule.
- Gemini H1 omitted the requested record-control action.
- DeepSeek H1 omitted contact details from the optional reasons procedure.
- DeepSeek H2 kept an over-narrow future application and notice trigger.
- DeepSeek H3 added unsupported statutory-damages language.
- DeepSeek H1 and H2 exceeded 500 words.

These are three mechanism failures: incomplete ledger coverage, failure to
apply fixed facts, and new unsupported material during revision.

## Cost

| Arm | Calls per cell | Mean final words | Mean candidate latency | Mean input tokens, reporting lanes | Mean output tokens, reporting lanes |
|---|---:|---:|---:|---:|---:|
| S0 | `1.00` | `392.8` | `16.315 s` | `18,755` | `1,833` |
| Verifier | `2.11` attempts | `417.7` | `43.004 s` | `37,569` | `3,770` |

The verifier used about `2.6×` latency, `2.0×` reported input tokens, and
`2.1×` reported output tokens. Its final answers were `6.3%` longer. The
latency and call count include the one DeepSeek provider timeout. No provider
reported cost.

## Integrity

- Coverage was checked before calls: H1 `8/8`, H2 `6/6`, H3 `9/9`.
- Completed 18 usable candidate outputs and nine blind Sol Medium judgments.
- DeepSeek H2 had one read timeout; the allowed retry succeeded.
- The first nine judge requests failed because the temporary schema contained
  an unsupported keyword. The corrected requests all succeeded. No failed
  request produced a judgment.
- No repository application code changed. No Opus call occurred.
