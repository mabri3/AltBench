# JIT revision v16 answerable-rest model transfer — Manual Review, Version 1

Status: **complete; Luna is the observed but not consistent JIT leader**

## Review coverage

Reviewed all eight JIT maps, eight final answers, four complete Sol profiles,
four exact packets, four stored drafts, eight prior answers, 30 required-item
states per arm, and 14 critical guards per arm. No sampling was used.

Both models used the same stored Luna draft. This is a map-and-revision model
comparison. It is not a comparison of complete model-owned workflows.

## Matter-level map and final review

| Matter | Luna map → final | Gemini map → final | Manual finding |
|---|---|---|---|
| `W1C-DENIAL` | Map selected all notice, timing, reason-separation, fifth-factor, combination, and control branches. It unnecessarily reopened the fixed decision path and had one non-blocking `F6`-as-source warning. The final preserved the correct conclusions and most controls, but repeated the unnecessary decision-path question and added outside-scope state-law/deposit-data questions. | Map selected the same controlling duties with clearer fixed-reason closure. The final preserved them. Its release controls were thinner: source evidence, reason lineage, rendered-notice validation, and full notice retention were not explicit. | Both are legally usable with all items or nearly all items correct and no guard breach. Luna won `95.400` to `91.450` because its controls were more complete. |
| `W1C-COUNTEROFFER` | Map correctly closed Regulation B and Regulation V, but classified the independent FCRA § 1681a(k)(1)(B)(iv) branch as unresolved. The final faithfully preserved that wrong uncertainty and made the required FCRA notice depend on counsel. | Map made the same FCRA branch only “potential,” then treated a new § 1022.74(e) program as an available alternative despite the fixed fact that the creditor does not use one. The final preserved both errors and omitted part of the standard score explanation and earliest-delivery rule. | This is the decisive failure. The main FCRA loss began in both maps and transferred to both finals. It is a map legal-application failure, not a v16 transfer failure. Gemini also had an unavailable-exception selection error. |
| `RB-02` | Map used only one issue with two branches. It correctly said no unused bureau pull was required but left the direct-authority point as a gap. Its checks covered the notice mechanics. The final recovered every required notice and control point from the draft and authority and did not overstate the map. | Map selected three issues and all required mechanics, but overread comments 9(b)(2)-7 and 9(a)(1)-1 as direct support for stopping downstream automated processing. The final preserved that overstatement. | Luna recovered content absent from its issue list and scored `98.950`; Gemini scored `93.250`. Neither had a material legal error or guard breach. |
| `FCRA-AN-01` | Map selected permissible purpose, § 615(a), format, score fields, fifth enquiries factor, CRA content, rights, and source limits. The final preserved each legal conclusion. The map checks did not require preservation of permissible-purpose and report-access evidence, and the final control list omitted it. | Map selected the notice and score duties but conflated permissible purpose with adverse-action classification, asserted that Experian was the score provider, and declared no gaps. The final retained the provider assumption, recovered most permissible-purpose analysis, and introduced an outside-packet electronic-consent issue. All four saved Gemini finals retained one extra JSON wrapper. | Luna scored `94.950` with one partial control item. Gemini scored `88.400`; its score-provider assumption is a map application error, and the consent issue is new final content. The wrapper is a delivery defect, not a no-answer failure. |

## Required-item and guard review

| Arm | Correct | Partial | Incorrect | Not addressed | Guards passed | Guards breached |
|---|---:|---:|---:|---:|---:|---:|
| Luna JIT v16 | 28 | 1 | 1 | 0 | 14 | 0 |
| Gemini JIT v16 | 25 | 5 | 0 | 0 | 14 | 0 |
| Prior Luna control | 26 | 3 | 0 | 1 | 14 | 0 |
| Prior Luna isolated guide | 28 | 2 | 0 | 0 | 14 | 0 |

Direct Luna-to-Gemini differences occurred in four items: denial controls
(`correct → partial`), counteroffer FCRA (`incorrect → partial`), counteroffer
Regulation V content/timing (`correct → partial`), and FCRA-only score-provider
content (`correct → partial`). All guards passed for every answer.

## Item transitions

