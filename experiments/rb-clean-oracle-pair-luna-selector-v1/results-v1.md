# Luna reviewer selection between clean and oracle answers on five new Regulation B matters — Results, Version 1

Status: **complete**

## Decision

The reviewer selected the frozen preferred answer in `5/5` matters. It chose
`oracle:V` in every cell, with neutral labels balanced 3/2 across positions.
This passes the bounded transfer screen. It does not show that the reviewer is
always correct, because every frozen preference favored oracle:V and the
reviewer therefore had no clean-superior cell that could test oracle anchoring.

## Integrity

Five expected and five completed Luna Medium reviewer calls. All outputs were
usable on attempt 1. There were zero retries, replacements, missing cells,
judge calls, or deviations. The preflight passed all file, hash, source,
separation, label, and count checks. New reviewer latency totaled 48,835 ms;
provider-reported output-token and cost data were not available.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Source and input gate | Five complete oracle packets, ten non-identical answers, no leakage | Pass | Pass |
| Run completion | 5/5 usable reviewer outputs | 5/5 | Pass |
| Reviewer target screen | At least 4/5 matches | 5/5 | Pass |
| No position imbalance | Clean:V as Candidate A in 3/5; oracle:V as Candidate A in 2/5 | Balanced | Pass |
| Oracle-anchoring diagnostic | At least one clean-superior reference cell | None available | Not testable |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| oracle:V (reference arm) | 98.28 mean frozen profile | 98.42 | 98.0 | 98.4 | 97.8 | 97.8 |
| clean:V (reference arm) | 96.01 mean frozen profile | 96.00 | 95.4 | 96.2 | 97.2 | 96.4 |

Oracle:V was stronger on every frozen matter. Clean:V was close on RB-01 but
lower on the other four matters, mainly because it included unsupported or
less precise material under the narrower tested source boundary.

## Consistency by matter and model

| RB-01 | oracle:V selected | 98.25 vs 98.15 |
| RB-02 | oracle:V selected | 99.00 vs 97.00 |
| RB-03 | oracle:V selected | 97.90 vs 95.80 |
| RB-04 | oracle:V selected | 96.70 vs 92.25 |
| RB-05 | oracle:V selected | 99.55 vs 96.85 |

The reference arm was oracle:V in all five cells. This is an observed ranking
of stored prior profiles, not a new independent quality evaluation.

## Paired causal contrasts

The new reviewer-versus-reference contrast was 5/5 positive, 0/5 negative, and
0/5 ties. Selection accuracy was 100% (Wilson 95% interval for five successes
is approximately 56.6%–100%). The stored oracle-minus-clean reference profile
delta averaged +2.27 points, but that is inherited from prior judgments and is
not a causal estimate from this reviewer run.

## Required items and critical errors

No new answer-item transitions were created. The reviewer identified
unsupported retention additions in RB-01, RB-02, RB-03, and RB-05, and a
material choice-of-remedy error in RB-04. No reviewer choice caused a known
legal-quality loss against the frozen reference.

## Resource measurements

| Measure | Result |
|---|---:|
| New Luna reviewer calls | 5 |
| New judge calls | 0 |
| Retries/replacements | 0 / 0 |
| Total reviewer latency | 48.835 s summed; not wall-clock |
| Candidate answer generation | 0 new calls; 10 stored answers reused |
| Token/cost reporting | Not available from provider |
| Artifact work | One frozen local protocol, preflight, runner, and result record |

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Clean-answer additions were rejected | RB-01, RB-02, RB-03, RB-05 | Oracle packet lacked the asserted retention or extra rules | Reviewer cited the source boundary | Exact paired answers | None | Supported |
| RB-04 remedy choice was detected | RB-04 | Packet supplied § 1002.9(c)(1) | Reviewer named the alternative adverse-action path | Exact paired answers | None | Supported |
| Reviewer follows legal content | All five | Same oracle packet for both answers | 5/5 target matches with matter-specific reasons | Balanced labels | No clean-superior cell | Plausible, not isolated |
| Reviewer is oracle-anchored | All five | All targets were oracle:V | 5/5 oracle choices | Label balance only | No clean-superior cell | Unknown |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Legal-content following | At least 4/5 matches | 5/5 matches with specific legal reasons | No negative cell | Supported for this screen |
| Position bias | Same side independent of content | Labels balanced; selected side changed with label | All target arms were oracle:V | Contradicted as pure position bias |
| Oracle anchoring | Prefer oracle even when weaker | No clean-superior cell existed | No direct falsification | Unknown |
| Universal reliability | General correctness | 5/5 on this screen | Five old pairs, no repetition | Not established |

## Where the method went wrong

The main measurement limit is structural: all five frozen target preferences
favor oracle:V. The reviewer could pass by choosing oracle:V every time, even
without fully evaluating the alternatives. Some clean-answer additions were
also unsupported by the tested source boundary. No setup or execution failure
occurred.

## Limits

Five Regulation B matters, one Luna Medium reviewer, no new judge, no new
candidate generation, and one call per matter. Reference profiles came from
prior corrected judgments. All five reference winners were oracle:V. The run
does not test a clean-superior case, repeated reviewer stability, other models,
other legal families, or lawyer acceptance.

## Next step

The next discriminating test should include a pre-registered clean-superior
pair or an independently constructed challenger answer, while keeping the
same blinded reviewer and oracle packet. Support would be a correct rejection
of a weaker oracle answer; falsification would be automatic oracle selection or
a new legal error. Do not promote this reviewer or add more agents from this
screen alone.
