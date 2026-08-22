# Wave 1C v3: Luna and Gemini combined Regulation B and FCRA VALL — Results, Version 1

Status: **complete — Luna VALL is the observed quality leader; no promotion**

## Decision

`chatgpt / gpt-5.6-luna / medium` with oracle VALL is the observed quality
leader at **94.300**. VALL beats the authority-only verifier baseline in all
six matched model-question pairs. The mean VALL gain is **+5.267** for Luna,
**+10.750** for Gemini, and **+8.008** pooled.

This is not a promotion result. Manual review found two VALL-specific material
errors in Luna answers. The VALL treatment is better than the tested baseline,
but the final flow still needs lawyer review.

The tested baseline is the established `oracle:V` baseline: a fresh
source-free draft followed by exact official authority, a same-model verifier,
and a same-model revision. It is not a zero-source verifier. VALL adds only the
question-routed rule summaries, casebook examples, and playbook modules.

## Integrity

- Expected and completed: 30 candidate stages plus 6 blind pair judgments,
  for 36 successful calls.
- All calls completed on attempt 1. There were no missing or replaced answers.
- Luna returned 15/15 schema-valid candidate outputs. Gemini returned 1/15
  directly schema-valid outputs and 14/15 usable outputs inside one extra JSON
  wrapper. The wrapper was removed once and recorded; candidate text was not
  changed.
- All 6 Sol Medium judgments were schema-valid and used balanced neutral
  labels.
- Both arms had byte-identical official authority. VALL alone added the frozen
  aids. Candidate packets contained no evaluator controls or prior answers.
- Machine integrity status: pass, with no hash, count, source, or separation
  error.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Source and separation | Exact shared authority; no private leakage | All frozen checks passed | Pass |
| Complete cells | Three usable answers per configuration | 12/12 final answers | Pass |
| VALL critical guards | No breach for a candidate leader | Luna VALL 12/12; Gemini VALL 12/12 | Pass |
| Observed quality leader | Highest mean weighted aggregate | Luna VALL 94.300 | Pass |
| Consistent leader | No critical breach or repeated treatment-caused material error | Two Luna VALL answers contain new material errors | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna VALL | **94.300** | 93.667 | 93.333 | **96.000** | **94.667** | **94.667** |
| Luna V | 89.033 | 87.000 | 87.667 | 88.667 | 93.000 | 93.333 |
| Gemini VALL | 87.867 | 90.667 | 83.333 | 86.667 | 89.333 | 91.000 |
| Gemini V | 77.117 | 73.333 | 77.000 | 78.667 | 76.000 | 87.333 |

Luna leads Gemini in both arms on these three matters. This is descriptive,
not a general provider ranking.

## Consistency by matter and model

| Matter | Luna V | Luna VALL | Delta | Gemini V | Gemini VALL | Delta |
|---|---:|---:|---:|---:|---:|---:|
| Denial | 93.850 | **97.200** | +3.350 | 92.650 | **94.150** | +1.500 |
| Counteroffer | 82.550 | **91.700** | +9.150 | 57.250 | **82.100** | +24.850 |
| Account review | 90.700 | **94.000** | +3.300 | 81.450 | **87.350** | +5.900 |

VALL wins every matter for both models. The largest result is Gemini's
counteroffer repair. The denial gains are small and partly depend on the
judge's treatment of the ambient August 20 date.

## Paired causal contrasts

| Population | Pairs | Mean VALL−V | Positive / tied / negative | Range | Sample SD | Paired dz |
|---|---:|---:|---:|---:|---:|---:|
| Luna | 3 | +5.267 | 3 / 0 / 0 | +3.300 to +9.150 | 3.363 | 1.566 |
| Gemini | 3 | +10.750 | 3 / 0 / 0 | +1.500 to +24.850 | 12.408 | 0.866 |
| Pooled | 6 | +8.008 | 6 / 0 / 0 | +1.500 to +24.850 | 8.667 | 0.924 |

Only the authored aids changed within each pair. The same model-specific draft,
official authority, prompts, effort, and judge were held constant. With three
pairs per model, these effect sizes are descriptive and unstable.

## Required items and critical errors

| Configuration | Correct | Partial | Incorrect | Not addressed | Guards passed | Guards breached |
|---|---:|---:|---:|---:|---:|---:|
| Luna V | 14 | 3 | 1 | 1 | 11 | 1 |
| Luna VALL | 15 | 3 | 0 | 1 | 12 | 0 |
| Gemini V | 9 | 7 | 1 | 2 | 10 | 2 |
| Gemini VALL | 10 | 7 | 0 | 2 | 12 | 0 |

