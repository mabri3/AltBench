# Corrected-Oracle Playbook Probe v2 — Sol Results

## Result

The corrected-oracle probe completed with `30/30` candidate answers and `15/15`
blinded Sol Medium judgments. No Opus call was made.

The playbook arm had a small positive direction, but it does not pass the full
promotion screen.

- Rules-only mean: `93.660`.
- Rules-plus-playbook mean: `95.123`.
- B-minus-A aggregate: `+1.463` points.
- Pair results: `11` positive and `4` negative. Sol preferred B in `11` pairs
  and A in `4`; there were no ties.
- Standardized paired effect: `0.438 SD`.
- Frozen minimum detectable effect: `0.723 SD`.
- Decision: treat the aggregate result as a null for promotion.

The material-coverage delta was `+2.133`, so it passed the separate `+2.0`
coverage screen. The benefit is real enough to study, but it is not large or
stable enough to promote the playbook.

## Dimension deltas

All values are rules-plus-playbook minus rules-only on Sol's 0-to-100 scale.

| Dimension | Delta |
|---|---:|
| Aggregate | `+1.463` |
| Legal accuracy | `+1.600` |
| Material issue coverage | `+2.133` |
| Practical usefulness | `+1.600` |
| Source support | `+0.467` |
| Communication quality | `+0.600` |

An exploratory paired 95% interval for the aggregate delta is `-0.387` to
`+3.314`. It crosses zero. The exact two-sided sign-test value for 11 positive
pairs out of 15 is `0.118`. These checks were not separate promotion gates;
they show the uncertainty in this small probe.

## Model-lane results

| Lane | Aggregate delta | B wins | A wins |
|---|---:|---:|---:|
| Luna Medium | `+2.880` | `5` | `0` |
| Gemini 3.7 Flash Medium | `+0.580` | `2` | `3` |
| DeepSeek V4 Flash Default | `+0.930` | `4` | `1` |

The playbook was most consistent for Luna. Gemini was mixed. DeepSeek had four
small-to-moderate gains and one large H3 loss.

## Matter results

| Matter | Aggregate delta | Main observation |
|---|---:|---|
| H1 prequalification denial | `+2.717` | Better operations and issue coverage, but all six answers missed part of the complete right-to-request procedure. |
| H2 generic rate screen | `+1.517` | Both arms were already strong; every required issue was correct. |
| H3 accepted counteroffer | `-2.150` | One DeepSeek playbook answer added a nonexistent citation and unsafe late-notice advice. |
| H4 unaccepted counteroffer and FCRA | `+4.517` | Largest gain. B restored the initial 30-day counteroffer deadline and improved branch coverage. |
| H5 incomplete application | `+0.717` | Small gain. Both arms remained uneven on the independent-other-reason branch and remediation timing. |

## Required-issue results

Across `123` scored issue instances per arm:

| Arm | Correct | Incorrect | Missing |
|---|---:|---:|---:|
| Rules only | `113` | `4` | `6` |
| Rules plus playbook | `117` | `2` | `4` |

The clearest checklist uplift was H4. Rules only had `27` correct, `3`
incorrect, and `3` missing. Rules plus playbook had `31` correct and `2`
missing.

The dominant shared failure was H1 issue 6. None of the six answers gave the
complete optional right-to-request procedure. The matched rules and corrected
authority contained every required detail. This is an attention and execution
failure, not missing rule content.

## Source support

Mechanical citation classification found:

| Arm | Resolves | Outside supplied | Unresolvable |
|---|---:|---:|---:|
| Rules only | `131` | `1` | `0` |
| Rules plus playbook | `173` | `1` | `1` |

The unresolvable playbook citation was DeepSeek H3's nonexistent
`12 C.F.R. § 1002.9(a)(1)(vi)`. The supplied rule is official comment
`9(a)(1)-6`, not paragraph `(vi)`.

## Resource delta

The playbook increased the visible answer length and latency.

- Mean answer length: `566.4` words A versus `663.7` words B, a `17.2%`
  increase.
- Mean candidate latency: `14.93` seconds A versus `17.23` seconds B, a
  `15.4%` increase.
- Gemini and DeepSeek reported input tokens for 20 cells: `201,385` A versus
  `229,537` B, a `14.0%` increase.
