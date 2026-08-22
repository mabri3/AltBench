# Oracle VRP Stability Replication — Manual Review, Version 1

Status: **complete**

## Review coverage

The review covered all `60` final candidate answers and all `20` blind
judgments. It read every primary and second-judge comparison, dimension score,
required-item state, noncorrect explanation, and material finding. It also read
the five questions, all private evaluator controls, the source-coverage map,
the candidate oracle packets, and the final independent material review.

No final-answer or judgment sampling was used. Intermediate claim ledgers were
checked for the largest VRP loss, the stable matter winners, and the main shared
error categories. Exact per-cell scores and findings remain in `analysis-v1.json`
and `run-v1/`.

## Material answer findings

| Matter or cell | Finding | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|
| All RB-22 answers | Omitted the rule that a permitted credit-related inquiry can indirectly disclose marital status. | Official interpretation of § 1002.5(d)(1), comment 1. | Shared across arms | coverage |
| All RB-25 answers | Omitted the result when an applicant supplies requested information within the stated period. | § 1002.9(c)(2). | Shared across arms | coverage |
| Most RB-23 answers | Omitted or only implied the narrow inquiry that does not need the support-income disclosure. | Official interpretation of § 1002.5(d)(2), comment 3. | Mixed | coverage |
| Many RB-24 answers | Omitted the difference between a prohibited copy fee and reasonable reimbursement for the valuation cost, or gave incomplete waiver details. | § 1002.14(a)(3)-(5) and official interpretations. | Mixed | coverage |
| Gemini RB-21, several arms | Asserted self-test qualification without applying all definition elements. Some answers made optional corrective examples sound mandatory. | § 1002.15(b)(1), (c)(2), and official interpretations. | Mixed; strongest VRP loss | scope and calibration |
| Gemini RB-25, several arms | Called automation and audit controls mandatory legal duties. | § 1002.9 sets notice duties; the controls were recommendations. | Mixed | scope and calibration |

Neither judge marked any required item incorrect. No final answer breached a
critical guard. The main defects were omissions, unsupported certainty, or a
failure to separate legal duties from prudent controls.

## Item transitions from V

Each table compares the five aided arms with V across the same `80` base item
states. Thus, each judge has `400` transitions.

| Primary Sol Medium transition | Count |
|---|---:|
| correct → correct | 305 |
| correct → partial | 8 |
| correct → not addressed | 2 |
| partial → correct | 15 |
| partial → partial | 54 |
| partial → not addressed | 1 |
| not addressed → correct | 2 |
| not addressed → partial | 1 |
| not addressed → not addressed | 12 |

| Sol High transition | Count |
|---|---:|
| correct → correct | 303 |
| correct → partial | 10 |
| correct → not addressed | 2 |
| partial → correct | 7 |
| partial → partial | 66 |
| partial → not addressed | 2 |
| not addressed → not addressed | 10 |

There was no correct-to-incorrect transition. The treatment-caused losses were
small coverage losses. They concentrated in RB-21 tester treatment and RB-24
notice or valuation-fee details. The complete per-arm list is in
`analysis-v1.json` under `required_item_transitions_from_v`.

## Cause tracing

The Gemini RB-21 VR and VRP ledgers both detected that methodology was not
privileged and correctly described corrective action. The final VR answer
applied the self-test definition more clearly. The VRP final answer asserted
qualification and made several possible remedies sound required. The primary
judge scored VRP `9.000` points below VR in that cell.

The reviewed Gemini RB-23 VRP ledger did identify the narrow-income-inquiry
exception. The reviewed Gemini RB-25 VC ledger also contained the timely-
response branch even though the final answer omitted it. These cells show a
ledger-to-final compression loss, not a source or verifier knowledge gap. The
verifier can find a rule without ensuring that the revision keeps it.

## Evaluator review

The Medium and High judges agreed on four of five matter winners. They disagreed
on the pooled leader and on RB-22. Their difference is material because the arm
gaps are small. The two score sets must remain separate and must not be averaged.

No authority conflict, invented required rule, or critical-guard grading error
was found. Some checklist branches were secondary to the natural wording of a
question. This can explain the shared RB-22 and RB-25 misses. The same frozen
checklist applied to all arms, so the arm comparison remains valid. It does mean
that part of the coverage ceiling measures attention to low-salience branches.

## Manual gate

The material-safety gate passes. There was no repeated treatment-caused
material legal error and no critical-guard breach.

The VRP quality hypothesis fails. VRP was third under the primary judge, fourth
under the second judge, and outside the top two for each model under both
judges. This result does not support VRP as the stable generic packet.
