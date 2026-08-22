# Luna four-question JIT full clean context — Results, Version 1

Status: **complete**

## Decision

Do not promote the full-clean JIT configuration. Mean aggregate was `94.550`.
Sol reported three material legal errors. Manual review found an additional
counteroffer error that Sol missed and that could permit consummation without
an independently mandatory FCRA notice.

## Integrity

All 12 planned calls completed on attempt 1: four maps, four revisions, and
four judgments. Every map was valid. Every answer was usable and schema-valid.
Every logical call used fresh context, and each stage ran four calls in
parallel. The frozen bundle contained 13 complete clean files, 266,237
characters, and 42,609 words. There were no deviations.

## Judge dimension scores

| Question | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Denial | 94.700 | 94 | 98 | 91 | 96 | 94 |
| Counteroffer | 94.600 | 96 | 91 | 94 | 97 | 97 |
| RB-only | 97.050 | 96 | 100 | 97 | 95 | 96 |
| FCRA-only | 91.850 | 91 | 97 | 95 | 80 | 93 |
| **Mean** | **94.550** | **94.25** | **96.50** | **94.25** | **92.00** | **95.00** |

## Judge-identified errors and omissions

| Question | Critical guards | Material legal errors | Material omissions |
|---|---:|---|---|
| Denial | 4/4 passed | Wrong response period for contingent affiliate information: “reasonable time” instead of 30 days after a timely written request. | None |
| Counteroffer | 4/4 passed | None reported | Missing § 1022.73(a)(1)(ix)(A) score explanation; weak system closing gate and notice-path validation. |
| RB-only | 2/2 passed | None | None; grouped commentary citation and record-duty labeling were imprecise. |
| FCRA-only | 4/4 passed | Wrong § 603(k)(1)(A)(iv) structure; wrong § 609(g) rather than § 609(f) score cross-reference. | Report-access event and certified-purpose record not explicit. |

All 14 automated guards passed. Required items were 27 correct and 3 partial.
No answer changed or invented a fixed fact.

## Manual judge correction

The counteroffer answer begins by allowing either a complete FCRA notice or a
Regulation V notice before consummation. That is wrong. The FCRA notice is
independently mandatory; giving a Regulation V notice cannot replace it. Sol
missed this error and repeated the false alternative in its rationale. The
counteroffer score is therefore optimistic despite all four recorded guard
passes.

## Historical curated-context comparison

This is not a simultaneous repeated control, so the deltas are diagnostic.

| Question | Full-clean aggregate | Prior curated aggregate | Delta |
|---|---:|---:|---:|
| Denial | 94.700 | 97.250 | -2.550 |
| Counteroffer | 94.600 | 93.450 | +1.150 |
| RB-only | 97.050 | 96.750 | +0.300 |
| FCRA-only | 91.850 | 98.200 | -6.350 |
| **Mean** | **94.550** | **96.413** | **-1.863** |

The largest reported loss was FCRA-only source support, down 19 points, because
the map selected neighboring but wrong statutory pinpoints. Counteroffer's
higher automated aggregate does not represent a safe gain because the judge
missed the notice-substitution error.

## Cause analysis

Every required rule was present. The observed errors arose during branch and
citation selection, not source acquisition. The full map expanded irrelevant
outside-information and exception paths, confused nearby subsections, and
became internally inconsistent about independent notice duties. The revision
then transferred those defects into final prose.

This supports context-selection burden as a plausible cause. It does not prove
a stable full-context penalty because there was one generation per question
and no simultaneous repeated curated control.

## Resources

- Candidate calls: 8; summed wrapper latency 359,580 ms.
- Judge calls: 4; summed wrapper latency 163,646 ms.
- Retries: 0.
- Final lengths: 586, 633, 470, and 566 words.
- Provider tokens and monetary cost were not available.

## Next step

Do not modify prompts from this result. If separately authorized, repeat the
same frozen full-clean and curated contexts side by side with shared drafts and
multiple samples. Add an evaluator guard that expressly rejects replacing an
independently mandatory notice with a different notice path.
