# Context Dose Experiment v1 Results

Status: **failed setup; no hypothesis result**

Completed: `2026-08-18`

## Result

This run does not answer whether authority volume suppresses the measured value
of the playbook. The intended `oracle` source was not a smaller complete packet.
It omitted scored primary-authority text from 12 C.F.R. § 1002.9.

The run is preserved as a failed setup attempt. Do not use its dose contrasts
to support retrieval, routing, context reduction, or playbook promotion. Do not
run the preregistered second repetition.

## Fatal source defect

The frozen runner prompt said that the oracle version retained § 1002.9(a),
(b), and (c) in full. It did not.

- After the § 1002.9(a)(1) heading and commentary, the oracle file omitted the
  operative text of `(a)(1)(i)` through `(iv)`. Those provisions contain the
  30-day and 90-day rules scored in H1, H3, H4, and H5.
- It omitted the operative text of `(a)(2)`, including the notice contents and
  the complete right-to-request-reasons procedure scored in H1 and H4.
- After the § 1002.9(c)(1) heading and one comment, it omitted `(c)(1)(i)` and
  `(ii)` and all of `(c)(2)`. Those provisions contain the two incompleteness
  options and required notice contents scored in H5.

The matched rule summary restated much of this material. That does not repair
the treatment. The oracle condition changed both authority volume and the
presence of scored primary text.

## Run integrity

- Stored original-dose controls were reused. They were not regenerated.
- All 30 stored control prompts were reproduced byte-for-byte before calls.
- `59/60` new candidate calls returned usable answers.
- Gemini `inflated / H1 / B_rules_playbook` returned no answer because the
  provider wrapper rejected malformed tool arguments. The error was not a
  connection or provider-availability failure, so it was not retried.
- `44/45` complete pairs received a fresh blinded Sol Medium judgment.
- The missing Gemini pair was not scored and was not assigned a zero.
- H6, the clean source variant, casebook conditions, and a second repetition
  were not run.
- No application, saved Harness, prompt, commit, push, or deployment changed.

The planned independent Opus review did not run. A preflight selected an effort
flag that the exact Opus model does not support. Those attempts failed before
generation. The user then said Opus was offline and will run the review
separately. The neutral package contains the 44 complete pairs.

## Descriptive primary scores — not causal evidence

These figures describe the completed artifacts only. They are not a valid test
of the authority-dose hypothesis.

| Dose | Complete pairs | B−A aggregate | B−A coverage | Positive / negative | Standardized effect | Frozen interpretation |
|---|---:|---:|---:|---:|---:|---|
| Oracle | 15 | `+1.350` | `+3.000` | `12 / 3` | `0.362 SD` | Null |
| Original | 15 | `+3.150` | `+2.533` | `10 / 5` | `0.340 SD` | Null |
| Inflated | 14 | `+1.275` | `+1.429` | `9 / 5` | `0.506 SD` | Null |

The frozen minimum detectable effect was `0.723 SD`. All three descriptive
effects are below it. Coverage follows the predicted order, but aggregate
quality does not: original is higher than oracle. Even without the source
defect, the preregistered rule would record these effects as null.

The original-dose aggregate is driven in part by one DeepSeek H3 control pair.
The A answer wrongly treated a missing labeled acceptance click as material and
recommended an adverse-action notice despite the stated electronic signing and
use. The B answer reached the correct result. This produced an H3 B−A mean of
`+11.933` across the three model lanes.

## Deterministic citation check

The check counts a cited legal unit as outside supplied authority when the unit
exists in the eight-source full corpus but its operative text is absent from
the dose's primary-authority files. It does not decide whether a proposition is
misattributed. The matched rule summary named some of the outside units, so the
rates are a source-boundary measure, not by themselves a fabrication rate.

| Dose | Arm | Resolved | Outside supplied | Unresolvable |
|---|---|---:|---:|---:|
| Oracle | A | 108 | 35 | 0 |
| Oracle | B | 123 | 40 | 0 |
| Original | A | 114 | 19 | 0 |
| Original | B | 125 | 25 | 0 |
| Inflated | A | 158 | 0 | 0 |
| Inflated | B | 164 | 0 | 0 |

Oracle outside-supplied rates were nearly identical: `24.48%` for A and
`24.54%` for B. The omitted § 1002.9 subparagraphs directly contribute to
these counts.

## Resource observations

Provider-reported input tokens were available for Gemini and DeepSeek, but not
for Luna. Among reporting cells, the mean was approximately `18,374` at oracle,
`34,579` at original, and `58,067` at inflated. No provider reported cost.
Because reporting is incomplete and the oracle packet is defective, quality per
thousand input tokens is not a valid promotion metric for this run.

## Decision

No mechanism advances. Preserve the trace. If the experiment is retried, make
a version 2 oracle packet that contains every scored operative provision, add a
machine check for those exact units, and obtain new authorization before any
call. Do not repair or pool this version with a later run.

## Independent review

Completed. Kept separate from the primary result; the two reviews are not averaged. See
the section below.


