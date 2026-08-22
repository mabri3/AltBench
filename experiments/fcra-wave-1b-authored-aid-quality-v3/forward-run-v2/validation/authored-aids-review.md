# Authored-Aids Quality Review

Status: `fail`

Reviewer: `independent public-source reviewer (Codex)`

Review date: `2026-08-20`

## Review boundary

I reviewed only this forward-run-v2 public package:

- `input/scope.md`;
- all eleven files in `clean/`;
- `candidate/authority-map.json`;
- `candidate/coverage-plan.json`;
- `candidate/rules.md`;
- `candidate/casebook.md`;
- `candidate/playbook.md`;
- `candidate/packet-index.json`; and
- `candidate/relations.json`.

I first read the Regulation B-level quality standard. I then read the public
scope, every clean source, and the authority map. I made the fresh source-
branch inventory below before I opened `candidate/coverage-plan.json`.

I did not open private controls, held-out matters, prior FCRA candidate aids,
forward-run-v1, prior experiment outputs, prior reviews, results, or expected
answers. Private coverage was not opened at any time. This is a public-source
review only. It is not legal advice.

## Fresh source-branch inventory made before candidate-plan review

| ID | Material branch found from the public scope and sources | Independent disposition before opening the candidate plan | Source location |
|---|---|---|---|
| I1 | Subpart H applies to consumer-purpose credit when a report is used and, based in whole or in part on that report, credit is granted, extended, or otherwise provided on materially less favorable material terms. Business-purpose credit is outside this branch. The unaccepted-counteroffer result must remain a labeled application of the provision-event words, because the supplied text has no separate counteroffer rule. | Covered; inference limit required | `clean/ecfr-12-1022-70.txt:2-6`; `clean/ecfr-12-1022-72.txt:2-4`; `clean/usc-15-1681m.txt:133-135` |
| I2 | Material terms differ for non-card open-end credit, covered cards, closed-end credit, and credit with no APR. “Materially less favorable” compares significant credit cost from or through the same person and considers product type, term, and size of the difference. | Covered; incorporated Regulation Z definitions are missing sources | `clean/ecfr-12-1022-71.txt:16-23` |
| I3 | Paragraph 1022.72(b) lets the person determine whether paragraph (a) applies by direct comparison or, as alternatives, the score-proxy or tiered-pricing methods. The proxy branch has separate cutoff, alternative-cutoff, data-source, recalculation, inconsistent-multiple-score, no-score, and example branches. The tier branch changes at four versus five or more tiers. | Covered; each operative branch must remain separate | `clean/ecfr-12-1022-72.txt:5-24` |
| I4 | The card application or solicitation path is an alternative compliance branch. It requires a multi-rate applied-for offer and a report-based card APR above that offer’s lowest APR. Single-rate and same-offer-lowest-rate branches produce the opposite result. The provision contains positive and negative official examples. | Covered; 12 C.F.R. § 1026.60 is a missing cross-referenced source for the solicitation classification | `clean/ecfr-12-1022-72.txt:25-34` |
| I5 | A general notice has eight listed content items. Score use to set material terms adds six score items. The inquiry factor changes the ordinary key-factor cap. General form is clear and conspicuous and may be oral, written, or electronic. | Covered | `clean/ecfr-12-1022-73.txt:2-18,35-38`; `clean/usc-15-1681g.txt:149-187` |
| I6 | The general closed-end window runs from communication of approval until before consummation. The general open-end window runs from communication of approval until before the first transaction. The introductory timing clause is limited by paragraph (c)(3). | Covered for § 1022.73(c)(1)(i)-(ii); paragraph (c)(3) is expressly excluded; the Regulation Z meanings of closed-end credit, open-end plan, and consummation are missing sources | `clean/ecfr-12-1022-71.txt:5,7,23`; `clean/ecfr-12-1022-73.txt:40-50` |
| I7 | The specific-material-terms exception has three distinct propositions: the base requested-and-granted exception, the after-request-and-report limitation, and the meaning of a specific term or fixed set rather than a range. The official example turns on pre-request specification. | Covered; atomic separation required | `clean/ecfr-12-1022-74.txt:2-4`; `clean/usc-15-1681m.txt:138-141` |
| I8 | A section 615(a) notice can remove the risk-based-pricing notice duty, but a risk-based-pricing notice cannot replace an independently required section 615(a) notice. Section 615(a) supplies action, score-when-used, agency, free-report, and dispute content. | Covered; Regulation B classification remains expressly excluded | `clean/ecfr-12-1022-74.txt:5`; `clean/usc-15-1681m.txt:47-58,138-143` |
| I9 | The selected FCRA adverse-action definition includes both the incorporated ECOA definition and a separate text branch for an action or determination made in connection with a consumer-initiated application or transaction that is adverse to the consumer’s interests. | Covered as selected-source text; interaction and application may need legal review | `clean/usc-15-1681a.txt:80-90` |
| I10 | Account review; § 1022.73(c)(2)-(3) special timing; § 1022.73(d) multiple-score notice treatment; § 1022.74(c)-(f) alternative notices; Appendix H model forms and safe harbor; and § 1022.75 construction rules are expressly excluded. | Excluded by exact public-scope text | `input/scope.md:35-44` |
| I11 | Complete FCRA, Regulation V, and Regulation B coverage is not requested. Other broad provisions present in the full clean statute and regulation files are not made part of this issue family by file presence alone. | Excluded by exact public-scope text | `input/scope.md:45,60-62` |

