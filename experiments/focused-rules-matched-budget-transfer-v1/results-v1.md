# Focused Rules Matched-Budget Transfer Results, Version 1

Status: complete; both reviews frozen, unblinded, and reconciled

This is the shared result page. The primary runner and Opus have separate
write areas. Neither reviewer may overwrite the other's findings.

## Frozen experiment

- Primary run status: complete; independent Opus review complete
- Freeze manifest: `freeze-manifest-v1.json`, frozen 2026-08-18T18:18:23Z
- Protocol hash: `e0345fdb01e21e638b947f346449e41be1ed2320a6c5f2cdfd3e163e35c90703`
- Four matters and exposure review: passed before the first candidate call
- Candidate models: exact providers, models, and efforts passed live preflight
- Candidate calls expected: `60`
- Primary Sol judgments expected: `12`
- Independent Opus reviews expected: `12`

## Shared artifact index

| Artifact | Path or status |
|---|---|
| Frozen protocol and inputs | `freeze-manifest-v1.json` |
| Candidate manifests | `candidate-manifest-{luna,deepseek,gemini}-v1.jsonl` |
| Sol judge manifests | `judge-manifest-{luna,deepseek,gemini}-v1.jsonl` |
| Blind Opus package | `blind-opus-package-v1/blind-package-manifest-v1.json` — SHA-256 `307cabb76382c38bf72a4e7fe96eab7f6664bd51be5199a04a9c19e4a959f30b` |
| Withheld arm mapping | `withheld-arm-map-v1.json` — SHA-256 `2c50be52dc65e3cf2b9bb048576fd4dc6201a12cfddd50ae89d2d1c095f9c0aa` |
| Primary analysis | `analysis-v1.json` and `manual-review-v1.md` |
| Independent Opus review (neutral labels, frozen pre-unblinding) | `opus-independent-review-v1.json` — SHA-256 `594065acf9c87bf3bb1b8409a061102c23ecc0fdebe80de7b479cfba43b2aabc` |
| Independent Opus review, readable form | `opus-independent-review-v1.md` — SHA-256 `fbd0c3f6dc0543833ea6b1b80630e02fab8d0671a7ee0207e933352b0d7dbd42` |
| Opus review freeze manifest | `opus-review-freeze-v1.json` |
| Cross-judge secondary analysis (post-unblinding) | `opus-cross-judge-analysis-v1.md` and `opus-cross-judge-analysis-v1.json` — SHA-256 `1fe2b9a589e1f1d2626a4f78ab00062ee4c255759a65658c9474e703480eab48` |

## Primary runner review

Status: complete

All expected usable primary calls completed: 12 shared drafts, 24 memos, 24
final answers, and 12 Sol judgments. The 60 usable candidate outputs required
64 attempts because four provider failures were preserved. A temporary
missing-candidate judge event did not call Sol. The user expressly authorized
the third Gemini memo attempt that completed the last pair.

Sol's overall R-minus-G aggregate is `-0.413`. Dimension deltas are: legal
accuracy `-0.167`; material issue coverage `-1.333`; practical usefulness
`-0.500`; source support `-0.083`; and communication quality `+0.833`.

By model, R-minus-G is Luna `+0.100`, DeepSeek `+2.987`, and Gemini `-4.325`.
By matter, it is RB-11 `-6.183`, RB-13 `+2.183`, CX-09 `+1.800`, and CX-10
`+0.550`. Pair results split evenly: six positive and six negative.

Required-issue totals are G: 74 correct, 1 incorrect, and 3 missing; R: 73
correct, 3 incorrect, and 2 missing. Both arms had zero critical-error guard
failures.

G and R each used 24 incremental candidate calls after the shared drafts. For
the eight paths with provider token data, G used 718,800 tokens and R used
741,081. Luna did not report tokens. Recorded path-latency sums, with shared
draft time attributed to both arms, were 1,556.0 seconds for G and 1,659.4
seconds for R. Mean memo/final lengths were 147.7/378.8 words for G and
224.0/383.2 words for R.

