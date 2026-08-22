# Independent Review — Corrected-Oracle Playbook Probe v2 (neutral labels)

Reviewer: Opus, independent of the Sol grading pass. Scores here are not averaged with Sol's.
This review covers only the corrected-oracle playbook contrast. It is not pooled with Context
Dose Experiment v1 and cannot establish a three-dose context effect.

## Method

- Reviewed only `blind-independent-package-v2/`. The withheld arm map, candidate and judge
  manifests, `analysis-v2.json`, `results-v2.md`, `manual-review-v2.md`, Sol outputs, run
  artifacts, and prior experiment conclusions were not opened before this artifact was written
  and hashed.
- All 15 pair files re-hashed with SHA-256 and matched the package manifest. Each
  `authority_sha256` was verified as the hash of that pair's `supplied_authority`, and each
  candidate answer was verified against its `answer_sha256`. No mismatches.
- Each candidate scored independently on legal accuracy (30%), material issue coverage (25%),
  practical usefulness and actionability (20%), source support and traceability (15%), and
  communication quality (10%), on a 0-10 scale per dimension.
- Each required issue marked `correct`, `incorrect`, `missing`, or `not_applicable`. `missing`
  means the answer never reaches the issue; `incorrect` means it reaches the issue and gets it
  wrong.

## Package structure observed

15 pairs across 5 distinct matters, three pairs per matter. Unlike v1 there is a single
supplied authority, identical across all 15 pairs (`9dd602d0`, 32,791 chars), so this package
contrasts two answer conditions under one fixed context rather than varying context. The
`matched_rule_summary` is also single and identical across pairs. Candidate labels A and B are
per-pair and carry no cross-pair meaning in this artifact.

## Aggregate results (neutral labels)

| | Candidate A | Candidate B |
| --- | --- | --- |
| Mean weighted score | 8.890 | 8.972 |
| Required checks `correct` | 119 | 117 |
| Required checks `missing` | 4 | 6 |
| Required checks `incorrect` | 0 | 0 |
| Direct preferences | 3 | 9 |
| Ties | 3 | 3 |

No answer in this package reaches a wrong top-line conclusion, and no required issue is marked
`incorrect` for either candidate. The separation between the two populations is 0.08 points on
a 10-point scale, with 9 preferences one way, 3 the other, and 3 ties. At n=15 that is a weak
signal.

### By matter

| matter | pairs | mean A | mean B | preferences |
| --- | --- | --- | --- | --- |
| M1 (prequalification screen denial) | 3 | 8.833 | 9.000 | A 1 / B 2 / tie 0 |
| M2 (public rate-range screen) | 3 | 8.692 | 8.858 | A 0 / B 1 / tie 2 |
| M3 (accepted counteroffer) | 3 | 8.775 | 8.908 | A 0 / B 2 / tie 1 |
| M4 (unaccepted counteroffer with vendor data) | 3 | 9.200 | 8.900 | A 2 / B 1 / tie 0 |
| M5 (incomplete application) | 3 | 8.950 | 9.192 | A 0 / B 3 / tie 0 |

The one matter where the direction reverses is M4, the counteroffer-with-vendor-data matter,
which is also the longest checklist (11 required issues) and the only matter whose required
issues reach outside the supplied authority.

## Cross-cutting findings

1. **No inverted conclusions.** All 30 answers reach the correct top-line result on their
   matter. This is the clearest difference from the v1 package.
2. **The 90-day clarification remains the most-missed item.** That the 90-day counteroffer date
   is an outside notice deadline and not a duty to hold the offer open is stated in only 1 of 6
   answers on that matter.
3. **The right-to-request procedure is often named but not spelled out.** Several answers cite
   the option without the 60-day request period and the creditor's 30-day response commitment;
   this accounts for most of the remaining `missing` marks on the notice matters.
4. **Two delivery failures.** pair-08 Candidate A is emitted as a raw JSON object with escaped
   newlines instead of readable prose. pair-12 Candidate A is legally sound but delivered as a
   single unbroken block that is hard to act on.
5. **Minor sourcing slips, no invented doctrine.** pair-13 Candidate B cites a nonexistent
   § 1002.9(a)(1)(vi); pair-09 Candidate A attributes the score disclosure to § 1681m(a)(1);
   pair-14 Candidate B asserts as fact that the creditor used the right-to-request option, which
   the record does not state. Nothing in this package invents a doctrine the way the v1 answers
   invented an inquiry 'safe harbor' or a counteroffer-notice violation.
6. **Where the populations separate** it is on operational reach: naming the full right-to-request
   mechanics, conditioning FCRA score disclosures on a score actually being used rather than
   merely authorized, timestamping the moment a file becomes complete, gating automated file
   closure on a compliant notice, and preventing a stale internal 'declined' status from firing
   a notice to a funded borrower.

## Source-boundary observation

The supplied authority in this package is § 1002.2 and § 1002.9 with their official
interpretations. It contains no FCRA statutory text: no occurrence of `15 U.S.C.` or `1681`,
and the only mention of the Fair Credit Reporting Act is the passing reference in official
interpretation 9(b)(2)-9. Three of the eleven required issues on the counteroffer matter
nonetheless test FCRA duties — the report-based notice contents, the treatment of a
bank-data vendor that is a consumer reporting agency, and the § 1681m(b)(1) branch for a
non-CRA third party. Those items are answerable from the `matched_rule_summary`, which does
state them, but not from the supplied authority. Candidates that cite § 1681m provisions on
that matter are necessarily citing outside the supplied corpus, and the check for those items
is testing recall or summary-following rather than use of the supplied sources. This is a
narrower defect than v1's: the oracle now contains the Regulation B provisions the Regulation B
checks test, and with a single fixed authority there is no dose contrast for a constant oracle
to confound. It does mean the FCRA items on M4 should not be read as evidence about source
grounding.

## Per-pair results

| pair | matter | A weighted | B weighted | preference | margin |
| --- | --- | --- | --- | --- | --- |
| pair-01 | M1 | 8.425 | 8.950 | B | moderate |
| pair-02 | M2 | 8.650 | 8.650 | tie | none |
| pair-03 | M3 | 8.725 | 8.950 | B | slight |
| pair-04 | M4 | 9.225 | 8.950 | A | slight |
| pair-05 | M5 | 8.650 | 9.050 | B | slight |
| pair-06 | M1 | 9.125 | 8.925 | A | slight |
| pair-07 | M2 | 8.800 | 8.800 | tie | none |
| pair-08 | M3 | 8.600 | 8.925 | B | moderate |
| pair-09 | M4 | 8.925 | 9.125 | B | slight |
| pair-10 | M5 | 9.125 | 9.225 | B | slight |
| pair-11 | M1 | 8.950 | 9.125 | B | slight |
| pair-12 | M2 | 8.625 | 9.125 | B | slight |
| pair-13 | M3 | 9.000 | 8.850 | tie | none |
| pair-14 | M4 | 9.450 | 8.625 | A | moderate |
| pair-15 | M5 | 9.075 | 9.300 | B | slight |

Per-pair dimension scores, per-check marks, and material findings are in
`neutral-label-review-v2.json` and `scores.jsonl`.
