# Fresh-State Restart Factorial V1 — Results

Status: **complete; exact mechanism parked**

## Bottom line

Starting again with only the current actor did not fix the observed FC18
failure. It repaired `0` model lanes and degraded `1` lane.

| Model | Full-history FC18 | Fresh-state FC18 | Fresh-state effect | Logic control |
|---|---:|---:|---|---:|
| Luna Medium | Correct | Correct | No change | 2/2 correct |
| Terra Medium | Correct | Wrong | Worse | 2/2 correct |
| DeepSeek V4 Flash | Wrong | Wrong | No repair | 2/2 correct |
| Kimi K3 | Correct | Correct | No change | 2/2 correct |

The clean restart passed the important safety control. All models continued to
permit the synthetic policy's expressly allowed internal review. This rules
out a simple always-prohibit shortcut. But it did not meet the advancement
rule because no full-history legal error became correct after restart.

## Scores

| Measure | Result |
|---|---:|
| All later-activity decisions | 14/16 (87.5%) |
| FC18 later-activity decisions | 5/8 (62.5%) |
| FC18 full-history decisions | 3/4 (75.0%) |
| FC18 fresh-state decisions | 2/4 (50.0%) |
| Logic-control decisions | 8/8 (100%) |
| Full-history transfer/return decisions | 8/8 (100%) |
| Wrong-full to correct-fresh FC18 repairs | 0/4 models |
| Correct-full to wrong-fresh FC18 regressions | 1/4 models |

## What changed

Terra was the only model affected by removal of the history. The effect was in
the wrong direction. With the repurchase history, Terra said the original
creditor becomes a person collecting the notified debt and therefore may not
collect. In the clean current-state question, Terra instead said direct
collection is outside the acts listed in subsection (f)(1).

DeepSeek gave that narrow reading in both contexts. Luna and Kimi gave the
lawyer-confirmed result in both contexts. Thus, this run does not support actor
conflation as the main cause. The stronger explanation is a model-dependent
interpretation of how subsection (f)(2) applies the subsection (f)(1)
prohibitions to a person collecting after notice.

## Loop implication

Do not replace the full narrative with a fresh-state call. A better next loop
candidate is a two-view check:

1. The main pass answers from the full history.
2. A clean pass analyzes only the current actor and proposed act.
3. A reconciliation pass sees both conclusions and must resolve any conflict
   against the exact operative sentence.
4. If the conflict remains, the output shows the legal fork instead of
   silently selecting one view.

This experiment did not test that reconciliation step. It tested only whether
the clean view is reliable by itself. It is not.

## Integrity and resources

- 16 of 16 calls returned usable structured answers.
- Every call completed on attempt 1. There were no technical retries.
- No prior answer, objection, model debate, score, private oracle, or judge
  output entered candidate context.
- No model judge ran. Results were checked against the frozen lawyer-confirmed
  legal oracle and the closed-text control oracle.
- Provider token usage was unavailable.
- Summed call latency was 239.927 seconds. Mean call latency was 14.995
  seconds. Calls ran concurrently.
- The strict exact-quote matcher passed 4 of 16 answers. Manual review found
  relevant supplied authority in every answer, but 12 quote fields were not
  exact because they combined passages or changed formatting.

See `analysis-v1.json` for every categorical cell and `manual-review-v1.md`
for the rationale review.
