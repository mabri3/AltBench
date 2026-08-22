# Answerable-Now Verifier and Teaching-Aids Transfer — Results, Version 1

Status: **complete**

## Decision

`oracle:VALL` is the observed quality leader on the five new matters at
`96.790`. It also leads the combined nine-matter Luna/Gemini evidence at
`96.831`. The result supports VALL as the best all-around tested configuration,
but not as a consistent winner: its new-run lead over `oracle:VC` is only
`0.085`, and Gemini ranks `oracle:VALL` sixth.

This is a quality result. It is not an application-default decision. No fixed
`+2` gate or assumed cost penalty was applied.

## Integrity

- Models: `chatgpt/gpt-5.6-luna/medium` and
  `antigravity/gemini-3.7-flash-medium/medium`. DeepSeek was not run.
- Materials: five fixed questions; clean and oracle each covered `40/40`
  items; oracle text was copied exactly from clean; all three aids passed the
  independent legal-material gate before candidate calls.
- Candidate results: `210/210` usable outputs. One Gemini call returned a 429
  and succeeded on the allowed second attempt. One usable Gemini final was 518
  words; it was preserved and scored.
- Authoritative judgments: `10/10`. Ten first-pass judgments and two first-
  correction RB-05 judgments are preserved but excluded because of evaluator
  scope defects. Eight corrected judgments plus two narrow RB-05 replacements
  form the final result.
- Candidate answers were never edited, regenerated for quality, or replaced.
  All exact inputs and correction boundaries are hash-frozen.

## Absolute quality ranking — new matters

| Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | oracle:VALL | 96.790 | 97.7 | 95.9 | 96.8 | 96.9 | 96.1 |
| 2 | oracle:VC | 96.705 | 97.6 | 95.4 | 96.6 | 97.7 | 96.0 |
| 3 | oracle:V | 96.680 | 97.5 | 95.5 | 96.6 | 97.3 | 96.4 |
| 4 | oracle:VP | 96.640 | 97.3 | 95.8 | 97.1 | 96.6 | 95.9 |
| 5 | clean:VALL | 96.590 | 97.2 | 95.9 | 96.6 | 97.1 | 95.7 |
| 6 | oracle:VR | 96.485 | 97.1 | 95.4 | 96.7 | 97.3 | 95.7 |
| 7 | clean:VR | 96.335 | 96.7 | 95.6 | 96.6 | 96.9 | 95.7 |
| 8 | clean:VP | 95.880 | 96.8 | 94.0 | 96.2 | 97.0 | 95.5 |
| 9 | clean:V | 95.190 | 95.8 | 94.0 | 95.0 | 96.6 | 94.6 |
| 10 | clean:VC | 94.510 | 94.9 | 92.9 | 94.6 | 95.9 | 95.1 |

The leader has `3.210` points of headroom to 100. The first four scores are
separated by only `0.150`, so their order is fragile.

Pooled by aid across both doses: VALL `96.690`, VR `96.410`, VP `96.260`, V
`95.935`, and VC `95.608`. Pooled by authority dose: oracle `96.660` and clean
`95.701`.

## Consistency by model and matter

| Slice | Best configuration | Score |
|---|---|---:|
| Luna | oracle:VALL | 98.460 |
| Gemini | oracle:VP | 95.990 |
| RB-01 | oracle:VALL | 98.375 |
| RB-02 | oracle:V | 98.825 |
| RB-03 | oracle:VALL | 98.300 |
| RB-04 | oracle:VC | 95.700 |
| RB-05 | oracle:V | 96.825 |

`oracle:VALL` ranks first for Luna but sixth for Gemini. Its median cell rank is
4, and it is top two in only 4 of 10 cells. It therefore fails every machine
part of the predeclared consistency test. The manual repeated-material-error
check passes.

## Paired causal contrasts

| Contrast | Mean delta | Positive / negative / tie |
|---|---:|---:|
| clean:VR − clean:V | +1.145 | 7 / 3 / 0 |
| clean:VC − clean:V | -0.680 | 5 / 5 / 0 |
| clean:VP − clean:V | +0.690 | 8 / 1 / 1 |
| clean:VALL − clean:V | +1.400 | 8 / 2 / 0 |
| oracle:VR − oracle:V | -0.195 | 6 / 4 / 0 |
| oracle:VC − oracle:V | +0.025 | 5 / 5 / 0 |
| oracle:VP − oracle:V | -0.040 | 6 / 3 / 1 |
| oracle:VALL − oracle:V | +0.110 | 6 / 4 / 0 |

The aids help most with the larger clean packet. With narrow oracle authority,
the verifier alone already reaches `96.680`, leaving little room for an aid.
VALL is still the pooled aid leader, but its oracle-only causal gain over V is
only `0.110`.

## Required items and errors

| Configuration | Correct | Partial | Not addressed | Incorrect |
|---|---:|---:|---:|---:|
| clean:V | 69 | 9 | 2 | 0 |
| clean:VR | 73 | 5 | 2 | 0 |
| clean:VC | 68 | 10 | 2 | 0 |
| clean:VP | 70 | 7 | 3 | 0 |
| clean:VALL | 72 | 6 | 2 | 0 |
| oracle:V | 72 | 6 | 2 | 0 |
| oracle:VR | 71 | 7 | 2 | 0 |
| oracle:VC | 71 | 7 | 2 | 0 |
| oracle:VP | 72 | 6 | 2 | 0 |
| oracle:VALL | 73 | 5 | 2 | 0 |