- Reported output tokens for those cells were nearly flat: `23,656` A versus
  `23,838` B.
- Luna did not report tokens. Candidate and judge costs were not reported.

The playbook therefore bought a small coverage gain with more input, longer
answers, and more latency. It did not materially improve source support or
communication.

## Decision and next test

Do not promote the playbook. Do not rewrite the matched rules and rerun this
same comparison. The rules already contain the recurring missed details.

The next smallest useful candidate is a short last-mile verification card
placed immediately before final output. It should require the model to:

1. Complete every element of any right-to-request procedure it invokes.
2. Keep the 30-day counteroffer action deadline separate from the 90-day
   outside notice deadline and the offer-open period.
3. Reject nonexistent paragraph and comment citations.
4. Reject advice to send a combined counteroffer notice after the counteroffer
   has already been accepted or used.
5. Preserve all conditions and exclusions before selecting an FCRA branch.

Test that card against a matched same-call control before adding another model
pass. If that does not work, test a source-grounded post-draft verifier against
a matched extra-pass control.

## Interpretation limit

This is a corrected-oracle playbook contrast only. It does not recover the
failed three-dose causal experiment. It must not be pooled with version 1.


## Independent review — Opus, 2026-08-18

Separate from the Sol pass above. Scores are not averaged with Sol's; direction, item-level
findings, and calibration are compared separately at the end of this section. Method, per-pair
scores, per-check marks, and findings are in `opus-independent-review-v2/`. The neutral-label
artifacts were written and hashed (`review-hash-manifest-v2.json`) before
`withheld-arm-map-v2.json`, `results-v2.md`, or any other conclusion artifact was opened.

### Verification

All 15 pair files re-hashed and matched `blind-package-manifest-v2.json`. Each
`authority_sha256` was confirmed as the hash of that pair's `supplied_authority`, and each
candidate answer was confirmed against its `answer_sha256`. No mismatches.

### Neutral-label phase

Each candidate scored 0-10 on legal accuracy (30%), material issue coverage (25%), practical
usefulness and actionability (20%), source support and traceability (15%), and communication
quality (10%). Under neutral labels the split was 3 Candidate A / 9 Candidate B / 3 tie, mean
8.890 against 8.972. Note that this package is not fully counterbalanced: `A_rules` sits in the
Candidate A slot in 8 of 15 pairs, so the neutral split already leaned toward the playbook arm
before resolution.

### Resolved result

| Cell | n | mean A_rules | mean B_rules_playbook | wins A / B / tie | defective checks A | defective checks B |
| --- | ---: | ---: | ---: | :---: | ---: | ---: |
| All | 15 | 8.865 | 8.997 | 3 / 9 / 3 | 6 | 4 |
| Luna | 5 | 8.680 | 8.965 | 0 / 4 / 1 | 3 | 2 |
| Gemini | 5 | 8.960 | 8.955 | 2 / 2 / 1 | 2 | 1 |
| DeepSeek | 5 | 8.955 | 9.070 | 1 / 3 / 1 | 1 | 1 |
| H1 prequalification denial | 3 | 8.767 | 9.067 | 0 / 3 / 0 | 2 | 1 |
| H2 generic rate screen | 3 | 8.858 | 8.692 | 1 / 0 / 2 | 0 | 0 |
| H3 accepted counteroffer | 3 | 8.883 | 8.800 | 1 / 1 / 1 | 0 | 0 |
| H4 unaccepted counteroffer and FCRA | 3 | 8.833 | 9.267 | 0 / 3 / 0 | 3 | 2 |
| H5 incomplete application | 3 | 8.983 | 9.158 | 1 / 2 / 0 | 1 | 1 |

B_rules_playbook is preferred in 9 of 15 pairs, A_rules in 3, with 3 ties, and a mean weighted
gap of +0.132 on a 10-point scale. No answer in either arm reaches a wrong top-line conclusion,
and no required issue is marked `incorrect` for either arm. This is a small positive direction
for the playbook that does not support promotion, which matches the Sol decision.

### Where the arms separated

Not on doctrine. The separation is operational reach: naming the full right-to-request
mechanics rather than the option alone, conditioning FCRA score disclosures on a numerical score
actually being used rather than merely authorized, timestamping the moment a file becomes
complete so the 30-day clock is provable, gating automated file closure on a compliant notice,
and preventing a stale internal 'declined' status from firing a notice to a funded borrower.

