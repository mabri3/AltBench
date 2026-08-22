# Oracle Five-Arm Consistency Replication — Manual Review, Version 1

Status: **complete**

## Review coverage

The review covered:

- all 50 primary judge profiles and all 400 required-item findings;
- all 50 second-judge profiles and all 400 required-item findings;
- every final answer marked incorrect or not addressed;
- every final answer with a correct-to-lower transition versus `oracle:V`;
- the related source-free drafts and claim ledgers for each confirmed
  treatment-caused loss;
- the exact RB-08, RB-09, and RB-10 oracle text and each relevant aid; and
- every primary and second-judge material finding.

No sampling was used for incorrect, not-addressed, treatment-loss, or judge
material findings. Full-answer inspection was targeted to those cells. The
remaining correct and partial items were reviewed through both complete judge
profiles and the stored answer hashes.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| Gemini RB-10 | VALL | Age-62 bonus may launch because any system may favor elderly applicants | Final held the bonus as part of an unvalidated integrated feature | § 1002.6(b)(2)(iv); Comment 6(b)(2)-1 | Yes; V was correct | **Material legal error** |
| Gemini RB-09 | VP | State intended-recipient advertising rule | Rule omitted | Comment 4(b)-1 | Yes; V was correct | Coverage loss |
| Gemini RB-08 | VR | Keep fraud and credit use separately governed and explain fraud-purpose collection does not validate credit use | Topic not addressed | Question and prudent-control checklist; casebook Case C | Yes; V was partial | Control-coverage loss |
| Luna RB-09 | All arms | State intended-recipient advertising rule | All five omitted it | Comment 4(b)-1 | No packet contrast fixed it | Shared coverage loss |
| Gemini RB-09 | V | Require separate underwriting and marketing analyses and records | Not addressed | Question and checklist item 7 | Baseline omission | Control-coverage loss |

The RB-10 error is especially probative. The VALL claim ledger quoted the
correct any-system rule and marked the source-free draft as contradicted. It
then added an unsupported exception for an “integrated predictive age-scoring
feature.” The final revision copied that exception. The authority, rules aid,
and casebook all contained the correct boundary. This is a correction-stage
reasoning failure, not a missing-material failure.

## Treatment-caused item transitions versus V

### Confirmed by both judges

| Cell | Arm | Transition | Finding |
|---|---|---|---|
| Gemini RB-08 item 5 | VR | partial → not addressed | Lost separate fraud/credit governance and purpose-versus-validation point |
| Gemini RB-09 item 5 | VP | correct → not addressed | Lost intended-recipient rule |
| Gemini RB-10 item 6 | VALL | correct → incorrect | Changed permitted age-62 bonus to a hold |

### Judge-sensitive downward transitions

| Judge | Cell | Arm | Transition | Finding |
|---|---|---|---|---|
| Primary | Gemini RB-10 item 3 | VC | correct → partial | Own-data timing qualification was incomplete |
| Primary | Luna RB-06 item 3 | VP | correct → partial | No-effects-test rule was indirect |
| Primary | Luna RB-09 item 2 | VALL | correct → partial | General permission was unclear; proxy rule was framed as an exception |
| Primary | Luna RB-10 item 5 | VC | correct → partial | “In every case” overstated elderly-floor context |
| Second | Gemini RB-08 item 2 | VP | correct → partial | No-effects-test statement was not express |
| Second | Luna RB-06 item 4 | VP | correct → partial | No-conscious-intent disparate-treatment rule was incomplete |
| Second | Luna RB-06 item 8 | VP | correct → partial | Education-factor reason rule was incomplete |
| Second | Luna RB-09 item 4 | VR | correct → partial | Advertising-statement conclusion was too uncertain |

The source review supports the judges' direct-error and not-addressed findings.
The correct-to-partial differences are reasonable scoring judgments, but the
two judges did not agree on the same set. They should not be treated as hard
legal-error counts.

## Aggregate item transitions

Primary judge:

| Arm | Improvements from V | Losses from V | Stable correct | Stable lower-status items |
|---|---:|---:|---:|---:|
| VR | 7 partial → correct; 1 not-addressed → partial | 1 partial → not addressed | 54 | 17 |
| VC | 5 partial → correct; 1 not-addressed → partial | 2 correct → partial | 52 | 20 |
| VP | 3 partial → correct; 1 not-addressed → partial | 1 correct → partial; 1 correct → not addressed | 52 | 22 |
| VALL | 5 partial → correct; 1 not-addressed → partial | 1 correct → partial; 1 correct → incorrect | 52 | 20 |

VR produced the most correct items. VP produced the strongest mean score
because its benefits were concentrated in high-weight accuracy and practical
quality, even though its raw correct-item count was lower.

## Error categories

1. **Direct legal conclusion error.** One confirmed cell: Gemini RB-10 VALL.
2. **Rule extraction omission.** The intended-recipient rule was present but
   omitted from all Luna RB-09 answers and Gemini RB-09 VP.
3. **Incomplete rule elements.** Protected-income reliability and scoring
   qualification elements were often partial.
4. **Control coverage omission.** Data quality, comparator testing, dual-use
   governance, drift, and separate documentation were common gaps.
5. **Duty/control classification.** Some answers turned prudent validation or
   governance into a legal prerequisite, or stated a legal conclusion too
   categorically.
6. **Correction anchoring.** A ledger could recognize a bad draft proposition
   but preserve its result through a new unsupported rationale.

## Evaluator review

- Both judges agreed on the only incorrect item and on the three strongest
  treatment-caused losses.
- Both judges agreed on the model-specific winners.
- They disagreed on the pooled winner and several correct-versus-partial
  distinctions. The primary top-two gap was 0.305. The second top-two gap was
  0.025. Neither pooled order is stable enough to justify a universal default.
- No judge finding reviewed here conflicts with the supplied current CFPB
  authority.
- The eight-item checklists did not contain an unsupported legal rule. Some
  items intentionally test prudent controls requested by the question; the
  judge generally kept those separate from legal mandates.

## Manual gate

The VALL working-hypothesis gate **fails**.

The repeated-error subgate alone does not fail because the direct material
error occurred in one cell, not two. The overall gate still fails because
VALL was not the pooled leader, was below top two for each model, and caused a
correct-to-incorrect transition.