Two outputs exceeded their frozen caps: the DeepSeek RB-13 R memo used 285
words, and the Gemini CX-10 G final used 518 words. One non-empty DeepSeek memo
missed the schema and was preserved.

Manual review found a repeated treatment-caused RB-11 error. DeepSeek R and
Gemini R treated the unstated applicant-residence fact as if it ruled out an
applicant-specific community-property branch. Their G answers preserved that
branch. The manual-review advancement gate therefore fails. Review also found
a shared overstatement in the RB-13 rule summary and a legal-design dispute in
CX-09. See `manual-review-v1.md` for details.

Primary conclusion: R does not advance on the primary evidence. The final
protocol decision remains pending until Opus completes the independent blind
review.

## Independent Opus review

Status: complete

Reviewer: Claude Opus 5 (`claude-opus-5`), second independent review. The
neutral-label artifact `opus-independent-review-v1.json` and its readable form
were written and hashed in `opus-review-freeze-v1.json` before
`withheld-arm-map-v1.json`, `test-protocol-v1.md`, `analysis-v1.json`,
`manual-review-v1.md`, or any Sol output was opened. `results-v1.md` was read
only at the level of its section headings before the freeze.

Exposure disclosure: while enumerating `freeze-manifest-v1.json` top-level keys
to verify artifact hashes and judge identity, the manifest's one-line
`hypothesis` string and the three model lane names were visible. Neither states
a result nor maps any candidate to an arm. All grading was performed on the
blind package alone, so the review is treated as blind.

Package verification: 48 files hashed and matched (12 review inputs, 24
answers, 12 authority files); package manifest SHA-256
`307cabb76382c38bf72a4e7fe96eab7f6664bd51be5199a04a9c19e4a959f30b`; all 13
freeze-manifest artifact hashes matched. A case-insensitive scan of every file
in the package for provider, model, and condition tokens returned zero matches.
Every pair carried neutral labels, matter facts, authority, required-issue
checks, critical-error guards, and two answer hashes.

Opus's overall R-minus-G aggregate is `-0.056`. Dimension deltas are: legal
accuracy `-0.125`; material issue coverage `-0.167`; practical usefulness
`0.000`; source support `+0.208`; and communication quality `-0.083`.

By model, R-minus-G is Luna `-0.056`, DeepSeek `+0.069`, and Gemini `-0.181`.
By matter, it is RB-11 `-0.625`, RB-13 `+0.158`, CX-09 `+0.017`, and CX-10
`+0.225`. Pair preferences were G in six pairs, R in five, and one tie
(`PAIR-11`, Gemini CX-09, where the two answers differed only in citation
density).

Required-issue totals, of 78 items per arm, are G: 76 correct, 0 incorrect, and
2 missing; R: 77 correct, 0 incorrect, and 1 missing. Both arms had zero
critical-error guard failures across all 42 guard evaluations per arm.
No answer in the set approved a prohibited marital-status field, treated a
current account as delinquent, approved "not eligible" as a Regulation B
reason, omitted the FCRA used-score disclosures, or substituted FCRA key
factors for the ECOA specific reason.

Three findings were reached blind and independently match the primary manual
review:

- RB-11 repeated treatment-caused error. The DeepSeek R answer concludes "None
  of the exceptions applies" and the Gemini R answer concludes that "no
  statutory inquiry exceptions apply," both on facts that never state applicant
  residence. Their G answers preserve the branch: the DeepSeek G answer reasons
  that "even if some applicants might fall within the community-property
  residence exception, a required field for every applicant necessarily reaches
  applicants who do not," and the Gemini G answer books the gap under
  "Unresolved Facts" and then supplies the compliant conditional design. The
  Luna R answer preserves the branch. Two of three lanes, same direction, same
  error — matching the primary finding exactly.
- RB-13 shared rule-summary overstatement. The Luna R answer states that "a
  generic 'Other income' question without these examples would not, on the
  supplied authority, trigger this specific notice rule." Comment 5(d)(2)-2
  says a general inquiry about the source of income should be prefaced with the
  disclosure, so this is too broad. The flaw appears on both sides of the
  matter and limits what RB-13 proves.
