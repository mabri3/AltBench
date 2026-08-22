# JIT revision v16 answerable-rest model transfer — Results, Version 1

Status: **complete; v16 does not transfer consistently; current JIT parked**

## Decision

JIT v16 did not transfer consistently across the four new matters. Luna JIT
won three matters but made a material FCRA error on `W1C-COUNTEROFFER`. Its
four-matter mean was `92.763`, versus prior control `93.362` and prior isolated
guide `93.287`. Luna JIT therefore lost `0.600` to control and `0.525` to the
isolated guide.

Luna is the observed JIT model leader. It beat Gemini JIT by `4.625` overall,
`3.125` on combined-law matters, and `6.125` on single-law matters. It is not a
consistent leader because of the counteroffer error. Gemini is also not a
consistent leader. Park this full JIT configuration. Do not promote either
model or start a promotion review from this result.

The main loss began in the maps, not in revision prompt v16. Both counteroffer
maps treated the independent FCRA branch as uncertain. Both finals preserved
that error. V16 generally transferred map content well, but it could not repair
a legally wrong map.

## Integrity

- The corrected no-call gate passed before model calls. A prior freeze
  preparation with zero parsed FCRA sources is preserved as `setup-attempt-v0`.
- Successful calls: `20/20`: 8 maps, 8 revisions, and 4 judgments.
- Candidate outputs: `8/8` maps usable and `8/8` finals usable.
- Judge outputs: `4/4` complete on attempt 1.
- One allowed technical retry occurred. Gemini `RB-02` map attempt 1 failed
  the provider schema check; attempt 2 produced the frozen usable map.
- No weak usable output was retried or replaced.
- No `W1C-ACCOUNT`, draft, research, repetition, or extra score call ran.
- Each logical call used a fresh client, messages, and output path. Lanes did
  not share model output or history.
- All 14 guards passed for every arm.
- All four Gemini finals had a nested wrapper. Usable text was preserved and
  scored. Sol noted the wrapper as a presentation weakness. No answer failed.
- Protocol deviations: none.

## Absolute scores for all 16 answers

| Matter | Arm | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication | Rank |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| W1C-DENIAL | Luna JIT v16 | **95.400** | 95 | 98 | 94 | 96 | 92 | 1 |
| W1C-DENIAL | Gemini JIT v16 | 91.450 | 93 | 91 | 88 | 94 | 91 | 4 |
| W1C-DENIAL | Prior Luna control | 93.650 | 92 | 96 | 94 | 91 | 96 | 2 |
| W1C-DENIAL | Prior Luna isolated | 92.450 | 92 | 96 | 86 | 95 | 94 | 3 |
| W1C-COUNTEROFFER | Luna JIT v16 | 81.750 | 68 | 89 | 87 | 84 | 91 | 3 |
| W1C-COUNTEROFFER | Gemini JIT v16 | 79.450 | 72 | 78 | 84 | 85 | 88 | 4 |
| W1C-COUNTEROFFER | Prior Luna control | 89.500 | 89 | 84 | 94 | 92 | 92 | 2 |
| W1C-COUNTEROFFER | Prior Luna isolated | **95.900** | 97 | 96 | 95 | 96 | 94 | 1 |
| RB-02 | Luna JIT v16 | **98.950** | 99 | 100 | 98 | 99 | 98 | 1 |
| RB-02 | Gemini JIT v16 | 93.250 | 92 | 98 | 94 | 89 | 90 | 4 |
| RB-02 | Prior Luna control | 95.750 | 95 | 99 | 95 | 94 | 94 | 3 |
| RB-02 | Prior Luna isolated | 96.750 | 96 | 99 | 96 | 96 | 96 | 2 |
| FCRA-AN-01 | Luna JIT v16 | **94.950** | 97 | 95 | 90 | 98 | 94 | 1 |
| FCRA-AN-01 | Gemini JIT v16 | 88.400 | 84 | 92 | 94 | 82 | 91 | 4 |
| FCRA-AN-01 | Prior Luna control | 94.550 | 94 | 97 | 91 | 96 | 95 | 2 |
| FCRA-AN-01 | Prior Luna isolated | 88.050 | 92 | 89 | 75 | 94 | 91 | 3 |

## Four-matter ranking and mean rank