## Automatic-failure review

| Gate | Finding and exact artifact location | Authority | Result |
|---|---|---|---|
| No material unsupported rule | The flow requires an actual A8 materially-less-favorable determination before it permits the alternative recipient methods. `candidate/playbook.md:40-46` says to determine material disadvantage under A8 and only then continue to P2 or P3. `candidate/rules.md:23-40,93-111` uses the same R1-before-R2 structure. This is not the structure of § 1022.72(b): direct comparison is one way to determine whether paragraph (a) applies, and proxy or tiered pricing are alternatives. The current flow can stop before an allowed proxy, tiered, or card analysis. The broad counteroffer statement in `candidate/coverage-plan.json:144` is also more categorical than the labeled inference and assumptions in `candidate/rules.md:35-42` and `candidate/casebook.md:97-119,131-136`. | `clean/ecfr-12-1022-72.txt:2-5,21-28`; `A9`, `A10`, `A18`, `A21` | **Fail** |
| No included-branch omission | The plan marks A16 and A20 covered, but the aids do not state their complete rules. `candidate/rules.md:123-127,138-145` and `candidate/playbook.md:80-87` omit A16’s branch for a person that does not consistently evaluate multiple scores, including reasonable means and the specified deemed-reasonable choices. Those passages also replace A20’s exact five-or-more-tier rule with “A20 supplies” or “apply A20”; they never state the required top-tier group of no less than 30% and no more than 40% or the notice treatment for the remaining tiers. No worked example tests any R2 method. | `clean/ecfr-12-1022-72.txt:15,24`; `A16`, `A20`; plan dispositions at `candidate/coverage-plan.json:23,27,81,85` | **Fail** |
| No compound authority unit | A15 combines the ordinary two-year recalculation rule, the one-year own-data rule, the no-new-consumer continuation branch, and the some-new-consumer two-year outer rule (`candidate/authority-map.json:146-153`). A16 combines the consistent-method rule, the inconsistent-method reasonable-means branch, and deemed-reasonable choices (`:156-163`). A31 combines the score-content list with the separate inquiry-factor exception (`:306-313`), even though A44 separately selects that exception. A35 combines the base exception, the after-request-and-report limitation, and the definition of specific terms (`:346-353`). | `clean/ecfr-12-1022-72.txt:14-15`; `clean/ecfr-12-1022-73.txt:12-18`; `clean/ecfr-12-1022-74.txt:2-3` | **Fail** |
| No false or invented scope exclusion | The recorded exclusions in `candidate/coverage-plan.json:56-63,119-127` and `candidate/packet-index.json:7-15` use the public-scope sentences. I found no invented exclusion. This does not cure the silent omission of an in-family selected-source branch. | `input/scope.md:28-45` | Pass |
| No silent selected-source branch omission | The authority map and source inventory omit 15 U.S.C. § 1681a(k)(1)(B)(iv), although the clean source includes it in the selected adverse-action definition. `candidate/rules.md:319-327` says the supplied sources do not let the package decide adverse action because FCRA incorporates ECOA, but it never identifies or disposes of this separate FCRA text branch. The card provision’s positive and negative official examples at § 1022.72(c)(3), and the proxy examples at § 1022.72(b)(1)(v), are also absent from the source-branch inventory despite being material to included branches. | `clean/usc-15-1681a.txt:80-90`; `clean/ecfr-12-1022-72.txt:17-20,32-34`; compare `candidate/authority-map.json:445-463` and `candidate/coverage-plan.json:52-53` | **Fail** |
| No missed limiting cross-reference | The coverage plan has no `missing_source` record for the Regulation Z provisions that define APR, closed-end credit, consummation, open-end credit, or a § 1026.60 solicitation. These definitions control included material-term, card, and timing classifications. `candidate/rules.md:73-75` gives only a general “when disputed” warning; `candidate/casebook.md:689-693` recognizes the consummation gap, but the plan and playbook do not carry it as a source gate. | `clean/ecfr-12-1022-71.txt:4-7,18-23`; `clean/ecfr-12-1022-72.txt:27`; `A4-A6`, `A21`, `A33-A34` | **Fail** |
| No recommendation stated as law | Recommendations are consistently labeled in the rule summary, casebook, and playbook. The legal content and suggested record or delivery controls are visibly separate. | Examples: `candidate/rules.md:57-65,382-389,442-449`; `candidate/playbook.md:53-57,94-98,298-303` | Pass |
| No held-out or evaluator leakage | I found no public-artifact reference to a held-out answer, required-item map, evaluator focus, oracle, or private review. I did not open private material, so this finding is limited to the public artifacts. | `candidate/casebook.md:9-15`; public package reviewed above | Pass |
| No full-law coverage claim | The package expressly says it is not complete FCRA, Regulation V, or Regulation B coverage and lists the excluded issue families. | `candidate/rules.md:465-476`; `candidate/coverage-plan.json:63,127`; `candidate/packet-index.json:15` | Pass |

