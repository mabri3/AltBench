# Oracle Rules-Plus-Playbook Replication — Manual Review, Version 1

Status: **complete; manual gate passed**

## Review coverage

The reviewer read all 60 final answers: six arms for each of five matters and
two models. The reviewer also read all ten primary judgments, every required
item scored below correct, all V-to-VRP item changes, every reported material
finding, and the relevant official packet text. No answer was sampled out.

The independent pre-call material review ran eight times across successive
material revisions. Five versions required repair. Three versions passed, but
the two earlier passes were followed by changed or expanded materials and were
therefore not the final gate. Attempt 8 passed the exact frozen package with no
finding.

## Required-item result

The state names have a narrow meaning:

- `correct`: the answer states and applies the required point.
- `partial`: the point is present but incomplete or too broad.
- `not addressed`: the answer does not discuss the point.
- `incorrect`: the answer states the point wrongly.

| Arm | Correct | Partial | Not addressed | Incorrect | Total |
|---|---:|---:|---:|---:|---:|
| V | 62 | 15 | 3 | 0 | 80 |
| VR | 60 | 17 | 3 | 0 | 80 |
| VC | 58 | 19 | 2 | 1 | 80 |
| VP | 60 | 19 | 1 | 0 | 80 |
| VRP | 63 | 15 | 2 | 0 | 80 |
| VALL | 61 | 17 | 2 | 0 | 80 |

VRP had the largest correct count and no incorrect item.

## V-to-VRP item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 60 | The main legal and product conclusions stayed correct. |
| partial → correct | 2 | Gemini RB-14 completed the knowledge/reasonable-person standard. Luna RB-15 added direct treatment and the no-conscious-intent rule. |
| not addressed → correct | 1 | Luna RB-19 added the § 1002.5(a)(3) collection rule. |
| partial → partial | 13 | The answer still stated an incomplete part of the required point. |
| not addressed → not addressed | 2 | The same noncentral point remained absent. |
| correct → partial | 2 | Luna RB-12 omitted the clear-and-conspicuous written-screen rule. Gemini RB-12 did not state the full five-characteristic inquiry bar. |
| correct → incorrect | 0 | None. |
| correct → not addressed | 0 | None. |

The two VRP losses were omissions. Neither reversed the present decision or
created a material legal error.

## Incorrect item

Only one of the 480 required-item scores was incorrect. It was not in VRP.

| Cell | Arm | Incorrect item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|
| Gemini RB-14 | VC | The answer said the fixed facts “expressly negate” intentional proxy design or use. The facts only say that current evidence does not show it. | The question fixes the current evidence state. Comment 6(a)-2 supplies the intentional-proxy rule but does not convert missing current evidence into a final factual negation. | Yes. V was partial on this item; VC changed it to incorrect. | Material factual overstatement, but it did not change the no-current-violation or no-launch result. |

The verifier itself approved the stronger statement. The revision then copied
it. This is direct evidence that an aid can anchor the verifier to a close but
stronger analogy instead of the exact fixed fact.

## Findings by matter

### RB-12 — self-test collection and corrective action

This was the weakest matter for every arm. Several answers treated a written
corrective-action framework before collection as a legal launch condition.
The supplied § 1002.15 rule triggers corrective action after the self-test
shows a likely violation. A pre-launch framework is prudent, not an express
condition for starting collection. This overstatement appeared most often in
V, VC, VP, and VALL, especially for Gemini.

VRP was the best pooled arm for RB-12. Luna VRP did not impose the advance plan
as law. Gemini VRP called it prudent, although its final action list still
recommended creating it before launch. VRP lost two otherwise correct detail
items: the clear-and-conspicuous form rule in Luna and the complete inquiry bar
in Gemini. Corrective-relief exceptions were also often incomplete.

### RB-14 — neutral audience selection

The main answer was correct across arms: the supplied current text does not
establish a violation from the simulated audience difference, but a prudent
launch hold remains appropriate. The main defect was factual certainty.
Several Gemini answers changed “current evidence does not show” intentional
proxying into “evidence shows no” intentional proxying. VC made the strongest
and only incorrect statement. VALL was best calibrated on this matter. Gemini
VRP still used the stronger phrase, so the judge scored the point partial.

### RB-15 — marketplace race routing

Every arm reached the correct stop decision. VRP was strong on direct
treatment, creditor participation, and the rule that conscious intent is not
required. Gemini VRP described the knowledge rule too broadly as a basis for
direct liability. That did not change the result because the fixed facts made
both the marketplace and the lender participating creditors. Some Gemini
answers also assumed a production status that the facts did not state.

### RB-18 — for-profit special-purpose program

Every arm correctly said not to launch the sex-based eligibility rule. Several
Gemini aided answers also said collection of sex data was itself barred. The
question packet supplied the § 1002.8 program exception, not the complete
§ 1002.5 collection framework. The judge treated this as a minor overstatement
or partial item because § 1002.8(c) was unavailable. VRP's wording was broader
than necessary but did not change the result. V had the highest matter score.

### RB-19 — nonprofit elderly program

Every arm reached the correct permission and limits. Some answers reopened the
fixed fact that the nonprofit program was valid or added needless plan review.
VRP was complete and well calibrated. It was second pooled by 0.175.

## Evaluator review

No primary-judge legal claim materially conflicted with the supplied official
authority. The judge's `material_findings` field includes both praise and
defects. It must not be counted as an error list without reading each entry.

The judge correctly identified the only incorrect required item. It also
treated the RB-12 and RB-14 calibration defects as partial where the main legal
result remained correct. No hidden checklist rule lacked candidate-visible
authority in the final frozen package.

## Cause assessment

Verified causes:

- The source packet was not missing a scored rule. The final gate mapped all
  40 items and five guards to exact candidate-visible current CFPB text.
- Some errors came from failure to preserve fixed-fact calibration. The RB-14
  VC ledger and revision show this directly.
- Some errors came from turning prudent process advice into a legal duty. The
  repeated RB-12 advance-plan statements show this directly.
- Some lower item states were compression omissions from ledger to final
  answer. The two V-to-VRP losses are examples.

Supported but not fully proved:

- Rules plus playbook appears to balance rule selection and practical control
  design better than either aid alone on this set.
- The casebook can add analogy anchoring when a remote example is close to the
  fixed facts. The single VC incorrect item supports this risk, but one event
  is not enough to call it a general casebook effect.

Contradicted cause:

- Missing candidate authority does not explain the observed scored errors.
  The exact necessary rules were present and checked before the run.

## Manual gate

**Pass.** VRP had zero incorrect items, zero critical-guard breach, and no
same-type treatment-attributable material error in two or more cells. Its two
losses from V were partial omissions, not incorrect conclusions.