| Arm | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication | Mean rank |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prior Luna control | **93.362** | 92.50 | 94.00 | **93.50** | 93.25 | **94.25** | 2.25 |
| Prior Luna isolated | 93.287 | **94.25** | 95.00 | 88.00 | **95.25** | 93.75 | 2.25 |
| Luna JIT v16 | 92.763 | 89.75 | **95.50** | 92.25 | 94.25 | 93.75 | **1.50** |
| Gemini JIT v16 | 88.138 | 85.25 | 89.75 | 90.00 | 87.50 | 90.00 | 4.00 |

Prior control is the observed four-arm quality leader by aggregate. Luna's
better mean rank reflects three matter wins, but its large counteroffer loss
reduces its aggregate and defeats the consistency rule.

## Direct Gemini-minus-Luna JIT comparison

| Slice | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication | JIT leader |
|---|---:|---:|---:|---:|---:|---:|---|
| All four | -4.625 | -4.50 | -5.75 | -2.25 | -6.75 | -3.75 | Luna |
| Combined law | -3.125 | +1.00 | -9.00 | -4.50 | -0.50 | -2.00 | Luna |
| Single law | -6.125 | -10.00 | -2.50 | 0.00 | -13.00 | -5.50 | Luna |

| Matter | Gemini minus Luna aggregate | Preferred JIT model |
|---|---:|---|
| W1C-DENIAL | -3.950 | Luna |
| W1C-COUNTEROFFER | -2.300 | Luna |
| RB-02 | -5.700 | Luna |
| FCRA-AN-01 | -6.550 | Luna |

Luna led all four direct model cells. The result did not depend on one positive
outlier. It still fails the consistent-leader rule because Luna made a material
counteroffer error.

## Combined-law and single-law quality

| Slice | Arm | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---|---:|---:|---:|---:|---:|---:|
| Combined | Prior isolated | **94.175** | **94.5** | **96.0** | 90.5 | **95.5** | **94.0** |
| Combined | Prior control | 91.575 | 90.5 | 90.0 | **94.0** | 91.5 | **94.0** |
| Combined | Luna JIT | 88.575 | 81.5 | 93.5 | 90.5 | 90.0 | 91.5 |
| Combined | Gemini JIT | 85.450 | 82.5 | 84.5 | 86.0 | 89.5 | 89.5 |
| Single law | Luna JIT | **96.950** | **98.0** | 97.5 | **94.0** | **98.5** | **96.0** |
| Single law | Prior control | 95.150 | 94.5 | **98.0** | 93.0 | 95.0 | 94.5 |
| Single law | Prior isolated | 92.400 | 94.0 | 94.0 | 85.5 | 95.0 | 93.5 |
| Single law | Gemini JIT | 90.825 | 88.0 | 95.0 | **94.0** | 85.5 | 90.5 |

The observed JIT model leader is Luna in both slices. The observed four-arm
leader is prior isolated for combined law and Luna JIT for single law.

## Luna JIT matched comparisons

| Matter | Luna JIT minus control | Luna JIT minus isolated |
|---|---:|---:|
| W1C-DENIAL | +1.750 | +2.950 |
| W1C-COUNTEROFFER | -7.750 | -14.150 |
| RB-02 | +3.200 | +2.200 |
| FCRA-AN-01 | +0.400 | +6.900 |
| Mean | **-0.600** | **-0.525** |

Luna JIT beat both prior answers in three matters. The counteroffer loss was
large and material, so the result is not consistent transfer.

## Required items and guards

| Arm | Correct | Partial | Incorrect | Not addressed | Guards passed | Guards breached |
|---|---:|---:|---:|---:|---:|---:|
| Luna JIT | 28 | 1 | 1 | 0 | 14 | 0 |
| Gemini JIT | 25 | 5 | 0 | 0 | 14 | 0 |
| Prior control | 26 | 3 | 0 | 1 | 14 | 0 |
| Prior isolated | 28 | 2 | 0 | 0 | 14 | 0 |

Luna's one incorrect item was the counteroffer FCRA branch. Its one partial
item was FCRA-only access-evidence preservation. Gemini was partial on denial
controls, counteroffer FCRA, counteroffer content/timing, and two FCRA-only
items. See `manual-review-v1.md` for every transition and guard.

## Map selection and map-to-final transfer

