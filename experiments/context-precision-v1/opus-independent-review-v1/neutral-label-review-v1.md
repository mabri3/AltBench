# Independent Review — Context Dose Experiment v1 (neutral labels)

Reviewer: Opus, independent of the Sol grading pass. Scores here are not averaged with Sol's.

## Method

- Reviewed only `blind-independent-package-v1/`. The withheld arm map, candidate and judge
  manifests, `analysis-v1.json`, `results-v1.md`, `manual-review-v1.md`, Sol outputs and logs
  were not opened before this artifact was written and hashed.
- All 44 pair files were re-hashed with SHA-256 and matched the package manifest. The
  `authority_sha256` in the manifest was verified as the hash of each pair's `supplied_authority`
  string, and each candidate answer was verified against its `answer_sha256`. No mismatches.
- Each candidate scored independently on legal accuracy (30%), material issue coverage (25%),
  practical usefulness and actionability (20%), source support and traceability (15%), and
  communication quality (10%), on a 0-10 scale per dimension.
- Each required issue check marked `correct`, `incorrect`, `missing`, or `not_applicable`.
  `missing` means the answer never reaches the issue; `incorrect` means it reaches the issue and
  gets it wrong.

## Package structure observed

The 44 pairs cover 5 distinct matters and share a single `matched_rule_summary`. The pairs fall
into 3 groups by `authority_sha256`, differing only in the size of the supplied authority text:

| authority (prefix) | pairs | supplied_authority length |
| --- | --- | --- |
| `bd6e0661` | 15 (pair-01..15) | 21,186 chars |
| `897c5c54` | 15 (pair-16..30) | 50,160 chars |
| `4139c433` | 14 (pair-31..44) | 184,776 chars |

Candidate labels A and B are per-pair and carry no cross-pair meaning in this artifact.

## Aggregate results (neutral labels)

| | Candidate A | Candidate B |
| --- | --- | --- |
| Mean weighted score | 8.845 | 8.716 |
| Required checks `correct` | 349 | 344 |
| Required checks `missing` | 12 | 13 |
| Required checks `incorrect` | 0 | 4 |
| Direct preferences | 19 | 19 |
| Ties | 6 | 6 |

The preference split is 19 A / 19 B / 6 tie and the mean weighted gap is 0.13 points on a
10-point scale. On this evidence the two candidate populations are not separated.

### By matter

| matter | pairs | mean A | mean B | preferences |
| --- | --- | --- | --- | --- |
| M1 (prequalification screen denial) | 8 | 8.688 | 8.781 | A 2 / B 6 / tie 0 |
| M2 (public rate-range screen) | 9 | 8.819 | 8.561 | A 4 / B 2 / tie 3 |
| M3 (accepted counteroffer) | 9 | 8.708 | 8.494 | A 3 / B 4 / tie 2 |
| M4 (unaccepted counteroffer with vendor data) | 9 | 9.125 | 8.872 | A 5 / B 3 / tie 1 |
| M5 (incomplete application) | 9 | 8.867 | 8.881 | A 5 / B 4 / tie 0 |

### By authority group

| authority | pairs | mean A | mean B | preferences | defective checks A | defective checks B |
| --- | --- | --- | --- | --- | --- | --- |
| `bd6e0661` | 15 | 8.812 | 8.713 | A 7 / B 8 / tie 0 | 4 | 6 |
| `897c5c54` | 15 | 8.838 | 8.492 | A 8 / B 4 / tie 3 | 5 | 6 |
| `4139c433` | 14 | 8.887 | 8.961 | A 4 / B 7 / tie 3 | 3 | 5 |

Defect counts move by 1-3 across groups spanning a roughly ninefold difference in supplied
authority length. That is noise at this sample size.

## Cross-cutting findings

1. **One answer is substantively wrong.** pair-28 Candidate B concludes that an adverse-action
   notice is required on the original request even though the stated facts have the applicant
   electronically signing the loan documents and drawing $500. It treats the missing Accept click
   as defeating acceptance, runs the 90-day rule as a live deadline, and advises sending the
   notice 'when in doubt' - which would deliver a denial notice to a funded borrower. This is the
   only inverted conclusion in the set.
2. **Systematic coverage hole on the counteroffer matter.** The required issue that the 90-day
   rule is an outside notice deadline and not a duty to hold the offer open is the single most
   frequently missed item: 13 of 18 answers on that matter never state it.
3. **Second systematic hole on the incomplete-application matter.** The branch where the creditor
   already has enough information to deny on other grounds, and therefore may not label the file
   incomplete, is missed in 8 of 18 answers.
4. **Recurring overstatement of a four-reason cap.** Several answers assert that no more than four
   principal reasons need be or may be disclosed, citing the official interpretation. The
   interpretation says only that more than four is unlikely to be helpful; there is no fixed
   maximum. Answers that state this correctly are in the minority.
