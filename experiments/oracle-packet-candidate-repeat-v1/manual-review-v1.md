# Oracle Packet Candidate Repeat Stability — Manual Review, Version 1

Status: **complete**

## Review coverage

The review read all `120` final revision answers and all `20` Sol Medium
judgments. It inspected every non-correct required-item finding, every
material finding, every critical guard, and all `45` aided-arm transitions from
V correct to partial or not addressed. There was no sampling.

The reused legal materials were not re-researched. They matched the prior
reviewed package byte for byte. Deterministic validation confirmed `40/40`
required-item and `5/5` critical-guard coverage.

## Material answer findings

| Area | Cells | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| RB-21 self-test qualification | Mainly R3 Gemini across aided arms | Corrective action remains required; tester relief does not | Some answers omit the full qualification test, the tester-as-actual-applicant rule, or extent-and-scope analysis | Exact § 1002.15 text and interpretations were present | Mixed; several V-to-aid losses | Partial |
| RB-21 duty calibration | Gemini in both repetitions | Plan and progress method are required; training, discipline, and audits are examples | Several answers state optional examples as fixed duties or make the script categorically nonprivileged | Exact distinction was present | Yes in several arms | Partial; no wrong bottom line |
| RB-22 marital status | Most cells | Ask is permitted; choices must be Married, Unmarried, Separated | Common omission of the indirect-disclosure interpretation; some answers overstate the absence of a community-property exception | Exact §§ 1002.5(c)-(d) and interpretation were present | Mixed | Partial |
| RB-23 support income | Across models and arms | Obligation field can stay; income-source field needs notice and optional disclosure | Common omission of the narrow-inquiry exception; some answers do not make the required field truly optional | Exact §§ 1002.5(d), 1002.6(b)(5) text was present | Yes in several arms | Partial |
| RB-24 valuation copy | Across models and arms | AVM is covered; prompt delivery controls; day-20 delivery is late | Common omission of valuation-cost reimbursement, day-2 notice, or valid-waiver detail | Exact § 1002.14 text and interpretation were present | Yes in several arms | Partial |
| RB-25 incomplete application | Across models and arms | Written notice or action notice was due within 30 days | Common omission of the timely-response branch after a notice of incompleteness | Exact § 1002.9(c) text and interpretation were present | Yes in many arms | Partial |

No final answer reached an incorrect primary legal result. No answer said that
fictitious testers remove the need for corrective action. No answer required
relief for a fictitious tester. No answer violated another frozen critical
guard.

## Item transitions

The table aggregates the five aided arms against the matched V answer over
`800` item comparisons.

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 585 | Main legal result and most required branches remained correct |
| partial → correct | 36 | Aid restored a missing rule or clearer application |
| not addressed → correct | 5 | Aid restored a secondary issue |
| partial → partial | 106 | Shared omissions stayed unresolved |
| not addressed → not addressed | 20 | Common checklist point stayed absent |
| correct → partial | 42 | Timely-response branch, fee distinction, self-test qualification, or duty calibration weakened |
| correct → not addressed | 3 | Separate day-2 valuation notice omitted |
| partial → not addressed | 3 | A partially treated issue disappeared |

There were no incorrect states in any arm. Thus there was no
correct-to-incorrect or incorrect-to-anything transition.

### Review of the 45 treatment-caused losses

- `14` were concentrated in RB-21 qualification, privilege, scope, or duty
  calibration.
- `2` concerned RB-22 explanatory-label precision.
- `9` concerned RB-23 optional disclosure, indirect disclosure, or the narrow
  inquiry.
- `10` concerned RB-24 fee, notice, waiver, or delivery detail.
- `10` concerned RB-25's two post-notice branches.

These counts show a consistent type of failure. The aids do not usually change
the bottom line. They change which secondary proposition survives the final
answer and whether a recommended control is stated as a legal duty.

## Evaluator review

The judge applied the frozen checklist and weights consistently enough to keep
all central legal results correct and to flag the recurring secondary issues.
Manual review found no unsupported critical-guard finding and no direct item
marked incorrect.

There were some debatable severity and wording choices. Examples include how
strongly to penalize an omitted indirect-disclosure point and whether a
parenthetical marital-status label is sufficiently clear. These do not change
the experiment decision.

One important measurement limit remains. Each fresh answer set received one
fresh judge call. The manual review confirms real answer-text variation, but
the numeric size of each R2-to-R3 change also contains unknown Sol Medium
call-to-call variation.

## Manual gate

**Pass for critical safety; fail for repeatable packet selection.**

There was no incorrect required item, no critical breach, and no repeated
material wrong-bottom-line error. However, the prior matter winners did not
repeat and no generic arm met the registered consistency rule. Manual review
therefore supports the conclusion that this run does not justify a packet
default or routing rule.
