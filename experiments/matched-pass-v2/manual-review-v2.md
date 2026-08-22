# Matched-Budget Pass Test Manual Review, Version 2

Status: complete

## Result

Neutral revision did not beat an independent fresh answer at the same
two-call conceptual budget.

- Primary `R-I`: `+0.071` aggregate.
- Win/loss: revision won `7/12` and lost `5/12`.
- Descriptive 90% interval: `-1.884` to `+2.026`.
- Accuracy delta: `0.000`.
- Coverage delta: `0.000`.
- Usefulness delta: `+0.833`.
- Source-support delta: `-0.750`.
- Communication delta: `+0.167`.

The exact direction is slightly positive, but it is too small and too
inconsistent to support a general revision advantage. This conclusion does not
use a minimum-effect discard rule. It uses the observed model, matter, and
content pattern.

## Model Pattern

| Model | R-I | R-A | I-A |
|---|---:|---:|---:|
| Luna | +1.525 | +0.675 | -2.987 |
| Gemini | -0.637 | -1.125 | +0.763 |
| DeepSeek | -0.675 | +2.550 | +0.813 |

Only Luna favored revision over an independent answer. Gemini and DeepSeek
favored independent resampling slightly.

## Matter Pattern

| Matter | R-I |
|---|---:|
| JR-01, voluntary spouse guarantor | +2.917 |
| JR-02, collateral-only signature | -3.817 |
| JR-03, authenticated joint intent | -1.417 |
| JR-04, non-party report purpose | +2.600 |

Revision helped when the first draft contained a useful issue structure that
could be tightened. It hurt on the focused collateral-signature question,
where it often retained unnecessary FCRA or state-law branches. On JR-03,
Gemini's revision retained the first draft's notice and source-allocation
errors, while a fresh answer avoided some of them.

## Direct Revision Result

`R-A` was `+0.700`. This reproduces the direction seen in earlier second-pass
comparisons, but the manual review changes its meaning:

- DeepSeek JR-02 A ended abruptly in the middle of a sentence despite valid
  JSON and a normal provider finish status. R repaired that malformed answer
  and scored `+5.150` over A.
- Excluding that one diagnostic cell, `R-A` is `+0.295` across the other eleven
  cells.
- Luna's revisions were mostly small improvements or ties.
- Gemini's revisions were negative in three of four direct comparisons.

The second pass is useful as a recovery path for a broken or visibly incomplete
answer. It is not a reliable general accuracy or coverage improver here.

## Independent Variation

`I-A` was `-0.471`, but its average absolute cell difference was `3.871`.
Independent answers from the same model, question, sources, and prompt varied
substantially in both directions. This is important context for the earlier
small positive and negative deltas.

## Revision Behavior

Every R answer changed its A draft. No revision was byte-for-byte identical.
Word-level A-to-R similarity ranged from `0.277` to `0.956`.

The changes were often editorial rather than corrective. Revisions commonly:

- improved organization and product steps;
- shortened or clarified role labels;
- retained the first draft's legal branch and source errors;
- added little new material issue coverage.

This explains the dimension pattern: R-I gained usefulness but was flat on
accuracy and coverage and lost source support.

## Repeated Legal Issues

Across A, I, and R, the same weaknesses remained:

- imprecise allocation of duties under `15 U.S.C. § 1681e(a)`;
- overbroad Regulation B or FCRA notice statements for proposed guarantors;
- unnecessary categorical FCRA conclusions in the collateral-only matter;
- treating written instructions and a formal future credit role as cumulative
  universal requirements instead of alternative facts that require a new
  permissible-purpose analysis;
- missing process-version preservation in the joint-intent matter.

Neutral revision did not reliably detect these errors because it had no new
evidence or independent error signal.

## Integrity and Resource Record

- Version 1 stopped during its first matter because A and I did not receive
  the stated 500-word instruction. It remains preserved as a failed setup.
- Version 2 preflight proved the shared limit in A, I, and R and proved that
  only R received A.
- Version 2 completed `36/36` candidate calls and `36/36` judgments.
- There were no connection retries, provider failures, word-limit violations,
  judge errors, or degenerate outputs.
- R had the unavoidable added input of exact A. Actual token and latency use is
  reported in the candidate manifests; no provider reported a dollar cost.

## Durable Interpretation

Confidence is high that neutral revision does not have a general matched-budget
advantage on these four matters. Confidence is moderate that revision remains
valuable as a bounded recovery step for a malformed, incomplete, or otherwise
flagged answer. Confidence is low about other question families and stronger
review instructions because this test used one narrow family and a neutral
revision prompt.

The earlier repeated `C-A` gain should not be erased. It now has a narrower
interpretation: a second pass often scores above its own first draft, but that
does not mean revision is better than spending the same second-call budget on
an independent answer. The next useful work is a selective second-pass trigger
or an independent error signal, not a default extra pass on every answer.