The only material treatment-caused final defect was Luna RB-04 clean:VC's
wrong 25-month end date. It did not repeat. The dominant remaining errors were
omissions, not wrong legal conclusions. See `manual-review-v1.md` for every
loss and category.

## Combined result with the prior experiment

This synthesis uses 18 equally weighted Luna/Gemini model-question cells:
eight corrected neutral cells from the prior H1/H2/H3/H5 experiment and ten
new cells. DeepSeek is excluded, and no prior answer was rejudged.

| Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | oracle:VALL | 96.831 | 97.556 | 96.278 | 96.778 | 96.778 | 96.222 |
| 2 | oracle:V | 96.469 | 97.000 | 95.611 | 96.389 | 97.000 | 96.389 |
| 3 | oracle:VR | 96.431 | 96.833 | 96.056 | 96.778 | 97.000 | 94.611 |
| 4 | clean:VALL | 96.339 | 96.667 | 95.722 | 96.556 | 96.833 | 95.722 |
| 5 | oracle:VC | 96.067 | 96.722 | 94.778 | 96.278 | 96.778 | 95.833 |
| 6 | oracle:VP | 96.042 | 96.111 | 95.611 | 96.611 | 96.000 | 95.833 |
| 7 | clean:VR | 95.467 | 95.222 | 95.278 | 95.667 | 96.056 | 95.389 |
| 8 | clean:V | 95.456 | 95.278 | 95.278 | 95.722 | 96.167 | 94.833 |
| 9 | clean:VP | 95.386 | 95.111 | 94.722 | 96.056 | 96.222 | 95.278 |
| 10 | clean:VC | 95.053 | 95.333 | 93.833 | 95.444 | 95.667 | 95.556 |

`oracle:VALL` led the prior Luna/Gemini result at `96.882`, leads the new result
at `96.790`, and leads the combined result at `96.831`. This is the strongest
evidence for it. The remaining concern is within-experiment model instability,
not its average across the two experiments.

## Resources

- Candidate attempts: 211 for 210 usable outputs; 200 verifier/revision calls
  plus 10 shared drafts.
- Valid judge calls: 10. Excluded but preserved judge calls: 12. One neutral
  schema probe also ran.
- Summed candidate-call latency: about 66.8 minutes. Luna and Gemini ran in
  parallel, so this is not wall-clock time.
- Reported candidate tokens: 3.642 million input and 399,045 output, including
  drafts. These are incomplete because Luna's transport reported latency but
  not token counts.
- Clean condition input tokens reported by the transport: 2.131 million.
  Oracle: 1.408 million. These are descriptive only.
- Monetary cost was not reported by the selected transports.
- Artifact effort was material: five questions, four clean files, five oracle
  files, three aids, deterministic checks, seven independent material-review
  attempts, and evaluator corrections. This does not discount the quality
  ranking because no valid effort-quality tradeoff rule was defined.

## Why the answers behaved this way

- Supported: the oracle packet reduced search burden. Oracle pooled almost one
  point above clean and produced five of the top six exact configurations.
- Supported: VALL's aids are complementary on average. It led pooled aids and
  repaired more items than it lost in both doses.
- Supported: oracle authority also saturates the verifier. Oracle V was only
  `0.110` behind oracle VALL in the paired VALL contrast and only `0.110` below
  it in absolute aggregate.
- Supported: model-specific packets are plausible. Luna strongly preferred
  VALL; Gemini preferred VP and placed VALL sixth.
- Supported: several failures happen after verification. Ledgers often held a
  correct point that the 500-word final dropped.
- Supported: casebook analogy can drift. It caused one wrong date and one
  unsupported neighboring reason in Luna clean:VC.
- Contradicted: missing candidate law caused the scored answer errors. Both
  doses had complete `40/40` checklist coverage.

## Where the method went wrong

The candidate material gate worked. The first evaluator packet did not. A
single clean evaluation packet let the judge confuse its authority with the
candidate's narrower authority. The first correction was also too general for
RB-05. Both failures are preserved, excluded, and explained in the two
correction records.

Future dose experiments must preflight evaluator scope explicitly. The judge
must receive the exact scored universe and must not use law outside that
universe to score source support. If different candidate doses make that
impossible in one blind comparison, use dose-matched blind comparisons and a
separate calibrated cross-dose analysis.

## Limits

There are five new Regulation B matters, two models, one candidate repetition,
and one final judge per cell. The top four new configurations are separated by
0.150 points. This supports an observed ranking, not a stable universal order.
It does not test FCRA, other legal domains, application integration, or lawyer
acceptance.

## Next step

Run another oracle-only five-arm replication on new answerable matters with
Luna and Gemini. This removes the weak clean-versus-oracle interaction and
tests the unresolved aid and model interaction directly. Predeclare a second
independent judge only when the top two are within 0.5 points, and require both
judges to use the same checklist-only authority boundary.

Support for VALL: it remains first overall and no worse than top two in each
model. Falsification: another arm leads overall, or VALL again falls below top
two for Gemini. Do not build application integration or model-specific packet
routing yet.