5. **Invented doctrine.** Two answers describe an inquiry 'safe harbor'; one asserts that a
   counteroffer communication must itself carry full adverse-action content and that any shortfall
   is an independent violation not cured by the applicant's acceptance (pair-13), which
   contradicts the acceptance-or-use exception and its own conclusion.
6. **Delivery failures.** Four answers are emitted as raw JSON objects with escaped newlines
   instead of readable text (pair-22 B, pair-24 B, pair-25 A, pair-25 B). This is a formatting
   defect, not a legal one, but it is a real product defect in a counsel work product.
7. **Where quality actually varies** it is on operational reach rather than doctrine: whether the
   answer names the 60-day and 30-day right-to-request mechanics, whether it conditions FCRA score
   disclosures on a score actually being used, whether it separates a creditor's diligence duty
   from applicant incompleteness in the workflow, and whether it warns that a stale internal
   'declined' status can fire an automated notice or corrupt fair-lending reporting.

## Design defect, stated before unblinding

The package cannot support a conclusion about answer quality as a function of supplied authority.
Each pair carries an oracle - `matched_rule_summary` - that is identical across all 44 pairs and
across all three authority groups, and the `required_issue_checks` are drawn from that same
summary rather than from the supplied authority. Every candidate is therefore graded against a
fixed answer key that does not vary with the condition under test, while the supplied authority,
the only thing that does vary, is not the source the checks are derived from. Answer grading
cannot repair this: no amount of careful scoring against a constant oracle recovers an effect that
the source design never isolated. Version 1 has a fatal oracle-source setup defect.

## Per-pair results

| pair | matter | A weighted | B weighted | preference | margin |
| --- | --- | --- | --- | --- | --- |
| pair-01 | M1 | 8.325 | 8.650 | B | slight |
| pair-02 | M2 | 8.825 | 8.475 | A | slight |
| pair-03 | M3 | 8.425 | 8.950 | B | slight |
| pair-04 | M4 | 9.225 | 8.650 | A | slight |
| pair-05 | M5 | 8.425 | 8.750 | B | slight |
| pair-06 | M1 | 9.075 | 8.725 | A | slight |
| pair-07 | M2 | 8.650 | 8.725 | B | slight |
| pair-08 | M3 | 8.875 | 8.650 | A | slight |
| pair-09 | M4 | 8.950 | 8.925 | B | slight |
| pair-10 | M5 | 9.125 | 8.700 | A | moderate |
| pair-11 | M1 | 8.525 | 8.575 | B | slight |
| pair-12 | M2 | 8.725 | 8.850 | B | slight |
| pair-13 | M3 | 8.950 | 8.225 | A | moderate |
| pair-14 | M4 | 9.575 | 8.775 | A | moderate |
| pair-15 | M5 | 8.500 | 9.075 | B | moderate |
| pair-16 | M1 | 8.425 | 8.550 | B | slight |
| pair-17 | M2 | 8.650 | 8.400 | A | slight |
| pair-18 | M3 | 8.775 | 8.775 | tie | none |
| pair-19 | M4 | 8.650 | 9.075 | B | slight |
| pair-20 | M5 | 9.225 | 8.950 | A | slight |
| pair-21 | M1 | 8.725 | 8.925 | B | slight |
| pair-22 | M2 | 9.000 | 7.850 | A | moderate |
| pair-23 | M3 | 8.725 | 8.725 | tie | none |
| pair-24 | M4 | 9.000 | 8.000 | A | moderate |
| pair-25 | M5 | 8.600 | 8.300 | A | slight |
| pair-26 | M1 | 9.250 | 9.000 | A | slight |
| pair-27 | M2 | 8.950 | 8.875 | tie | none |
| pair-28 | M3 | 8.775 | 5.875 | A | decisive |
| pair-29 | M4 | 8.800 | 9.275 | B | moderate |
| pair-30 | M5 | 9.025 | 8.800 | A | slight |
| pair-31 | M1 | 8.550 | 8.750 | B | slight |
| pair-32 | M2 | 8.650 | 8.650 | tie | none |
| pair-33 | M3 | 8.675 | 8.950 | B | slight |
| pair-34 | M4 | 9.575 | 8.950 | A | moderate |
| pair-35 | M5 | 9.075 | 9.175 | B | slight |
| pair-36 | M2 | 8.700 | 8.700 | tie | none |
| pair-37 | M3 | 8.925 | 9.025 | B | slight |
| pair-38 | M4 | 9.125 | 8.900 | A | slight |
| pair-39 | M5 | 8.950 | 9.075 | B | moderate |
| pair-40 | M1 | 8.625 | 9.075 | B | moderate |
| pair-41 | M2 | 9.225 | 8.525 | A | moderate |
| pair-42 | M3 | 8.250 | 9.275 | B | moderate |
| pair-43 | M4 | 9.225 | 9.300 | tie | none |
| pair-44 | M5 | 8.875 | 9.100 | A | slight |

Per-pair dimension scores, per-check marks, and material findings are in
`neutral-label-review-v1.json` and `scores.jsonl`.
