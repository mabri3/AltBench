# Oracle Verifier-Packet Stability Replication — Results, Version 1

Status: **complete**

## Decision

VRP did not repeat as the stable generic winner. The primary Sol Medium judge
ranked VALL first at **94.845**. The required Sol High judge ranked VC first at
**94.110**. VR was second under both judges. VRP ranked third under the primary
judge and fourth under the second judge.

No arm produced an incorrect required item or breached a critical guard. The
differences came from omitted secondary rule branches, unsupported certainty,
and treating optional controls as legal duties. The result supports a close,
matter-sensitive packet cluster. It does not support one application default.

## Integrity

- Candidate outputs: `130/130` usable.
- Primary judgments: `10/10` complete.
- Triggered second judgments: `10/10` complete.
- Provider or judge errors: `0`.
- Retries: `0`.
- Wrapper deviations: Luna `1`; Gemini `7`. Each contained usable answer text
  and was unwrapped once under the frozen rule.
- Candidate models: Luna Medium and Gemini 3.7 Flash Medium.
- Judges: blind Sol Medium, then blind Sol High with a different label map.
- Material gate: `40/40` items and `5/5` guards mapped to exact current CFPB
  text. Independent review attempt 4 passed with no finding.
- All frozen artifact hashes passed before execution and judgment.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Material coverage | 40/40 items; 5/5 guards | 40/40; 5/5 | pass |
| Candidate completion | 130 usable outputs | 130 | pass |
| Primary judgment | 10 complete cells | 10 | pass |
| Second-judge trigger | top-two gap at most 0.5 | 0.405 | triggered |
| VRP generic hypothesis | first pooled; top two per model; no repeated material error | third primary; fourth second | fail |
| Material safety | no repeated treatment-caused material error | no incorrect item or guard breach | pass |

## Absolute quality — primary Sol Medium

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| VALL | **94.845** | **95.4** | 92.2 | **96.3** | **95.9** | **95.3** |
| VR | 94.440 | 94.6 | **92.9** | 95.4 | 95.1 | 94.9 |
| VRP | 94.270 | 94.8 | 91.8 | 95.6 | 95.2 | 94.8 |
| V | 94.195 | 94.6 | 91.5 | 95.5 | 95.8 | 94.7 |
| VC | 94.070 | 95.2 | 90.3 | 95.4 | **95.9** | 94.7 |
| VP | 93.605 | 94.4 | 90.1 | 95.0 | 95.2 | 94.8 |

VALL led four dimensions. VR led coverage. The full first-to-last spread was
only `1.240` points.

## Required stability result — Sol High

Do not average this table with the primary table.

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| VC | **94.110** | **95.2** | 90.3 | **95.5** | **96.3** | **94.3** |
| VR | 93.950 | 95.1 | 90.9 | 94.9 | 95.3 | 94.2 |
| V | 93.835 | 94.7 | **91.0** | 94.9 | 95.5 | 93.7 |
| VRP | 93.395 | 93.9 | 90.8 | 94.6 | 94.7 | 94.0 |
| VALL | 93.160 | 93.3 | 89.9 | 94.9 | 95.3 | 94.2 |
| VP | 92.995 | 93.6 | 89.9 | 94.0 | 95.2 | 93.6 |

VC gained `0.040` between judges. Every other arm lost between `0.360` and
`1.685`. The second judge therefore confirms a close field, not the primary
VALL lead.

## By model

| Judge | Model | 1st | Score | 2nd | Score | VRP rank | VRP score |
|---|---|---|---:|---|---:|---:|---:|
| Medium | Luna | VALL | 96.230 | V | 96.130 | 3 | 95.910 |
| Medium | Gemini | VR | 94.000 | VALL | 93.460 | 4 | 92.630 |
| High | Luna | V | 95.950 | VC | 95.360 | 3 | 95.140 |
| High | Gemini | VR | 93.600 | VC | 92.860 | 6 | 91.650 |

VR was the stable Gemini winner. Luna changed from VALL to V. VRP was not top
two for either model under either judge.

## By matter

Four of five pooled matter winners were the same under both judges.

| Matter | Medium winner | High winner | Main differentiator |
|---|---|---|---|
| RB-21 self-test | VR | VR | qualification and corrective-action calibration |
| RB-22 marital status | VALL | VC | community-property caution and exact form rule |
| RB-23 support income | VRP | VRP | narrow-income exception and individualized review |
| RB-24 AVM copy | VP | VP | earlier-of timing and fee distinction |
| RB-25 incomplete application | VC | VC | written paths and response branches |

This stability by matter is stronger than the pooled packet ordering. It is
evidence that packet value interacts with the rule pattern.

## Paired causal contrasts

| Judge | Contrast | Mean delta | 95% approximate interval | Positive / zero / negative cells |
|---|---|---:|---:|---:|
| Medium | VRP − V | +0.075 | [-1.338, 1.488] | 5 / 0 / 5 |
| Medium | VRP − VR | -0.170 | [-2.175, 1.835] | 7 / 0 / 3 |
| Medium | VRP − VP | +0.665 | [-0.886, 2.216] | 5 / 0 / 5 |
| Medium | VALL − VRP | +0.575 | [-1.033, 2.183] | 6 / 0 / 4 |
| High | VRP − V | -0.440 | [-1.501, 0.621] | 3 / 1 / 6 |
| High | VRP − VR | -0.555 | [-2.494, 1.384] | 5 / 0 / 5 |
| High | VRP − VP | +0.400 | [-1.105, 1.905] | 5 / 0 / 5 |
| High | VALL − VRP | -0.235 | [-2.295, 1.825] | 7 / 0 / 3 |

