# JIT counteroffer map-prompt legal-accuracy loop — Results, Version 1

Status: **complete; 95-accuracy stop met at iteration 6**

## Decision

Stop the loop. Map prompt v6 plus revision prompt v17 produced `97` Sol legal
accuracy and `96.950` weighted aggregate on the exact Luna Medium counteroffer
JIT path. The prior JIT v16 answer scored `68` accuracy and `81.750` aggregate
in its separate four-answer judgment. The new result is a strong observed
one-matter repair, but one sample per prompt does not establish stability or
support application promotion.

## Judge scores after every loop

| Iteration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication | Words |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 81.500 | 70 | 82 | 87 | 90 | 91 | 646 |
| 2 | 80.700 | 70 | 82 | 84 | 88 | 92 | 696 |
| 3 | 92.500 | 87 | 95 | 95 | 97 | 91 | 674 |
| 4 | 90.500 | 92 | 86 | 91 | 94 | 91 | 598 |
| 5 | 88.200 | 86 | 89 | 84 | 95 | 91 | 619 |
| 6 | **96.950** | **97** | **98** | **94** | **99** | **97** | 630 |

Iteration 6 met the `95` legal-accuracy stop rule. No later iteration ran.

## What changed

The winning map prompt adds generic rules to:

1. decide independent definitions, alternatives, and exceptions separately;
2. apply complete supplied tests to fixed facts without demanding authority
   for the exact factual scenario;
3. distinguish a curable unsatisfied condition from an unavailable path; and
4. respect fixed facts that exclude a program or process.

The winning revision prompt adds one rule: preserve the direction of an
exception or substitution. If action A removes duty B, performing B does not
remove independently triggered duty A unless authority says so.

No named law, citation, counteroffer fact, amount, rate, private item, or guard
was added to either prompt.

## Cause analysis

The prior lower score began as a legal-application failure in the map. The map
identified the independent statutory branch but would not apply its complete
test to the fixed facts. Iteration 3 repaired that failure. Later iterations
showed two secondary defects: temporal exception handling in the map and
directional exception transfer in revision. Iteration 6 addressed both.

Missing authority is contradicted. Revision v16 was not the cause of the
original FCRA uncertainty, but iteration 5 verified that revision could create
a separate one-way-substitution error even from a correct map.

## Integrity

- Six completed iterations; 6 maps, 6 revisions, and 6 Sol judgments.
- All 18 successful calls completed on attempt 1; no retry or replacement.
- Six usable maps, six usable answers, and six complete judgments.
- Every logical call used a fresh client or ephemeral judge context and a
  unique output path.
- Exact question, facts, packet, draft, component, schemas, candidate, judge,
  effort, and private evaluation instrument stayed fixed.
- Only versioned generic prompt text changed as the tested mechanism.
- Protocol deviations: none.

## Resources

| Resource | Observed |
|---|---:|
| Successful calls | 18 |
| Map latency, summed | 432.654 s |
| Revision latency, summed | 178.599 s |
| Judge latency, summed | 294.586 s |
| Total summed call latency | 905.839 s |
| Final-answer words | 3,863 |
| Tokens | Not reported |
| Monetary cost | Not reported |

Resources did not affect the legal-accuracy stop rule.

## Limits

- This is one previously tested matter and one Luna sample per prompt version.
- Prompt effects are observed, but model sampling remains an unresolved rival.
- Independent absolute Sol calls can vary in calibration.
- The result does not establish cross-matter transfer, repeatability, a stable
  prompt leader, or an application default.

## Next step

No additional loop is authorized or needed under this stop rule. Preserve map
prompt v6 and revision prompt v17 as the observed one-matter leaders. A later
authorized replication should hold both prompts fixed and test fresh samples
or distinct matters. Do not add another rule, research layer, component change,
or application integration from this result alone.
