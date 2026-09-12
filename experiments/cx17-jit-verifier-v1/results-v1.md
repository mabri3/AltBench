# CX-17 JIT plus verifier paired experiment — Results, Version 1

Status: **complete; JIT-only leads; verifier does not advance**

## Decision

Do not advance this verifier. JIT-only is the observed quality leader at
`97.950`, compared with `97.075` for JIT plus verifier. The paired verifier
effect is `-0.875`. JIT-only won five of six questions.

The verifier repaired one material error on N3. It also created a new material
error on N4 and weakened the original CX-17 answer by reopening fixed facts.
It failed three of five frozen gates.

The five derived questions remain `experimental_coverage_only`. This is a
process result, not lawyer-reviewed legal truth.

## Integrity

- All `24/24` Luna Medium calls and `6/6` paired Sol Medium judgments completed
  on attempt 1.
- Candidate: `chatgpt / gpt-5.6-luna / medium` for map, JIT answer, verifier,
  and final revision.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Each judgment scored both answers in one call under balanced neutral labels.
- All maps were structurally valid. N1 had one preserved non-blocking warning:
  a source ID appeared in a fact-ID field.
- There were no missing answers, retries, replacements, or post-result
  exclusions.

## Absolute scores and deltas by dimension

Delta is `JIT plus verifier - JIT-only`.

| Dimension | JIT-only | JIT + verifier | Delta |
|---|---:|---:|---:|
| Weighted aggregate | **97.950** | 97.075 | **-0.875** |
| Legal accuracy | **97.333** | 95.667 | **-1.666** |
| Material issue coverage | **99.167** | 98.667 | **-0.500** |
| Practical usefulness/actionability | **97.833** | 96.667 | **-1.166** |
| Source support/traceability | 97.833 | 97.833 | **0.000** |
| Communication quality | **97.167** | 97.000 | **-0.167** |

The largest average loss was legal accuracy. Source support was unchanged in
the mean because N3's large source-support repair offset losses elsewhere.

## Absolute aggregate and paired delta by question

| Question | JIT-only | JIT + verifier | Delta | Leader |
|---|---:|---:|---:|---|
| CX-17 | **95.150** | 93.750 | -1.400 | JIT-only |
| CX17-N1 | **100.000** | 99.650 | -0.350 | JIT-only |
| CX17-N2 | **99.550** | 98.950 | -0.600 | JIT-only |
| CX17-N3 | 96.500 | **98.250** | +1.750 | Verifier |
| CX17-N4 | **96.600** | 92.700 | -3.900 | JIT-only |
| CX17-N5 | **99.900** | 99.150 | -0.750 | JIT-only |

## Per-question dimension deltas

| Question | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|
| CX-17 | -3 | 0 | -2 | 0 | -1 |
| CX17-N1 | 0 | 0 | -1 | -1 | 0 |
| CX17-N2 | -1 | 0 | -1 | 0 | -1 |
| CX17-N3 | **+3** | 0 | 0 | **+5** | +1 |
| CX17-N4 | **-8** | **-3** | -2 | **-3** | +1 |
| CX17-N5 | -1 | 0 | -1 | -1 | -1 |

## Required items, guards, and errors

- Net correct required-item change: `0`.
- New guard breaches: `0`.
- New material-error questions: `1` (`CX17-N4`).
- The N4 oral-confirmation item remained partial in both arms, but the
  verifier-guided answer added a new incorrect instruction about what the
  immediate notice must contain.
- N3 changed from one material error to no material error.

## Frozen gates

| Gate | Required | Observed | Result |
|---|---|---|---|
| Mean aggregate change | Positive | -0.875 | Fail |
| Question wins | At least 4 of 6 | 1 of 6 | Fail |
| New guard breach | None | None | Pass |
| New material error | None | N4 | Fail |
| Net correct-item loss | None | 0 | Pass |

## Cause analysis

### N3 repair

The JIT answer incorrectly suggested that 15 U.S.C. § 1681g(f)(5) could add
score-developer contact information to the creditor's adverse-action notice.
The verifier correctly distinguished the consumer-reporting-agency duty from
the creditor's § 1681m(a) duty. The final revision preserved the repair. This
is a verified source-to-answer correction.

### N4 treatment-caused error

The JIT answer said that, if reasons are given orally, the notice must disclose
the written-confirmation right. The verifier incorrectly called the placement
of that disclosure unresolved. The final revision then said it need not appear
in the immediate notice. The frozen reference and § 1002.9(a)(2)(ii) place the
disclosure in the selected reasons-on-request notice framework. This is a
supported verifier-application error that transferred into the final answer.

### CX-17 loss

The verifier reopened whether the stated numerical credit score could be an
excluded mortgage or automated-underwriting score even though the fixed facts
gave no such branch. It also foregrounded a small-volume oral-notice exception
without a supporting fact. The final answer preserved this new uncertainty.
This is a supported fixed-fact and relevance failure.

### Other questions

N1, N2, and N5 had no required-item or safety improvement. The verifier mostly
removed or added peripheral process language. Sol gave small losses for added
complexity, weaker precision, or less useful support. These cells support the
rival that the original JIT answers were already near the ceiling.

## Resources

| Stage | Calls | Summed recorded latency | Output words |
|---|---:|---:|---:|
| JIT maps | 6 | 424.730 s | 8,822 |
| JIT answers | 6 | 145.071 s | 3,122 |
| Verifier ledgers | 6 | 252.391 s | 1,859 |
| Verifier-guided revisions | 6 | 128.743 s | 2,810 |
| Paired Sol judgments | 6 | 392.652 s | Not reported as a comparable candidate output measure |

The verifier added 12 Luna calls and 381.134 seconds of summed candidate-call
latency. Relative to the shared JIT map-and-answer path, it doubled the Luna
call count and added about 66.9% summed candidate latency. Calls ran in
parallel, so summed latency is not wall-clock duration. Provider token counts
and monetary cost were unavailable and were not estimated.

## Limits

- One candidate model, one judge model, one sample per question, and one legal
  family were tested.
- Five of six questions are generated and not lawyer- or Opus-reviewed.
- The original JIT answers were very strong, leaving little upward headroom.
- The same Luna model made the map, answer, verifier ledger, and final revision.
  Correlated errors remain possible.
- This result does not test a deterministic verifier or an independent-model
  verifier.

## Next decision

Park this broad verifier prompt. Do not integrate it into the application.
The one positive mechanism is narrow: checking whether a cited provision
belongs to the correct actor and disclosure. A future experiment could test
only that check on fresh questions with known actor-boundary traps. It would
need separate authorization and new held-out questions.