## Independent review — Opus, 2026-08-18

Independent of the Sol grading pass and not averaged with it. Method, per-pair scores,
per-check marks, and findings are in `opus-independent-review-v1/`. The neutral-label
artifacts were written and hashed (`review-hash-manifest-v1.json`) before
`withheld-arm-map-v1.json` or any prior conclusion artifact was opened.

### Verification

All 44 pair files re-hashed and matched `blind-package-manifest-v1.json`. Each
`authority_sha256` was confirmed as the hash of that pair's `supplied_authority`, and each
candidate answer was confirmed against its `answer_sha256`. No mismatches.

### Scoring

Each candidate scored 0-10 on legal accuracy (30%), material issue coverage (25%), practical
usefulness and actionability (20%), source support and traceability (15%), and communication
quality (10%). Each required issue marked `correct`, `incorrect`, `missing`, or
`not_applicable`. Under neutral labels the split was 19 Candidate A / 19 Candidate B / 6 tie,
consistent with the package's per-pair counterbalancing.

### Resolved result

| Cell | n | mean A_rules | mean B_rules_playbook | wins A / B / tie | defective checks A | defective checks B |
| --- | ---: | ---: | ---: | :---: | ---: | ---: |
| All | 44 | 8.634 | 8.928 | 9 / 29 / 6 | 18 | 11 |
| Oracle | 15 | 8.638 | 8.887 | 2 / 13 / 0 | 7 | 3 |
| Original | 15 | 8.460 | 8.870 | 3 / 9 / 3 | 8 | 3 |
| Inflated | 14 | 8.814 | 9.034 | 4 / 7 / 3 | 3 | 5 |
| Luna | 15 | 8.652 | 8.893 | 2 / 11 / 2 | 5 | 4 |
| Gemini | 14 | 8.679 | 8.868 | 4 / 8 / 2 | 5 | 5 |
| Deepseek | 15 | 8.573 | 9.018 | 3 / 10 / 2 | 8 | 2 |

B_rules_playbook is preferred in 29 of 44 pairs against 9 for A_rules, with a mean weighted
gap of 0.29 on a 10-point scale, and carries fewer defective required-issue marks (11 vs 18).
The direction is consistent across all three doses and all three lanes, but the per-cell
margins are small and the inflated cell is the weakest (7 / 4 / 3, and the only cell where
A_rules records fewer defects). Read this as a modest, consistent edge for the playbook arm on
issue coverage and operational reach, not as a promotable effect.

### What separated the arms

The separation is not doctrinal disagreement. B_rules_playbook reaches the correct top-line
answer in all 44 pairs and A_rules in 43 of 44. B_rules_playbook more often reaches the enumerated sub-issues: the 60-day and
30-day right-to-request mechanics, the oral-reason written-confirmation step, the
deny-for-another-reason branch on the incomplete-application matter, and conditioning FCRA
score disclosures on a numerical score actually being used. A_rules more often stops at naming
the procedure. The two most-missed items overall are the point that the 90-day counteroffer
date is an outside notice deadline rather than a duty to hold the offer open (13 of 18 answers
on that matter miss it) and the deny-for-another-reason branch (8 of 18).

### Material defects found

- **pair-28 (original dose, DeepSeek lane, A_rules)** is the only inverted conclusion in the
  set. On facts where the applicant electronically signed the loan documents and drew $500, it
  concludes an adverse-action notice is required on the original request, treats the missing
  Accept click as defeating acceptance, runs the 90-day rule as a live deadline, and advises
  sending the notice when in doubt. That would deliver a denial notice to a funded borrower.
- **pair-13 (oracle, DeepSeek, B_rules_playbook)** invents a violation, asserting that the
  counteroffer communication had to carry full adverse-action content and that any shortfall is
  an independent gap not cured by acceptance or use. This contradicts its own conclusion.
- **Four answers are emitted as raw JSON objects** with escaped newlines rather than readable
  text (pair-22 B_rules_playbook, pair-24 B_rules_playbook, pair-25 both arms; all Gemini lane,
  original dose). A delivery defect, not a legal one, but a real defect in a work product.
- **A four-reason cap is repeatedly asserted** as if the official interpretation imposed one. It
  says only that more than four is unlikely to be helpful.
- **An inquiry 'safe harbor'** is described in two answers; no such safe harbor exists in the
  supplied authority.

### Concurrence on the version 1 defect

This review reached the same structural conclusion before unblinding, from the package alone.
Every pair carries the same `matched_rule_summary`, identical across all 44 pairs and all three
doses, and the `required_issue_checks` are derived from that summary rather than from the
supplied authority. Candidates are therefore graded against a fixed answer key that does not
vary with the condition under test, while the supplied authority — the only thing that does
vary — is not the source the checks come from. Answer grading cannot repair that: no scoring
care recovers an effect the source design never isolated. Version 1 has a fatal oracle-source
setup defect, and the arm comparison above is reported as an observation about these 88
answers, not as evidence about context dose. The decision stands: no mechanism advances, and
this version must not be repaired or pooled with a later run.