| Matter | Map difference | Final transfer |
|---|---|---|
| W1C-DENIAL | Both maps selected all controlling duties. Luna reopened fixed decision-path questions; Gemini selected thinner controls. Luna had one non-blocking reference warning. | Both finals preserved the legal map. Luna kept the unnecessary questions; Gemini kept the control omissions. |
| W1C-COUNTEROFFER | Both maps identified but misapplied the independent FCRA branch. Gemini also selected an unavailable exception path. | Both finals preserved these map errors. V16 did not introduce the main loss. |
| RB-02 | Luna selected only the bureau-stage issue but used checks for notice content. Gemini selected all issues but overstated comment support. | Luna recovered all absent notice details from draft and authority. Gemini transferred its source overstatement. |
| FCRA-AN-01 | Luna selected all legal issues but omitted access-evidence preservation from checks. Gemini conflated permissible purpose, invented Experian as score provider, and declared no gaps. | Luna preserved the law but omitted access evidence. Gemini preserved the provider error and added an unsupported consent issue. |

This pattern supports a narrow conclusion: v16 usually preserves the map, and
can recover some content from the draft and packet. It does not verify or
repair every wrong map assessment.

## Resource measurements

| Model or judge | Successful calls | Failed attempts | Summed latency | Reported tokens | Final words | Reported cost |
|---|---:|---:|---:|---:|---:|---|
| Luna | 8 | 0 | 274.193 s | Not reported | 2,115 | Not reported |
| Gemini | 8 | 1 retryable map attempt | 184.281 s | 280,129 total; 231,784 input; 48,345 output; 26,676 reasoning output; 106,512 cached input | 2,401 | Not reported |
| Sol | 4 | 0 | 392.373 s | Not reported | N/A | Not reported |

Gemini's summed successful-call latency was lower, but resources do not affect
quality selection. Parallel execution reduced elapsed wall time but does not
change these summed per-call values. Artifact-development effort was one
experiment-local runner, preflight, analyzer, and complete legal review.

## Cause analysis

| Failure | Location | Cause | Evidence status |
|---|---|---|---|
| Counteroffer FCRA uncertainty | Both JIT lanes | Legal application failure in each map; final transfer preserved it | Verified |
| Gemini unavailable exception | Counteroffer | Map selection/application error; final preserved it | Verified |
| Gemini score-provider fact | FCRA-only | Map application error; final preserved it | Verified |
| Gemini electronic-consent issue | FCRA-only | New-content failure in final | Verified |
| Luna access-record omission | FCRA-only | Map answer-check/control gap with final omission | Supported |
| Gemini nested wrappers | All Gemini finals | Provider delivery/presentation failure; legal text remained usable | Verified |
| Missing authority as main cause | Counteroffer and FCRA-only | Exact required authority was candidate-visible | Contradicted |
| V16 as cause of counteroffer loss | Both models | Error exists in both maps before revision | Contradicted |

## Stored account result — historical Luna-only table

| Matter | Model | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---|---:|---:|---:|---:|---:|---:|
| W1C-ACCOUNT | Luna JIT v16 | 92.550 | 96 | 92 | 84 | 97 | 94 |

This row is descriptive only. No Gemini account result exists. It is excluded
from every four-matter and Gemini-minus-Luna calculation.

## Limits

- One sample per model and matter is not stability evidence.
- The four matters were previously tested. This is transfer and regression
  evidence, not unseen-question generalization.
- Both models revised one stored Luna draft. This does not compare full
  model-owned workflows.
- Historical comparison arms are Luna-only.
- Gemini wrapper presentation is part of the scored artifact and can lower
  communication scores. It did not hide legal text.
- One Sol judge and one complete manual review were used.

## Next step

Park the current full JIT configuration. Do not repeat v16 unchanged and do not
start a promotion review. If the user later authorizes another test, the
smallest useful contrast is a generic map-selection repair that forces each
independent statutory adverse-action branch and each fixed exception fact to
receive a definite, separate assessment before revision. A fresh counteroffer
matter or a frozen repeated counteroffer sample would support that hypothesis
if the map closes § 1681a(k)(1)(B)(iv) correctly without creating a new branch;
it would falsify it if the same uncertainty or another material branch error
remains. Do not add another revision stage, research layer, or application
integration to solve this map-level failure.
