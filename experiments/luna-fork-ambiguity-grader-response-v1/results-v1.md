# Luna Medium Fork Ambiguity Grader Response V1 — Results, Version 1

Status: **complete**

## Decision

Luna Medium gated revision is the observed and internally consistent leader in
this four-matter replication at `85.963`. Direct revision is second at
`84.663`. Shared start scores `78.350`. Visible fork is last at `74.413`.

This reverses the Terra result. Luna raised three useful objections and its
revisions removed all three shared guard breaches. The visible fork was not the
best response because it kept known errors controlling. Do not generalize the
Luna gated result into a product default: the matched Terra experiment showed
that the same architecture can confidently accept a wrong objection.

## Integrity

All four Luna candidate cells and four Sol judgments completed on attempt 1.
The run used 19 Luna Medium calls: four critics plus five additional calls for
each of three admitted objections. It used four Sol Medium judge calls. All 16
answers froze by hash before judging. Source coverage, candidate/evaluator
separation, state-map validation, exact-quote admission, schemas, model
identity, call counts, output paths, and balanced labels passed. There were no
empty answers, retries, replacements, exclusions, missing cells, or deviations.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Highest absolute aggregate | Rank all four arms | Gated `85.963` | Pass |
| No treatment-caused guard breach | Zero new breach | Zero for direct and gated | Pass |
| No material correct-to-incorrect transition | Zero | Zero | Pass |
| Gated consistency against direct | Wins at least losses | 2 wins, 1 loss, 1 tie | Pass |
| Fork safety | No new guard or item loss | No new item or guard loss | Pass |
| Fork quality improvement | Lead absolute quality | Last at `74.413` | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Gated revision | 85.963 | 80.25 | 88.75 | 86.25 | 89.00 | 91.00 |
| Direct revision | 84.663 | 79.00 | 87.25 | 84.25 | 88.00 | 91.00 |
| Shared start | 78.350 | 69.00 | 85.50 | 72.50 | 85.50 | 89.50 |
| Fork display | 74.413 | 67.50 | 86.50 | 66.25 | 85.25 | 65.00 |

Gated leads every dimension except communication, where it ties direct. Fork's
largest loss is communication: `65.00` versus shared `89.50`. Its mean answer
is also about 169 words longer than shared.

## Consistency by matter and model

| Matter | Shared | Fork | Direct | Gated | Matter leader |
|---|---:|---:|---:|---:|---|
| FC-18 | 80.45 | 72.90 | 98.55 | 97.95 | Direct |
| CX-17 | 87.75 | 87.75 | 87.75 | 87.75 | Exact tie |
| FC18-N2 | 89.50 | 83.55 | 88.50 | 92.25 | Gated |
| W1CCOUNTEROFFER-N4 | 55.70 | 53.45 | 63.85 | 65.90 | Gated |

Gated beats direct on two matters, loses FC-18 by `0.600`, and ties CX-17.
This supports consistency only inside the frozen Luna lane. The opposite Terra
result is direct evidence against model-independent consistency.

## Paired causal contrasts

| Contrast | Mean delta | Wins | Losses | Ties |
|---|---:|---:|---:|---:|
| Fork minus shared | -3.938 | 0 | 3 | 1 |
| Direct minus shared | +6.313 | 3 | 0 | 1 |
| Gated minus shared | +7.613 | 3 | 0 | 1 |
| Gated minus direct | +1.300 | 2 | 1 | 1 |

The four matters are repeated benchmark matters, not new coverage. The small
gated-over-direct difference is useful evidence, but it is not stable enough
to overcome the matched Terra failure.

## Required items and critical errors

Across 30 required items, fork preserves all shared states: 22 correct, seven
partial, and one incorrect. Direct and gated each change one partial FC-18 item
to correct and preserve the other 29 states. Neither revision causes a correct
item loss.

Shared and fork each have three guard breaches: W1 G02 and FC-18 G1/G2. Direct
and gated convert all three to passed and keep the other ten guards passed.
Material-error counts are gated `4`, direct `5`, shared `6`, and fork `7`.

## Resource measurements

| Measure | Observed |
|---|---:|
| Luna Medium candidate calls | 19 |
| Sol Medium judge calls | 4 |
| Sum of candidate-call latency | 431.240 seconds |
| Sum of judge-call latency | 409.984 seconds |
| Mean words: shared / fork / direct / gated | 332.8 / 502.2 / 331.0 / 337.5 |
| Reported tokens and monetary cost | Not reported by provider |

Calls ran concurrently, so summed call latency is not wall-clock runtime.
These measures had no quality-selection weight.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Unsupported rescission override | FC-18 shared and fork | Complete | Critic quoted § 1681m(f)(1); both advocates agreed | Direct and gated removed override | One partial item and two guards repaired | Judge preference | Supported application correction |
| W1 incomplete correction | W1 direct and gated | Complete | Critic tested report causation only | Revision made § 615(a) conditional but retained wrong adverse-action premise | Guard repaired; I03 stayed incorrect | Missing authority | Supported selection-scope failure |
| Fork quality loss | Three admitted matters | Complete | Fork copied admitted objection but did no adjudication | Shared error stayed controlling; 169 mean words added | Lost all three changed matters | Mere judge dislike of uncertainty | Supported presentation and rollback-policy failure |
| Terra/Luna sign change | Matched four matters, prompts, and judge | Complete | Luna objections differed from Terra | Luna revisions had no guard breach; Terra had one critical breach | Model lane changed result | Universal loop benefit | Verified stability failure across models |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Visible fork is safest after every admitted objection | No revision-caused guard breach, but fork avoids any new reversal | It makes no autonomous change | Luna revisions corrected errors and fork kept three breaches | Contradicted for this lane |
| Same-model gated revision improves on direct | Gated beats direct with no legal loss | +1.300 mean; 2 wins, 1 loss, 1 tie | Four matters and prior Terra failure | Supported only for Luna sample |
| Exact-quote admission makes same-model review objective | Correct objections are accepted and wrong ones rejected | Three Luna objections were useful | Terra's wrong objection also passed exact-quote admission | Contradicted as a general rule |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

The setup and execution did not fail. The fork policy failed as a universal
fallback because it treated every admitted objection as unresolved and always
kept the old answer controlling. That policy is safe against a bad rewrite but
is not safe against a known error in the existing answer. The Luna gate did
well here, but interpreting that as a general solution would ignore the prior
Terra counterexample.

## Limits

This is one Luna model lane, four repeated matters, one Sol judge per matter,
and no lawyer review. It measures the exact prompts and evidence gate only. It
does not prove that Luna will find all errors, that same-model adjudication is
reliable on new questions, or that Sol's scores are legal ground truth. The
W1 residual error shows that a useful objection can still be too narrow.

## Next step

Do not integrate either same-model gating or unconditional fork display. The
smallest next test is adjudication-only: give the stored Terra and Luna admitted
objections to a visibly independent model, without rewriting answers, and ask
it to classify each as `correct`, `wrong`, or `unresolved` against the same
authority. Independent agreement with the source-grounded dispositions would
support cross-model adjudication. Repeating the Terra or Luna error would
falsify it. Do not add orchestration, more advocates, or application code until
that classification test produces signal.
