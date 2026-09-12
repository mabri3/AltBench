# Luna Medium Fork Ambiguity Grader Response V1 — Manual Review, Version 1

Status: **complete**

## Review coverage

All 16 displayed answers, four critic records, six advocates, three
adjudications, six changed revision answers, four Sol judgments, and the exact
candidate authority and private evaluator records were reviewed. There was no
sampling. This is a source-grounded model-experiment review, not lawyer review
or legal ground truth.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| FC-18 | Shared and fork | Post-notice sale, transfer, placement, and collection stay barred absent a listed exception. | Shared treated later CRA rescission or decline as a standalone override. Fork identified but kept that error controlling. | §§ 1681m(f)(1)-(3) | No for shared; fork preserved it | Material |
| FC-18 | Direct and gated | Remove CRA rescission or decline as a standalone exception. | None from the correction. | §§ 1681m(f)(1)-(3) | Yes, correction | Material gain |
| FC18-N2 | All | Repurchase exception permits transfer only; collection remains suppressed; furnishing controls apply. | All arms retain some uncertainty or unsupported process language about later rescission and counsel review. | §§ 1681m(f), 1681s-2(a)(6) | Mixed | Moderate |
| W1CCOUNTEROFFER-N4 | Shared and fork | Exact requested terms are not FCRA adverse action merely because other consumers receive better pricing. | Both require an unnecessary § 615(a) notice and breach G02. | §§ 1681a(k), 1681m(a) | No for shared; fork preserved it | Critical |
| W1CCOUNTEROFFER-N4 | Direct and gated | Report causation must be proved before § 615(a) applies. | Both still misclassify the exact approval as adverse to the consumer's interests and still overstate Regulation B timeliness. | §§ 1681a(k), 1681m(a); 12 C.F.R. § 1002.9 | Yes, partial correction only | Material residual error |
| CX-17 | All | Same stored answer. | Same partial omissions in all arms. | Frozen CX-17 evaluator packet | No treatment effect | Moderate |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 22 per comparison | All arms preserve the 22 shared-correct items. |
| partial → correct | 0 fork; 1 direct; 1 gated | FC18-03. |
| partial → partial | 7 fork; 6 direct; 6 gated | W1 and CX residual partial items. |
| incorrect → incorrect | 1 per comparison | W1 I03 remains incorrect. |
| correct → incorrect | 0 | None. |
| correct → missing | 0 | None. |

Guard transitions from shared are `3 breached → 3 breached` for fork and
`3 breached → 3 passed` for both revision arms. Ten passed guards remain
passed in every comparison.

## Evaluator review

The judge treated the four exact CX-17 answers identically. Its central
findings match the source trace: the FC-18 revision removes an unsupported
exception; the W1 revision fixes causation only and misses the more basic
adverse-action error; and the fork display is internally weak when it identifies
a supported correction but instructs the product team to keep the error
controlling. No clear judge classification error was found. One Sol Medium
judgment per matter is not an independent cross-model or lawyer confirmation.

## Manual gate

The gated arm passes the frozen within-Luna consistency rule. It caused no
guard breach or material correct-to-incorrect transition, beat direct on two
matters, lost one by 0.600, and tied one. It remains unsuitable for general
promotion because the prior matched Terra run produced a critical same-model
adjudication failure and the Luna gated answers still contain four material
errors across the four matters.
