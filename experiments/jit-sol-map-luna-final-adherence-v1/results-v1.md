# Sol High Map to Luna Medium Final Adherence — Results, Version 1

Status: **complete; observed quality leader identified**

## Decision

Sol High map → Luna Medium final is the observed quality leader on this
selected failure set. It improved strict mean aggregate by `7.500` and legal
accuracy by `10.800`, won all six paired comparisons, removed both control
guard breaches, and reduced strict material-error cells from five to one.

It is not yet a consistent leader or application default. The Sol counteroffer
map introduced a new material § 1029 coverage caveat, and Luna carried it into
the final. The frozen hypothesis therefore does not pass its no-new-material-
error condition exactly as written.

## Integrity

All 24 planned calls completed on attempt 1: six Sol High maps, 12 Luna Medium
finals, and six blind Sol Medium judgments. There were no retries,
replacements, exclusions, held-outs, prompt changes, or deviations. Treatment
was Candidate A three times and Candidate B three times.

## Frozen decision rules

| Gate | Observed | Result |
|---|---|---|
| Higher strict aggregate | `+7.500` | Pass |
| Higher strict accuracy | `+10.800` | Pass |
| No treatment-caused material error | One, W1C-COUNTEROFFER | Fail |
| No treatment-caused guard breach | Zero | Pass |

## Strict absolute quality

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Stored Luna map → fresh Luna final | 87.480 | 83.400 | 93.000 | 87.800 | 85.400 | 88.400 |
| Fresh Sol High map → fresh Luna final | **94.980** | **94.200** | **95.800** | **95.000** | **96.200** | **93.400** |
| Treatment minus control | **+7.500** | **+10.800** | **+2.800** | **+7.200** | **+10.800** | **+5.000** |

Across all six cells, treatment scored `94.292` versus `86.967`.

## Per-cell results

| Cell | Control aggregate | Sol-map aggregate | Delta | Treatment accuracy | Finding |
|---|---:|---:|---:|---:|---|
| W1C-ACCOUNT sensitivity | 84.400 | 90.850 | +6.450 | 89 | Better, but still lost part of permissible purpose. |
| W1C-COUNTEROFFER | 85.100 | 89.650 | +4.550 | 88 | Better, but Sol added a material § 1029 caveat. |
| FC-18 | 89.350 | 93.750 | +4.400 | 92 | Full target repair and no material error. |
| FC18-N2 parallel duty | 78.400 | 97.150 | +18.750 | 97 | Full repair; prior guard breach removed. |
| FC18-N2 controls | 91.900 | 95.900 | +4.000 | 96 | Map corrected reasonable cause; final added a minor unsupported step. |
| FC18-N1 | 92.650 | 98.450 | +5.800 | 98 | Legal scope improved; recommendation remained slightly broad. |

The result remains positive after the two FC18-N2 prompt versions are averaged
before equal question weighting: aggregate `+6.53125`, accuracy `+9.125`.

## Mechanism

The controlled contrast supports map-generator capability as one real cause.
Sol High removed or corrected harmful intermediate branches in FC-18 and both
FC18-N2 versions. Luna then followed those maps well enough to repair the
finals. The largest gain, `+18.750`, occurred where the Sol map kept the
anti-refurnishing duty independent.

The remaining failures split into two types:

1. Map-generation error: Sol added the counteroffer § 1029 caveat.
2. Map-to-final transfer error: Luna still omitted or broadened supported Sol
   map content in W1C-ACCOUNT, FC18-N2 controls, and FC18-N1.

Thus a stronger map materially helps, but it does not remove the need for a
bounded final transfer check.

## Resources

- Calls: 24 total.
- Summed map latency: `1,159,864.949 ms`.
- Summed final latency: `306,008.462 ms`.
- Summed judge latency: `568,925.778 ms`.
- Luna final answer words: 3,194 control and 3,356 treatment.
- Sol map words: 13,291.
- Judge-reported tokens: 229,558.
- Candidate token counts and monetary cost were unavailable.

## Limits

This is one fresh sample on a selected failure set, not a random benchmark.
Two strict cells use the same FC18-N2 question. The positive distinct-question
sensitivity reduces but does not remove that limit. Generated FC-18 neighbors
are not lawyer reviewed. No held-out transfer or production routing was tested.

## Next discriminating test

Before changing the product, repeat this exact configuration on new
source-bounded questions from the same process routes. The strongest small
diagnostic is also clear: repair only the map instruction that allowed an
unestablished coverage exclusion, then test whether the gain persists without
adding rule-specific content. Do not enlarge the final prompt or build a new
router from this selected sample alone.