- CX-09 legal-design dispute. 12 CFR 1002.9(b)(2) states that failure "to
  achieve a qualifying score" is insufficient and comment 9(b)(2)-4 requires
  reasons relating to the factors actually scored, while the fixed facts name
  the threshold as the sole reason. Both Gemini answers require the underlying
  scored factors; all four Luna and DeepSeek answers accept a bare
  score-below-threshold reason. This fork, not the treatment, is the largest
  source of score movement in the CX-09 lane.

The dominant separator across the whole package was source discipline rather
than issue-spotting: a Regulation B official interpretation on "divorced or
widowed" that does not exist in the loaded authority, a citation to 15 U.S.C.
`1681a(k)(1)(A)(iv)` where subparagraph (A) has no clauses, and Supplement I
comment `9(b)(2)-8` ("Automatic denial") used for the ECOA/FCRA
non-substitution rule that lives at `-9`. Two answers cited the internal
"matched rule summary RB-11/RB-13" as if it were authority. These defects fall
on both arms.

Validation note: `blind-package-manifest-v1.json` hashes review inputs and
answers but not `authority.txt`. Authority integrity was still verifiable —
each pair's `review-input.json` carries `authority_path` and
`authority_sha256`, and all 12 matched. Recommend hashing authority in the
top-level manifest next time. Separately, candidate labels were balanced within
each model lane as the protocol requires, but the A/B position is constant
within each matter across all three lanes (RB-11 and CX-09 place R at Candidate
A; RB-13 and CX-10 place G at Candidate A), so any position bias would express
itself as a matter-level effect. No missing artifacts.


## Reconciliation

Status: complete; both reviews frozen and unblinded

| Question | Primary runner | Independent Opus | Reconciled conclusion |
|---|---|---|---|
| Overall R−G direction | `-0.413` (negative) | `-0.056` (negative) | Agree. Both negative. Not judge-dependent. Opus's margin is far smaller, so the honest reading is "negative to null," not "clearly negative." |
| Model-lane agreement | R positive in Luna `+0.100` and DeepSeek `+2.987`; negative in Gemini `-4.325` (2 of 3) | R positive in DeepSeek `+0.069` only; Luna `-0.056`, Gemini `-0.181` (1 of 3) | Agree on DeepSeek (positive) and Gemini (negative); disagree on Luna, where both judges are within `0.1` of zero. Two of three lanes agree. Gate 2 fails because Opus does not reach two positive lanes. |
| Required-issue coverage | G 74 correct, R 73 correct | G 76 correct, R 77 correct | Judge-dependent at item level and null in effect. Neither direction reaches one item per twelve pairs. No reliable R coverage gain. |
| Incorrect issue treatment | R 3 incorrect, G 1 incorrect | R 0 incorrect, G 0 incorrect | Disagree. Opus scored no required issue affirmatively incorrect on either arm, grading the RB-11 residence overstatement as a legal-accuracy and coverage penalty rather than an incorrect item. Direction of the underlying defect is the same. |
| Critical legal errors | 0 for both arms | 0 for both arms | Agree. Zero on both arms under both judges. |
| Advancement rule | Fails | Fails gates 2, 5, and 6 | Fails. |

Do not calculate one average across the two judges. If they disagree, record
the disagreement and adjudicate the item-level reasons.

## Reconciled conclusion

The two reviews agree in overall direction — both put `R-final minus G-final`
at or below zero — and agree in two of three model lanes (DeepSeek positive,
Gemini negative). The Luna lane disagrees in sign but is null under both judges
(`+0.100` and `-0.056`). The outcome is therefore **not** `judge-dependent`;
the sign-agreement condition in the protocol is met.

The judges disagree on magnitude, and that disagreement is explainable. Sol's
`-0.413` is driven by very large per-lane swings (`+2.987` DeepSeek against
`-4.325` Gemini) that Opus does not reproduce; Opus's lane spread is `+0.069`
to `-0.181`. Both judges nevertheless locate the same substantive cause: RB-11
is the negative matter under both (`-6.183` for Sol, `-0.625` for Opus, the
largest negative in each set), and the driver is the same repeated,
treatment-caused legal error in the DeepSeek and Gemini R answers, which Opus
identified blind before seeing the mapping or the primary review.

