# Polaris VALL Regulation B Comparison — Results, Version 1

Status: **complete with three degraded verifier cells**

## Decision

**Use VALL, not Raw, as the Polaris experiment flow.** VALL scored 86.31 versus
64.36 for Raw in the blind paired reviews. It won 19 of 20 matters. The mean
gain was 21.95 points.

Do not call the flow reliable or ready for ordinary lawyer use yet. VALL left
four answers below 80 and repeated Raw's critical RB-10 age-scoring error.
This result selects the better flow. It does not approve an application
default.

## Integrity

- Exact raw drafts: 20/20.
- VALL final revisions: 20/20 usable.
- Paired Sol Medium judgments: 20/20 complete.
- Verifier ledgers: 17/20 usable. RB-12, RB-15, and RB-19 used the frozen
  degraded path after both verifier attempts timed out.
- Polaris stage attempts: 49 for 40 planned stages. Twelve attempts timed out
  across nine stage cells. Every allowed retry is preserved.
- Requested answer JSON shape: 0/37 usable Polaris stage outputs. All non-empty
  prose was preserved under the frozen rule.
- No answer or score was replaced.
- A scheduling-only helper let one Sol score completed pairs while the two
  Polaris slots continued. It changed no frozen input or score rule.
- The analysis integrity correction applies the protocol's degraded-verifier
  rule. It changes no measured result.

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Polaris VALL | **86.31** | 88.50 | 90.70 | 86.45 | 80.60 | 77.05 |
| Polaris Raw | 64.36 | 66.75 | 65.80 | 66.25 | 53.45 | 66.20 |

VALL improved every mean dimension. Its largest dimension gain was source
support, +27.15. Communication improved least, +10.85, and remained VALL's
weakest dimension because answers were long and carried stale or irrelevant
citations.

## Paired contrast

- Mean VALL-minus-Raw gain: **+21.947**.
- 95% paired t interval: **+14.490 to +29.405**.
- Median gain: +19.650.
- Range: -1.000 to +53.550.
- Matter result: 19 VALL wins, 0 ties, 1 Raw win.
- Fraction of Raw's remaining 100-point headroom recovered: 61.6%.

| Family | Raw | VALL | Gain |
|---|---:|---:|---:|
| RB-01–RB-05 | 66.22 | 91.30 | +25.08 |
| RB-06–RB-10 | 45.83 | 76.73 | +30.90 |
| RB-12/14/15/18/19 | 68.14 | 86.84 | +18.70 |
| RB-21–RB-25 | 77.26 | 90.37 | +13.11 |

## Important matter results

| Matter | Raw | VALL | Gain | Meaning |
|---|---:|---:|---:|---|
| RB-07 | 40.55 | 94.10 | +53.55 | Large repair of protected-income analysis. |
| RB-21 | 57.30 | 97.35 | +40.05 | Large self-test privilege repair. |
| RB-12 | 31.50 | 78.15 | +46.65 | Large gain, but still below 80. |
| RB-10 | 55.90 | 62.90 | +7.00 | Same critical age-scoring error remains. |
| RB-19 | 81.15 | 82.00 | +0.85 | Nearly flat. |
| RB-22 | 85.60 | 84.60 | -1.00 | Small loss from fact overstatement and traceability. |

The other below-80 VALL matters were RB-06 at 65.85 and RB-08 at 73.65.

## Required items and critical errors

VALL repaired 58 required items to correct: 41 from partial, 11 from not
addressed, and 6 from incorrect. No correct Raw item became worse. One item
remained incorrect: RB-10's conditional permission for predictive age scoring.

The RB-10 verifier misread complete authority and the revision preserved the
error. This rules out missing packet coverage as the cause for that failure.
See `manual-review-v1.md` for all transitions and the root-cause review.

## Resource measurements

- Polaris attempts: 49, including 12 timed-out attempts.
- Reported tokens for 37 usable stage outputs: 848,333 input, 276,457 output,
  and 1,124,790 total.
- Aggregate Polaris attempt latency: 4,783.9 seconds. Calls overlapped, so this
  is not wall-clock time.
- Paired Sol latency: 1,214.4 seconds total.
- Mean answer length: Raw 1,285.6 words; VALL 1,493.95 words.
- Monetary cost: not exposed and unknown.

These facts do not discount the legal-quality leader. They do show that the
current VALL flow is slow, token-heavy, and unreliable at the verifier stage.

## What caused the result

Complete authority and teaching aids are the supported cause of much of the
quality gain because the exact same raw answer was the draft in each pair.
The added verifier and revision calls are bundled with that context, so this
test cannot separate packet value from two-pass value.

The RB-10 failure was model application, not source coverage. The verifier saw
the rule but created a false categorical prohibition. The repeated stale-index
warning and internal links come from the brain-scoped Polaris behavior, not
the AltBench packet.

## Where the method went wrong

The frozen analyzer required 20 usable verifier ledgers even though the frozen
protocol explicitly permits revision after verifier failure. A recorded
post-run integrity correction applied the protocol. No measured value changed.

The user-authorized live scheduling helper was added after freeze. It only
overlapped one Sol call with the frozen two-slot Polaris runner. This is a
documented scheduling deviation, not an input deviation.

## Limits

This is one Polaris candidate sample and one paired judge sample per matter.
It does not prove candidate or judge stability. The 20 synthetic matters are
previously exposed. They do not prove new-matter generalization. VALL changed
both context and process, so this run selects the bundle but does not isolate
which component caused each gain.

## Next step

Run one small RB-10 correction test before broader integration:

1. Keep the exact raw draft, packet, model, and revision prompt.
2. Compare ordinary VALL with one narrow verifier instruction that requires
   Polaris to state conditional permissions before stating prohibitions.
3. Run three fresh repetitions per arm.
4. Keep the change only if all three corrected answers clear the age-scoring
   guard and ordinary VALL does not, with no new required-item loss.

Do not run another broad 20-matter packet tournament. Do not build routing.
After RB-10 clears, bridge this single VALL flow into the local browser and run
the five-matter working-system gate in `SOLO_TESTING_PLAN.md`.