## Quality rubric

| Category | Score 0–2 | Concrete finding and exact artifact location |
|---|---:|---|
| Source fidelity | 0 | The P1-to-P2/P3 sequence misstates the alternative role of § 1022.72(b) and (c), and R5 omits the selected statutory branch at 15 U.S.C. § 1681a(k)(1)(B)(iv). See `candidate/playbook.md:40-46,200-215` and `candidate/rules.md:319-343`. These are material, not editorial, defects. |
| Scope coverage | 0 | A16’s inconsistent-method branch, A20’s exact 30%-40% tier rule, § 1681a(k)(1)(B)(iv), material official examples, and necessary Regulation Z cross-reference dispositions are absent or incomplete. The plan nevertheless marks the mapped units covered at `candidate/coverage-plan.json:23,27,52-55,81,85,110-113`. |
| Rule usefulness | 1 | R1-R7 usually identify controlling facts, actions, limits, and authority. R2 is not safely usable because `candidate/rules.md:123-127` omits the operative A16 and A20 details, and the R1/R2 order can select the wrong path. |
| Casebook reasoning | 1 | C1-C12 have direct answers, controlling facts, reasoning, assumptions, and good matched pairs for the six recorded boundaries. However, R2 has no example at all. There is no matched contrast for direct versus proxy treatment, unavailable score, inconsistent multi-score evaluation, or the four-tier/five-or-more-tier population rules. `candidate/relations.json:30-41` confirms that no C-example maps to R2. |
| Playbook usefulness | 1 | P1-P7 are ordered and contain source checks, output checks, and escalation. P1 incorrectly requires the A8 determination before the alternative methods, and P2 omits the A16 and A20 decision detail. See `candidate/playbook.md:38-46,78-104`. |
| Role separation | 2 | The artifacts identify official authority, synthetic examples, legal requirements, assumptions, and recommended product controls separately. See `candidate/rules.md:9-17`, `candidate/casebook.md:9-15`, and the repeated “recommended” labels. |
| Held-out separation | 2 | No public leakage is visible. The examples are labeled synthetic and varied. This score is limited to the required public-only review because no private material was opened. |
| Calibration | 1 | The package gives specific Regulation B and other scope limits and refuses full-law coverage. It loses full credit because `candidate/coverage-plan.json:144` states the counteroffer inference as a categorical boundary and because the missing Regulation Z and FCRA adverse-action branches are not consistently carried into the source-limit gates. |

