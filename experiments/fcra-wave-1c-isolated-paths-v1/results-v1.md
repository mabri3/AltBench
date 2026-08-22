# Wave 1C isolated legal paths versus combined VALL — Results, Version 1

Status: **complete — isolated paths lead by 0.533 points, but fail promotion**

## Decision

The isolated-path flow has the higher pooled mean: **91.358** versus
**90.825** for combined VALL. The gain is only **+0.533** points.

Do not make it the default. Combined VALL won 4 of 6 matched cells. Isolated
paths won only Luna account and Gemini counteroffer. The treatment also created
two material unsupported propositions and lost correct verified work during
integration.

The result supports a narrower conclusion: separate legal analysis can repair
hard branches, but the current packets and join step do not preserve those
gains reliably.

## Integrity

- Completed candidate calls: **68/68**. Each model made 3 shared drafts, 6
  combined-VALL calls, and 25 isolated-path calls.
- Completed judge calls: **6/6**, all with `gpt-5.6-sol / medium`.
- All calls completed on attempt 1. There were no retries, missing cells, or
  answer replacements.
- Luna used `chatgpt / gpt-5.6-luna / medium`. All 34 candidate outputs were
  directly schema-valid.
- Gemini used `antigravity / gemini-3.7-flash-medium / medium`. Six outputs
  were directly schema-valid. Twenty-eight usable answers were inside one
  extra JSON wrapper. The runner preserved the answer text and logged the
  wrapper shape.
- The active freeze is `freeze-manifest-v2.json`. The first freeze was
  superseded before any model call because two Markdown records still stated
  the pre-review status. No candidate input changed.
- Independent legal review first failed, exact packet defects were corrected,
  and focused rereview passed before freeze.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Source and evaluator separation | All scored rules supported; no private controls in candidate packets | Legal rereview passed; all 28 authority quotes exact | Pass |
| Complete execution | 68 candidate and 6 judge calls | 74/74 completed on attempt 1 | Pass |
| Observed mean leader | Higher pooled aggregate | Isolated paths +0.533 | Isolated paths |
| Population consistency | No dependence on one model or one matter | Treatment won 2/6 cells and lost 4/6 | Fail |
| Material-error rule | No treatment-caused material error | Two treatment-caused unsupported propositions | Fail |
| Preservation rule | No verified path result lost at integration | Gemini counteroffer lost two verified Regulation V points | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna isolated paths | **93.050** | 92.000 | **95.333** | 94.000 | 90.333 | 92.667 |
| Luna combined VALL | 92.650 | 91.000 | 92.333 | **95.000** | **92.667** | **93.667** |
| Gemini isolated paths | **89.667** | **91.667** | 85.333 | 88.000 | **93.333** | **92.333** |
| Gemini combined VALL | 89.000 | 90.333 | 85.333 | 88.000 | 92.000 | 91.667 |

The treatment improved each model's mean by less than one point. For Luna, it
raised coverage but reduced source support, usefulness, and communication. For
Gemini, it raised accuracy, source support, and communication, while coverage
and usefulness did not change.

## Question-level dimensions

Scores are `accuracy / coverage / usefulness / source / communication`.

| Model and question | Combined VALL | Isolated paths | Aggregate delta | Winner |
|---|---|---|---:|---|
| Luna denial | 94 / 93 / 96 / 95 / 96 = **94.500** | 88 / 97 / 92 / 86 / 91 = **91.050** | -3.450 | Combined VALL |
| Luna counteroffer | 95 / 95 / 97 / 95 / 95 = **95.400** | 93 / 94 / 95 / 92 / 92 = **93.400** | -2.000 | Combined VALL |
| Luna account | 84 / 89 / 92 / 88 / 90 = **88.050** | 95 / 95 / 95 / 93 / 95 = **94.700** | +6.650 | Isolated paths |
| Gemini denial | 94 / 97 / 93 / 93 / 96 = **94.600** | 95 / 91 / 87 / 95 / 96 = **92.500** | -2.100 | Combined VALL |
| Gemini counteroffer | 82 / 66 / 78 / 88 / 88 = **78.700** | 87 / 75 / 90 / 91 / 89 = **85.400** | +6.700 | Isolated paths |
| Gemini account | 95 / 93 / 93 / 95 / 91 = **93.700** | 93 / 90 / 87 / 94 / 92 = **91.100** | -2.600 | Combined VALL |

## Required items and critical guards

| Model | Arm | Correct | Partial | Not addressed | Guards passed |
|---|---|---:|---:|---:|---:|
| Luna | Combined VALL | 15 | 4 | 0 | 12/12 |
| Luna | Isolated paths | 17 | 2 | 0 | 12/12 |
| Gemini | Combined VALL | 11 | 7 | 1 | 12/12 |
| Gemini | Isolated paths | 12 | 6 | 1 | 12/12 |

The treatment improved four partial items to correct and weakened one correct
item to partial. It did not recover Gemini's omitted specific-terms exception.
All named guards passed, but the manual review found unsupported statements
outside those guard definitions.

