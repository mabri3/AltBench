# W1C Counteroffer N4 Adaptive Counterargument Loop — Results v1

Status: **complete**

## Decision

Mandatory counterargument exhaustion did not improve this question. The blind
Sol reviewer preferred the adaptive control at both effort levels. Medium
adaptive was the observed quality leader at **87.65**. This one-question probe
does not establish a consistent leader or application default.

## Integrity

All four cells completed normally at iteration 6. The run used 24 candidate
calls and one Sol Medium judge call, all on attempt 1. Every state and final
answer was non-empty and schema-valid. No cell reached the 20-iteration safety
ceiling. No VALL teaching or private evaluator material entered candidate
context. There were no retries, replacements, missing cells, or deviations.

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna Medium adaptive | **87.65** | 86 | 86 | 92 | 85 | 92 |
| Luna Medium counterargument | **82.25** | 80 | 81 | 86 | 80 | 88 |
| Luna Max adaptive | **72.20** | 58 | 82 | 72 | 76 | 85 |
| Luna Max counterargument | **65.95** | 47 | 79 | 64 | 70 | 88 |

## Matched treatment contrasts

| Effort | Counterargument minus adaptive | Accuracy | Coverage | Usefulness | Support | Communication | Pair winner |
|---|---:|---:|---:|---:|---:|---:|---|
| Medium | **-5.40** | -6 | -5 | -6 | -5 | -4 | Adaptive |
| Max | **-6.25** | -11 | -3 | -8 | -6 | +3 | Adaptive |

Both matched effects were negative. Medium treatment changed two required
items from correct to partial and added unsupported FCRA uncertainty and a
funding hold. Max treatment changed one coverage item from correct to partial,
improved the retention item from partial to correct, but made the central FCRA
error more definite.

Stored scores provide context only: direct Medium was 88.50 and direct Max
66.45; VALL Medium was 56.75 and VALL Max 61.75. Those answers were judged in
separate experiments and are not causal controls here.

## What happened in the loop

The treatment successfully found counterarguments. It failed to adjudicate
them correctly.

- Medium adaptive changed from an unresolved FCRA theory in iteration 1 to the
  correct no-section-615(a) result in iteration 2.
- Medium counterargument reached the correct result but treated it as uncertain
  and imposed an unnecessary counsel/funding hold.
- Max adaptive selected the wrong adverse-to-interests branch in iteration 1
  and never resolved it. Its final answer presented two readings.
- Max counterargument explicitly found the correct exact-grant objection. It
  then rejected that objection because the APR was costly compared with other
  consumers, required section 615(a), and held closing.

Thus the Max failure is a legal-application failure. It is not missing
authority, failure to plan, failure to find the counterargument, or loss during
final transfer. More iterations preserved or strengthened the selected wrong
branch.

## Resources

| Configuration | Calls | Candidate latency | Final words | Final counterarguments |
|---|---:|---:|---:|---:|
| Medium adaptive | 6 | 296.6 s | 221 | 3 |
| Medium counterargument | 6 | 260.5 s | 258 | 5 |
| Max adaptive | 6 | 896.3 s | 253 | 3 |
| Max counterargument | 6 | 1,198.7 s | 253 | 9 |

The judge took 154.5 seconds. Provider token and monetary-cost fields were not
reported. Resource measures had no weight in the quality decision.

## Method limits

This is one `experimental_coverage_only` near-neighbor, one sample per cell,
and one Sol Medium reviewer. The control schema permitted voluntary
counterarguments, so the causal finding concerns mandatory exhaustion, not
counterargument thinking versus none. Early Medium treatment states
underreported new counterarguments in the explicit new-item field, although
the register was stable for four iterations before completion.

## Next discriminating test

Do not force more iterations or repeat the same exhaustion rule. The next
smallest contrast is the same adaptive loop with and without an
authority-grounded adjudication step that must quote the proposition relied on
to accept or defeat each action-changing counterargument. Support would be Max
finding the same exact-grant objection and resolving it correctly without new
harm. Falsification would be another confident rejection of the correct
objection despite exact authority.