Every interval crosses zero. VRP's largest primary loss was Gemini RB-21
against VR (`-9.000`). This one model-matter interaction erased several small
VRP gains.

## Required items

There were `480` item states per judge. Neither judge marked an item incorrect.

| Arm | Medium correct / partial / not addressed | High correct / partial / not addressed |
|---|---:|---:|
| V | 63 / 14 / 3 | 63 / 15 / 2 |
| VR | 67 / 11 / 2 | 63 / 14 / 3 |
| VC | 63 / 12 / 5 | 61 / 15 / 4 |
| VP | 62 / 15 / 3 | 62 / 16 / 2 |
| VRP | 66 / 12 / 2 | 64 / 14 / 2 |
| VALL | 64 / 13 / 3 | 60 / 17 / 3 |

Common gaps were:

- all RB-22 answers omitted the indirect-disclosure interpretation;
- all RB-25 answers omitted the timely-response branch;
- most RB-23 answers omitted the narrow salary/wages/investment exception;
- many RB-24 answers omitted reasonable valuation-cost reimbursement or full
  waiver detail;
- Gemini RB-21 answers often asserted self-test qualification without applying
  each element and treated optional correction examples as mandatory.

These rules were in the oracle packets. The failure was not missing source
coverage.

## Equal six-arm record across both replications

The only equal-exposure cumulative comparison is the `20` Sol Medium cells from
the two six-arm experiments.

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| VRP | **93.865** | **94.30** | 91.95 | **94.60** | 95.05 | 94.10 |
| VALL | 93.835 | 94.15 | 91.75 | 94.40 | **95.35** | **94.70** |
| VR | 93.502 | 93.85 | **92.00** | 93.90 | 94.35 | 94.15 |
| V | 93.058 | 93.60 | 90.60 | 93.55 | 94.85 | 93.90 |
| VC | 92.905 | 93.50 | 90.20 | 93.50 | 94.90 | 93.70 |
| VP | 92.843 | 93.15 | 90.45 | 93.60 | 94.50 | 93.90 |

VRP leads VALL by only `0.030`. That is descriptive, not a stable win. The
current high-effort result and the model reversals prevent a generic-default
claim.

## Resource measurements

- Candidate summed latency: Luna `1,174.8` seconds; Gemini `1,011.7` seconds.
- Judge summed latency: Medium `836.7` seconds; High `1,035.6` seconds.
- Candidate answer words: Luna `24,338`; Gemini `35,747`.
- Gemini reported `1,821,868` total tokens. Luna did not report tokens.
- Monetary cost: unavailable from the endpoints used.
- Aid sizes: rules `2,400` bytes, casebook `1,835` bytes, playbook `1,428`
  bytes. The full clean source library was `122,725` bytes; question-specific
  oracle packets ranged from `3,490` to `17,907` bytes.

These measurements do not change the quality decision.

## Cause analysis

| Observation | Best current explanation | Confidence |
|---|---|---|
| The pooled leader changed from VALL to VC across judges | small arm gaps plus different grading of scope and completeness | supported |
| Four matter winners repeated across judges | packet value interacts with the legal rule pattern | supported |
| VR won Gemini under both judges | rules aid was more robust for this Gemini sample | supported for this run |
| VRP fell on Gemini RB-21 | verifier/revision omitted threshold elements and made optional measures mandatory | verified in final text |
| All arms missed the same RB-22 and RB-25 branches | low question salience or attention failure, not missing authority | supported |
| No arm caused an incorrect item | the exact oracle created a high legal floor | supported for these matters |
| One generic packet is best in general | current evidence does not support it | contradicted |

The checklist also made some secondary branches material even when the natural
question did not emphasize them. This was frozen and applied equally, so it
does not invalidate the arm comparison. It does explain part of the shared
coverage ceiling.

## Where the method went wrong

The frozen protocol declared a second judge but the frozen base runner had no
second-judge command. After the trigger, a mechanics-only helper was created.
It used only the frozen model, effort, prompts, answers, schema, and separate
label maps, and it rechecked the frozen hashes. The helper was not itself in
the freeze manifest. This is a reproducibility defect, not a treatment or
measurement change. Its hash is recorded in `run-log-v1.md`.

No candidate material, answer, prompt, checklist, authority file, label map,
or primary judgment changed after freeze.

## Limits

- Five new Regulation B matters and two candidate models.
- One candidate realization per model-question-arm cell.
- Two judges from the same Sol model family; effort and labels differed.
- High baseline scores leave little headroom.
- The aids were generic and short. This test did not optimize their content.
- The result does not test application integration, routing, research, cost
  tradeoffs, or other bodies of law.

## Next test

Do not build routing or choose a default next. The smallest test of the main
unknown is a candidate-repeat study on this exact frozen matter set:

1. Generate two fresh independent candidate replicates for all six arms, both
   models, and all five matters.
2. Keep each replicate's shared draft, authority, packets, prompts, and blind
   judgment separate.
3. Test whether the four stable matter winners and the pooled top cluster
   repeat across candidate samples.

Repeated packet and matter ranks would support a real packet-by-rule
interaction. Large rank changes would show that the current differences are
mostly generation noise at a high-quality ceiling.
