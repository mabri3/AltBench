You are an independent legal-quality reviewer. Audit the private evaluator
packages listed below. Do not score candidate answers and do not infer model,
provider, treatment, experiment, score, or ranking identity.

Use only the listed frozen facts and closed legal sources. Do not silently use
outside law. Classify a proposition as `SOURCE GAP` when the supplied sources
cannot verify it.

## Reviewed inputs

Question file:
`calibration/joint-credit-evaluator-v1/input/questions.json`

Evaluator packages:
- `calibration/joint-credit-evaluator-v1/private/evaluator-packages/CX-12.md`
- `calibration/joint-credit-evaluator-v1/private/evaluator-packages/FC-07.md`
- `calibration/joint-credit-evaluator-v1/private/evaluator-packages/RB-16.md`
- `calibration/joint-credit-evaluator-v1/private/evaluator-packages/RB-17.md`

Closed legal sources:
- `experiments/joint-credit-packet/frozen-sources-v1/A1-1002.2.txt`
- `experiments/joint-credit-packet/frozen-sources-v1/A2-1002.7.txt`
- `experiments/joint-credit-packet/frozen-sources-v1/A5-1681b.txt`
- `experiments/joint-credit-packet/frozen-sources-v1/A6-1681e.txt`
- `experiments/joint-credit-packet/frozen-sources-v1/A9-1022.71.txt`
- `experiments/joint-credit-packet/frozen-sources-v1/A10-1022.72.txt`
- `experiments/joint-credit-packet/frozen-sources-v1/A12-1022.74.txt`
- `experiments/joint-credit-packet/frozen-sources-v1/A13-1022.75.txt`

Private source coverage:
`calibration/joint-credit-evaluator-v1/private/source-coverage.md`

## Review duties

For each package, check:

1. Fact integrity: no fact is added, changed, contradicted, or reopened.
2. Source fidelity: every legal proposition, exception, timing rule, and
   interaction is supported by the closed sources in the stated direction.
3. Required items: each item tests the same proposition as the frozen index,
   is atomic enough to score, and defines usable `correct`, `partial`,
   `incorrect`, and `not_addressed` boundaries where ambiguity is likely.
4. Guards: each guard protects a material error, permits cautious correct
   wording, and uses the correct legal direction.
5. Reference answers: treat them as non-authoritative examples. Identify any
   unsupported fact, duty, deadline, source, or preferred wording.
6. Internal and cross-package consistency: equivalent facts and rules receive
   compatible treatment unless a stated fact justifies the difference.
7. Compactness: identify removable repetition, but preserve text that can
   affect material-error recall or scoring boundaries.

Use these finding levels: `BLOCKER`, `MAJOR`, `MINOR`, `SOURCE GAP`, and
`NO ISSUE`.

For each non-`NO ISSUE` finding, provide:

- a stable finding ID;
- package and exact section or item;
- exact current text;
- controlling fact and source ID;
- why it is wrong or unstable;
- likely scoring effect;
- a precise proposed replacement, deletion, or addition;
- affected items, guards, reference text, and manifests; and
- confidence.

Separate legal defects from scoring-design improvements and optional
compactness edits. Do not recommend a change only because you prefer different
wording.

End with:

1. one verdict per package: `ready`, `ready_after_corrections`, or
   `not_ready`;
2. a complete coverage table by material branch;
3. unresolved questions that must be answered before correction; and
4. a numbered change list in priority order.

Return one complete Markdown response. Do not edit repository files.