## Paired causal contrast

| Population | Pairs | Mean isolated−combined | Positive / tied / negative | Range |
|---|---:|---:|---:|---:|
| Luna | 3 | +0.400 | 1 / 0 / 2 | -3.450 to +6.650 |
| Gemini | 3 | +0.667 | 1 / 0 / 2 | -2.600 to +6.700 |
| Pooled | 6 | +0.533 | 2 / 0 / 4 | -3.450 to +6.700 |

This experiment changes routing, active context, and call count together. It
does not identify the effect of path isolation alone.

## Model distance

Luna led Gemini by **3.650** points under combined VALL and by **3.383** points
under isolated paths. Path isolation narrowed the gap by only **0.267** points.
Thus, this test does not support the theory that mixed-law context explains the
large model difference. Model behavior remains the larger observed factor.

## Resource measurements

| Lane | Phase | Candidate calls | Candidate latency sum | Reported total tokens | Generated answer words |
|---|---|---:|---:|---:|---:|
| Luna | Shared drafts | 3 | 100.069 s | Not reported | 1,197 |
| Luna | Combined VALL | 6 | 187.451 s | Not reported | 3,352 |
| Luna | Isolated paths | 25 | 601.104 s | Not reported | 10,658 |
| Gemini | Shared drafts | 3 | 52.354 s | 85,737 | 1,318 |
| Gemini | Combined VALL | 6 | 111.082 s | 361,420 | 3,038 |
| Gemini | Isolated paths | 25 | 471.887 s | 992,279 | 16,719 |

Each model also used 3 Sol judge calls. Judge latency was 273.979 seconds for
the Luna lane and 253.947 seconds for the Gemini lane. Judge tokens and all
monetary costs were not reported.

The treatment used **4.17 times** as many post-draft candidate calls as the
control. For Gemini, it used **2.75 times** as many reported candidate tokens
and about **4.25 times** the summed candidate latency. For Luna, summed
candidate latency was about **3.21 times** higher.

Resource use did not determine the quality decision. The treatment failed the
pre-registered legal-quality gates first.

## What caused the answers

| Finding | Direct evidence | Disposition |
|---|---|---|
| Separate paths can repair difficult branches | Luna account corrected the Regulation B reason-request path; Gemini counteroffer repaired the active Regulation V fallback and controls | Supported, but not reliable |
| Current path packets are truly law-atomic | The Regulation B packet included `Separate FCRA duties` and a mixed-law example; Luna used that material to create an FCRA side branch | Contradicted |
| Same-law verification blocks cross-law error | Luna's Regulation B verifier approved the unsupported FCRA branch because it appeared in the packet | Contradicted |
| Integration preserves verified path work | Gemini's Regulation V verified block contained the specific-terms result and full notice content; integration dropped both | Contradicted |
| Smaller active context closes the Luna–Gemini gap | The model gap narrowed by only 0.267 points | Not supported |
| The anti-invention sentence is sufficient | Two final answers still added an unsupported rule or fixed fact | Contradicted as a complete control |

## Where the method went wrong

1. The legal paths were separate calls, but the Regulation B packet still
   contained FCRA teaching. The routing was separate; the material was not.
2. Verification checked each output against its packet. It did not reject
   authority from another law when that authority was present in the packet.
3. Integration was a free-form rewrite. It could compress or omit verified
   points.
4. The final audit did not use a claim-preservation list from each path.
5. The treatment added many calls. More calls created more opportunities to
   add unsupported text.

## Baseline note

This fresh run compares isolated paths with the current combined-VALL
model-plus-verifier flow. It does not rerun the authority-only `oracle:V`
baseline. Wave 1C v3 already ran that baseline with the same two models, three
questions, and Sol Medium. In v3, combined VALL beat authority-only V in all
six pairs. Those prior scores are supporting context, not a matched contrast
with this run because the drafts were newly sampled.

## Limits

The result covers three synthetic U.S. consumer-credit matters, two candidate
models, one judge, one run per cell, and one reviewed source family. It does
not establish complete coverage of Regulation B, FCRA, or Regulation V. It
does not separate context-size, routing, verification, and call-count effects.
The high scores also do not make a material unsupported statement harmless.

## Next step

Do not add more cross-law text to every rule. First make each path
authority-closed in configuration:

1. Give a path an allowlist of authority and aid IDs from one law only.
2. Replace substantive cross-law text with a short typed handoff, such as
   `possible_fcra_adverse_action`.
3. Make integration copy a small, structured list of verified conclusions:
   trigger, result, timing, content, exception, controls, and unresolved facts.
4. Make the audit compare the final answer with that list and reject new facts
   or citations.

This can remain an experiment-local configuration and prompt change. It does
not require a legal compiler or a general workflow engine. A small runner is
still needed to execute separate calls and join them because the current app's
linear TOML flow cannot branch and merge.

The next smallest test is two cells: Luna denial and Gemini counteroffer. It
passes only if it keeps the treatment's required-item gains, removes the two
unsupported propositions, and preserves every verified Regulation V item.