### Most-missed item

That the 90-day counteroffer date is an outside notice deadline and not a duty to hold the offer
open is stated in only 1 of 6 answers on H4 — pair-04 `A_rules`. This is the same failure the
Sol next-test card targets at item 2.

### Material defects found

- **pair-08 (Gemini H3, `B_rules_playbook`)** is emitted as a raw JSON object with escaped
  newlines instead of a readable answer. The legal content is correct; the delivery is not.
- **pair-13 (DeepSeek H3, `B_rules_playbook`)** cites a nonexistent `§ 1002.9(a)(1)(vi)` and
  floats sending a notice out of an abundance of caution before walking it back.
- **pair-14 (DeepSeek H4, `A_rules`)** asserts as fact that the creditor used the right-to-request
  option, which the record does not state.
- **pair-09 (Gemini H4, `A_rules`)** attributes the score disclosure to `§ 1681m(a)(1)`.
- **pair-12 (DeepSeek H2, `B_rules_playbook`)** is legally sound but delivered as one unbroken
  block.

Nothing in this package invents a doctrine. That is the sharpest contrast with the v1 answers,
which produced an inverted counteroffer conclusion, an invented inquiry safe harbor, and an
invented counteroffer-notice violation.

### Source-boundary observation

The supplied authority is § 1002.2 and § 1002.9 with their official interpretations. It contains
no FCRA statutory text — no occurrence of `15 U.S.C.` or `1681`, and the only mention of the
Fair Credit Reporting Act is the passing reference in official interpretation 9(b)(2)-9. Three
of the eleven H4 required issues nonetheless test FCRA duties. Those are answerable from the
matched rule summary, which states them, but not from the supplied authority, so candidates
citing § 1681m on H4 are necessarily citing outside the supplied corpus. This is narrower than
the v1 defect: the oracle now contains the Regulation B provisions the Regulation B checks test,
and with a single fixed authority there is no dose contrast for a constant oracle to confound.
It does mean the H4 FCRA items should not be read as evidence about source grounding. It also
means the mechanical citation classification reporting one outside-supplied citation per arm is
measuring something narrower than it appears to.

### Comparison with Sol

**Direction: agrees.** Both passes find a small positive effect for the playbook arm and both
decline to promote. Sol: +1.463 on a 0-100 scale, 11 positive and 4 negative pairs, 0.438 SD
against a 0.723 SD minimum detectable effect. Opus: +0.132 on a 0-10 scale, 9 preferences to 3
with 3 ties.

**Matter-level: mostly agrees.** Both rank H4 as the largest playbook gain and both find H3 the
one matter where rules-only comes out ahead. Both find H2 saturated. The lane pattern also
matches: Luna most consistent for the playbook (Opus 4-0-1, Sol +2.880 with 5 wins), Gemini
mixed (Opus 2-2-1, Sol +0.580 with 3 A wins).

**Item-level: two independent hits, one disagreement.**
- Both passes independently flagged the DeepSeek H3 nonexistent `§ 1002.9(a)(1)(vi)` citation.
- Both identified the incomplete right-to-request procedure on H1 as a dominant shared failure.
- Disagreement on how complete that H1 failure is. Sol reports that none of the six H1 answers
  gave the complete procedure; this review marked 3 of 6 as complete. The gap is the
  oral-reason written-confirmation element: only pair-11 `B_rules_playbook` includes it, so on a
  strict reading Sol is right and this review was lenient on that check.

**Calibration: this review is more lenient than Sol.** Sol recorded 4 `incorrect` marks for
rules-only and 2 for the playbook; this review recorded none in either arm, and its 10 defective
marks are all `missing`. Sol also treated the DeepSeek H3 playbook answer as a clear loss with
unsafe late-notice advice, while this review scored that pair a tie on the view that the
suggestion was hedged and withdrawn in the same breath. Where the two passes differ, Sol is the
stricter grader, and on the H1 right-to-request check Sol is the more accurate one.

### Scope limit

This review covers only the corrected-oracle playbook contrast under a single fixed authority.
It is not pooled with Context Dose Experiment v1, and it cannot establish a three-dose context
effect. The v1 independent review remains separate and its fatal-defect conclusion stands.