The two judges appear to disagree on which dimension the focused instruction
helps — Sol records communication `+0.833` and source support `-0.083` for R,
Opus records source support `+0.208` and communication `-0.083`. The secondary
analysis in `opus-cross-judge-analysis-v1.md` shows this is smaller than it
looks: the judges track each other at cell level (`r = +0.846`) and differ
mainly in gain, Sol running about `9.4x` Opus. Rescaled onto one axis, four of
five dimensions agree in sign and the two that flip are both within `0.1` of
zero. Sol's communication gain of `+0.833` is `+0.089` in Opus units. Neither
judge found a real dimension effect, and neither offsets the accuracy and
coverage losses, which are negative under both.

Applying the frozen advancement rule:

1. Sign agreement on overall `R-G` — **met** (both negative).
2. R positive in at least two of three lanes for each judge — **fails**. Sol
   reaches two; Opus reaches one.
3. R does not reduce correct required-issue coverage overall — **fails on the
   primary evidence** (Sol: R 73 against G 74). Opus shows no reduction, so
   this criterion is not met jointly.
4. R does not increase material critical errors — **met** (zero under both
   judges, both arms).
5. Manual review finds no repeated treatment-caused legal error — **fails**.
   The RB-11 residence overstatement recurs in two of three lanes and is
   independently corroborated by the blind Opus review.
6. Gain large enough to justify the instruction as a durable option — **fails**.
   There is no gain to size; both judges place the overall effect at or below
   zero, and R additionally cost more (741,081 against 718,800 tokens on the
   eight paths with provider token data; 1,659.4 against 1,556.0 seconds of
   recorded path latency).

Three gates fail outright and one fails on the primary evidence.

Interpretive caution for the next round: RB-13 and CX-09 are compromised as
evidence for reasons both reviewers found separately. RB-13's frozen rule
summary overstates that a general income question without named examples needs
no notice, contrary to comment 5(d)(2)-2, and the flaw is shared by both arms.
CX-09 contains an unresolved conflict between a fixed fact (the score threshold
is the sole reason) and 12 CFR 1002.9(b)(2) plus comment 9(b)(2)-4 (failure to
achieve a qualifying score is not a sufficient specific reason). Both matters
should be repaired before they are reused, independently of this decision.

## Decision

**The focused-rules memo instruction does not advance.** It is not adopted as a
durable experimental option under `focused-rules-matched-budget-transfer-v1`.

The result is not `judge-dependent`: the two independent reviews agree on the
sign of the overall contrast and on two of three model lanes. The failure is
substantive rather than a scoring artifact — under both judges the focused note
made two of three models overstate a fact the record did not contain, on the
matter where the correct answer depended on preserving an unresolved branch.

Park the instruction with its trace preserved. Do not rerun this comparison on
RB-13 or CX-09 until the rule-summary overstatement and the specific-reason
conflict identified above are repaired.

Strength of the evidence, from `opus-cross-judge-analysis-v1.md`: the *overall*
contrast is a statistical null under both judges (`t = -0.28` Sol, `t = -0.43`
Opus, `n = 12`), not a measured negative. What replicates is the RB-11 effect —
negative in three of three lanes under both judges, about `-1.6 SD` below the
other matters under each independently, and sweeping the three most negative
Opus cells (`p = 0.0045` by rank). The accurate one-line result is "overall
null, with a large replicated harm on one matter," not "R is worse than G." The
harm is traceable to the frozen instruction's own clause directing the memo to
identify "irrelevant branches to avoid," which rewards pruning on the one matter
whose correct answer required preserving an unresolved branch.

Two protocol repairs are indicated before the next comparison. Advancement gate
1 does not test what it appears to: with judges correlated at `r = 0.846`, sign
agreement occurs about `82%` of the time even when the true effect is zero, so
the gate largely measures judge calibration. Gate 6 is written against raw
aggregate points, a unit this run shows to be judge-specific by roughly an order
of magnitude. Restate both in standardized units, ranks, or per-cell sign
counts, and record a minimum-detectable-effect statement before freezing so a
null is recorded as a null.
