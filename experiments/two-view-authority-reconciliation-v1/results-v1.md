# Two-View Authority Reconciliation V1 — Results

Status: **complete; exact mechanism parked**

## Bottom line

The two-view reconciliation loop did not improve the legal result. It scored
6/8 correct, compared with 7/8 for the frozen full-history answers. Terra's
correct full-history answer became wrong after reconciliation.

| Model | FC18 full view | FC18 clean view | FC18 reconciled | Logic reconciled |
|---|---|---|---|---|
| Luna Medium | Correct | Correct | Correct | Correct |
| Terra Medium | Correct | Wrong | Wrong | Correct |
| DeepSeek V4 Flash | Wrong | Wrong | Wrong | Correct |
| Kimi K3 | Correct | Correct | Correct | Correct |

## Absolute categorical quality

| Configuration | FC18 | Logic control | Combined |
|---|---:|---:|---:|
| Frozen full-history answers | 3/4 | 4/4 | 7/8 (87.5%) |
| Frozen clean-state answers | 2/4 | 4/4 | 6/8 (75.0%) |
| Two-view reconciliation | 2/4 | 4/4 | 6/8 (75.0%) |

From the full-history baseline, reconciliation produced six
correct-to-correct transitions, zero repairs, one incorrect-to-incorrect
transition, and one correct-to-incorrect regression. It reproduced the same
categorical result vector as the clean-state answers.

## What happened

Terra saw the conflict and copied the exact subsection (f)(2) sentence. It
still selected the narrow reading that direct collection is not one of the
acts listed in subsection (f)(1). DeepSeek independently checked two agreeing
views and made the same legal application error again.

The treatment therefore reached the point of failure but did not correct it:

1. The exact authority was present.
2. The models selected and quoted the operative sentence.
3. They identified the current owner and proposed direct collection.
4. Terra identified the disagreement.
5. Terra and DeepSeek still assigned the wrong legal effect to subsection
   (f)(2).

This supports a recurring model-dependent legal application failure. It
contradicts missing history, actor conflation, missing source selection, or
failure to notice the conflict as sufficient explanations in these calls.

## Control and fork behavior

All four closed-text controls remained correct. The loop did not default to
prohibition. All eight transfer or return decisions were also correct.

No model returned a fork. That was appropriate because both source packets
resolved the tested questions. The problem was not fork overuse. It was the
wrong resolution of the legal conflict.

## Decision

The exact same-model reconciliation prompt fails its frozen gate and is
parked. Do not add it to the AltBench application or repeat it unchanged.

The result does not disprove all two-view systems. It shows that giving the
same model both views and telling it to audit the exact authority is not enough
when that model already assigns the wrong effect to the operative sentence.

A next discriminating test, if authorized, would be a small Terra-only label-
swap replay. It would distinguish View A anchoring from the legal
interpretation failure. A broader next mechanism would need genuinely new
legal information or an independent model family, not another same-model
reflection pass.

## Integrity and resources

- Eight of eight reconciliation calls returned usable structured output.
- Every call completed on attempt 1. No technical retry ran.
- The 16 first-view answers were reused byte-for-byte from their hash-frozen
  manifest. No new first-view or judge call ran.
- Candidate context excluded the private oracle, lawyer conclusion, scores,
  guards, and prior reviews.
- Seven of eight quote sets passed the strict contiguous-source matcher.
- Summed call latency was 203.532 seconds; mean latency was 25.441 seconds.
  Calls ran concurrently.
- DeepSeek and Kimi reported 26,524 total tokens. ChatGPT usage was unavailable.
- The eight outputs contained about 2,640 words.

See `analysis-v1.json` for all cells and `manual-review-v1.md` for the exact
error trace.