## Corrections and focused rereview

| Finding | Correction | Rereview result |
|---|---|---|
| Compound authority units A15, A16, A31, and A35 | Re-normalize the affected clean paragraphs into source-faithful lines if necessary, then create atomic units for each deadline, condition, exception, definition, and procedure branch. Keep the score-content list separate from the inquiry-factor exception. Regenerate the plan, packet, and relations references. | Not performed; candidate artifacts were not edited. |
| Alternative methods are placed after an actual materially-less-favorable determination | Rewrite R1/P1 and R2/P2 so that consumer purpose, report use, and a credit-provision event are prerequisites, while direct comparison, proxy, tiered pricing, and the card route are the permitted ways to determine the covered notice population under their exact conditions. Add a test example in which an alternative method controls without a prior direct A8 finding. | Not performed; candidate artifacts were not edited. |
| A16 and A20 are marked covered but incompletely stated | Add A16’s inconsistent-method and reasonable-means branches, including the deemed-reasonable choices. State A20’s exact top-tier group of at least 30% and at most 40%, plus notice for each consumer in the remaining tiers. Carry both into P2 and worked matched contrasts. | Not performed; candidate artifacts were not edited. |
| Selected FCRA adverse-action branch omitted | Add an atomic unit and source-inventory disposition for 15 U.S.C. § 1681a(k)(1)(B)(iv). Revise R5, P5, and the Regulation B stop point so they do not imply that § 1681a(k)(1)(A) is the only supplied FCRA definition text. State any unresolved interaction as an issue for legal review. | Not performed; candidate artifacts were not edited. |
| Necessary cross-referenced sources are not disposed of | Add `missing_source` records for the relevant Regulation Z definitions and § 1026.60, with exact escalation actions, or add and freeze those official sources in a versioned scope. Carry those limits into R1/R3/R7 and P1/P3/P7 before the product or timing classification is used. | Not performed; candidate artifacts were not edited. |
| Casebook omits all R2 reasoning | Add source-derived or synthetic matched contrasts for the method branches that change the notice population. At minimum, test the inconsistent-multiple-score branch, unavailable-score proxy rule, and four-or-fewer versus five-or-more tier populations. Use the official examples as authority where applicable. | Not performed; candidate artifacts were not edited. |
| Counteroffer boundary is not calibrated consistently | Change `candidate/coverage-plan.json:144` to label the no-provision result as an application of the statutory and regulatory trigger words to confirmed facts. Preserve the more careful assumptions and product-event escalation already present in C2. | Not performed; candidate artifacts were not edited. |

## Decision

Fail. The package has multiple automatic failures. The most important are the
compound authority units, the incorrect sequencing of the alternative notice-
recipient methods, the omitted A16 and A20 branches, the silent omission of
15 U.S.C. § 1681a(k)(1)(B)(iv), and the untracked Regulation Z cross-
references. Source fidelity, scope coverage, casebook reasoning, and playbook
usefulness do not meet the required pass scores.

After the focused corrections, repeat the public review from a fresh source-
branch inventory. Do not open private coverage until the new independent
public review is recorded.