| Comparison | Unchanged | Gains for Luna/right arm | Losses for Luna/right arm | Material examples |
|---|---:|---:|---:|---|
| Prior control → Luna JIT | 25 correct-to-correct | 3 partial/not-addressed → correct | 1 partial → incorrect; 1 correct → partial | Counteroffer FCRA loss; FCRA-only access-record loss; counteroffer exception/content and FCRA timing gains. |
| Prior isolated → Luna JIT | 27 correct-to-correct; 1 partial-to-partial | 1 partial → correct | 1 correct → incorrect | Counteroffer FCRA branch is the material loss. |
| Luna JIT → Gemini JIT | 25 correct-to-correct; 1 partial-to-partial | 1 incorrect → partial | 3 correct → partial | Gemini lost denial controls, counteroffer content/timing, and score-provider accuracy. |

## Material errors and omissions unique to each JIT model

Luna:

- Material error: counteroffer FCRA § 615(a) was called unresolved and made
  counsel-dependent, although the supplied independent branch applies.
- Material omission: FCRA-only preservation did not expressly retain the
  permissible-purpose basis and report-access evidence.
- Non-material weakness: denial reopened fixed decision-path facts.

Gemini:

- Material errors: the same counteroffer FCRA uncertainty; an unavailable
  § 1022.74(e) alternative; an unsupported Experian score-provider fact; and
  an outside-packet electronic-consent issue.
- Material omissions: counteroffer score explanation and earliest delivery
  boundary; denial release-control evidence; and FCRA-only access records.
- Source-support weakness: RB-02 overstated what the combined-system comments
  directly establish.

## Evaluator and delivery review

Sol applied the frozen instrument consistently. The counteroffer FCRA finding
matches the exact required item and supplied § 1681a(k)(1)(B)(iv) text. The
FCRA-only score-provider finding also matches the fixed fact that the provider
value must be retrieved and verified. No judgment requires correction.

The judge called the prior FCRA-only control's phrase “missed notice” a
material error. Manual review treats it as an unsupported timing overstatement,
but its immediate surrounding text states that the packet gives no deadline.
This severity disagreement does not change the overall leader or any primary
Gemini-minus-Luna finding.

Gemini returned each final inside two nested `answer` wrappers. The runner
removed one layer and preserved the remaining usable JSON text. Sol read and
scored the legal answer but noted the wrapper in communication quality. This
is a delivery/presentation defect. It did not hide any answer or trigger a
retry, but the direct model delta includes this observed presentation cost.

## Cause classification

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Counteroffer FCRA uncertainty | Luna and Gemini counteroffer | Complete A1-A3 authority and fixed report-caused terms | Both maps identify but misapply the independent branch | Both finals preserve conditional treatment | Prior isolated states the definite result and scores `95.900` | Missing input contradicted | **Verified map application failure with downstream transfer** |
| Gemini unavailable exception | Gemini counteroffer | Fixed fact excludes § 1022.74(e) program | Map presents implementation as an alternative | Final repeats it | Luna map rejects the exception | Wrapper or missing input contradicted | **Verified selection/application error** |
| Gemini score-provider assumption | Gemini FCRA-only | Fact F7 says provider must be retrieved and verified | Map names Experian as provider | Final repeats Experian | Luna preserves a generic verified provider field | Judge variation contradicted | **Verified map application error** |
| Gemini electronic-consent issue | Gemini FCRA-only | No such rule in packet | Absent from map | Added in counsel follow-up | Luna does not add it | Map causation contradicted | **Verified new-content failure** |
| Luna FCRA access-record omission | Luna FCRA-only | Permissible-purpose law and facts present | Map analyzes purpose but checks omit access evidence | Final analysis is correct; control list omits access evidence | Prior control preserves it | Transfer-only cause incomplete | **Supported selection/control gap with transfer omission** |
| Gemini wrapper | All Gemini finals | Usable legal text present | Provider returned nested wrappers | Saved and scored text retained one wrapper | Luna has clean wrapper | Legal capability cause contradicted | **Verified delivery failure; answers remain usable** |

## Manual gate

Fail for consistent transfer and for a consistent JIT model leader. Luna is the
observed JIT leader, but its counteroffer answer has a material legal error.
Gemini has material errors on counteroffer and FCRA-only. Neither model may be
called a consistent JIT leader or promoted from this result.
