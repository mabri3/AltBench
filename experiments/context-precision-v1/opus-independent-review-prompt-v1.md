# Independent Review Handoff — Context Dose Experiment v1

Review only the neutral package at
`blind-independent-package-v1/blind-package-manifest-v1.json`.

Do not open `withheld-arm-map-v1.json`, any candidate or judge manifest,
`analysis-v1.json`, `results-v1.md`, `manual-review-v1.md`, Sol outputs, logs,
or prior experiment conclusions before your review is complete and hashed.

For each of the 44 neutral pairs:

1. Verify the pair file hash and authority hash against the package manifest.
2. Score each candidate independently on legal accuracy, material issue
   coverage, practical usefulness and actionability, source support and
   traceability, and communication quality.
3. Apply weights of 30%, 25%, 20%, 15%, and 10% in that order.
4. Mark each required issue `correct`, `incorrect`, `missing`, or
   `not_applicable`.
5. State a direct preference or tie and give material findings.

Write neutral-label results first. Hash the complete review artifact before
opening the withheld map. Then resolve the mapping and add a separate
independent-review section to `results-v1.md`. Do not average your scores with
Sol. Preserve the conclusion that version 1 has a fatal oracle-source setup
defect; answer grading cannot repair that design.

