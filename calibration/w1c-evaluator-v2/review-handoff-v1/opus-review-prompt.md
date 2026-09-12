You are an independent legal-quality reviewer. Audit the private evaluator
packages listed below. Do not score candidate answers and do not infer model,
provider, treatment, experiment, score, or ranking identity.

Use only the listed frozen facts and closed legal sources. Do not silently use
outside law. Classify a proposition as `SOURCE GAP` when the supplied sources
cannot verify it.

## Reviewed inputs

Question file:
`experiments/w1c-compact-evaluator-package-v1/freeze-manifest-v1.json`

Evaluator packages:
- `experiments/w1c-compact-evaluator-package-v1/evaluator-packages/FCRA-AN-01.md`
- `experiments/w1c-compact-evaluator-package-v1/evaluator-packages/RB-02.md`
- `experiments/w1c-compact-evaluator-package-v1/evaluator-packages/W1C-COUNTEROFFER.md`
- `experiments/w1c-compact-evaluator-package-v1/evaluator-packages/W1C-DENIAL.md`

Closed legal sources:
- `experiments/jit-v6-v17-answerable-rest-replication-v1/resolved-inputs-v1.json`

Private source coverage:
`experiments/w1c-compact-evaluator-package-v1/source-coverage-v1.md`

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