The main verified gain is branch selection. Both V answers mishandled the
independent FCRA counteroffer branch. Both VALL answers corrected it. Both V
account answers omitted permissible purpose. Both VALL answers surfaced it,
but only partly applied it.

VALL also caused losses. Luna VALL lost the explicit specific-terms-exception
analysis and added an invalid later-non-use Regulation B theory. Gemini VALL
lost the full standard Regulation V fallback content. Luna VALL also added an
unsupported electronic Regulation B notice rule in the account answer.

## Resource measurements

| Lane | Candidate calls | Judge calls | Candidate latency sum | Judge latency sum | Final words | Reported tokens |
|---|---:|---:|---:|---:|---:|---:|
| Luna | 15 | 3 | 480.243 s | 212.466 s | 2,334 | Provider did not report tokens |
| Gemini | 15 | 3 | 294.173 s | 213.409 s | 2,823 | 544,444 input; 64,873 output for candidate calls |

Luna final answers used 1,191 words in V and 1,143 in VALL. Gemini used 1,389
in V and 1,434 in VALL. The frozen execution completed in about 15 minutes of
wall time because the two lanes ran in parallel. Summed model latency was about
20 minutes. Judge token use and monetary cost were not reported, so no cost
claim is made. The final experiment record contains 140 files and is about
2.8 MB. Construction effort before freeze was not separately timed.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Matched contrast | Status |
|---|---|---|---|---|---|
| Independent FCRA counteroffer branch missed | Both V counteroffers | Exact branch present | Luna V ledger called it unresolved; Gemini V ledger missed it | Both VALL answers corrected it; +9.150 and +24.850 | Verified verifier selection/application failure; aids helped |
| Account permissible purpose omitted | Both V account answers | Exact § 1681b(a)(3)(A) present | Both V ledgers missed it | Both VALL ledgers found it; finals were still partial | Verified selection failure; aids improved recall but not full application |
| Specific-terms and standard Regulation V path incomplete | Counteroffer answers | Exact authority present in both arms | Ledger coverage varied | VALL lost one Luna correct item and one Gemini partial item | Verified treatment-caused coverage loss |
| Denial result | All four denial answers | Complete shared authority | All ledgers found core duties | VALL gains only +1.500 to +3.350 | Near-saturation; aid value small here |
| New Luna VALL legal errors | Luna counteroffer and account | Correct authority present | One came from the ledger; one arose in revision | Not present in Luna V | Verified treatment-caused harm |

### Hypothesis disposition

| Hypothesis | Evidence for | Evidence against | Status |
|---|---|---|---|
| VALL improves quality by helping cross-law branch selection | Six positive pairs; both counteroffer guards repaired; permissible purpose surfaced | Some VALL item losses and new errors | Supported, bounded |
| Authority-only verifier saturates the task | Denial scores were already high | Large counteroffer and account misses remained | Contradicted |
| Combined aids dilute selection | VALL lost specific-terms and standard-notice coverage and added two Luna errors | VALL still won all pairs and all guards | Partly supported |
| Aid value is model-specific | Gemini's mean gain was about twice Luna's | Gain sign was positive for both models | Magnitude differs; direction transfers |
| Model capability dominates aids | Luna led in both arms | VALL still produced material within-model gains | Both model and aids matter |
| Missing authority caused the scored failures | None | Every scored item mapped to shared exact authority | Contradicted |

## Where the method went wrong

- The established baseline includes exact official authority in the verifier
  and revision. It does not measure a verifier with no legal source.
- The VALL packet is large: about 86,000 to 103,000 characters, compared with
  about 16,000 to 20,000 for V. This experiment measures the full aid bundle,
  not which aid type caused each change.
- Gemini's extra JSON wrapper was a harness-format deviation in 14 of 15
  candidate calls. It did not erase content, but it is a real integration
  defect.
- The denial judge used the ambient August 20 date although that date was not
  in the frozen question's fixed-facts list.
- One sample per model and matter cannot establish repeatability.

## Limits

The result covers three synthetic U.S. consumer-credit matters, two candidate
models, one Sol Medium judge, one run per cell, and one frozen source package.
It does not establish complete coverage of Regulation B, FCRA, or Regulation
V. It does not prove provider-wide superiority, production reliability, or
lawyer readiness. The score ceiling also hides the importance of a single
material error in an otherwise strong answer.

## Next step

Do not promote either flow from this result. If a new experiment is authorized,
the smallest useful contrast is a verifier-only selection checklist on the
counteroffer and account matters, using the same exact authority and drafts.
It should pass only if it preserves the independent FCRA branch, specific-terms
analysis, standard Regulation V path, permissible purpose, and written-notice
rule without adding a new material error. Do not repeat the full 36-call bundle
until that narrow failure is tested.
