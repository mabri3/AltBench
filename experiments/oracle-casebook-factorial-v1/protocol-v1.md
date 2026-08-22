# Corrected-oracle casebook factorial v1

## Question

On a common corrected-oracle and repaired-casebook base, what do the clean rules and the adverse-action playbook add, alone and together?

## Frozen design

- Matters: H1-H5 from the prior Regulation B experiment.
- Lanes: Luna Medium, Gemini 3.7 Flash Medium, and DeepSeek V4 Flash Default.
- Arms: casebook; casebook plus rules; casebook plus playbook; casebook plus rules plus playbook.
- Candidate calls: 60.
- Judge calls: 15 blinded four-way Sol Medium comparisons.
- Opus calls: zero.
- Candidate answer prompt and answer schema remain unchanged.
- Every arm receives the same corrected oracle and repaired casebook.
- The clean rules and playbook are the two factorial treatments.

## Evaluator repair

The private checklist keeps the prior checks and adds three checks for defects found during manual review:

- H3: reject nonexistent or misattributed citations.
- H3: reject advice to send a combined notice after the applicant accepted or used the counteroffer. A combined notice belongs at the time of the counteroffer.
- H4: reject treating a provisional non-CRA disclosure as a substitute for a CRA notice that later becomes required.

These checks are visible only to the judge. They are not candidate context.

## Measures

Report absolute arm scores, all six direct pairwise contrasts, the rules main effect, the playbook main effect, and the rules-by-playbook interaction. Report aggregate and all five rubric dimensions. Keep calls, words, tokens, latency, cost, citation behavior, required-issue status, lane effects, and matter effects outside the quality aggregate.

## Decision rule

A main effect is a promotion signal only if mean coverage improves by at least 2 points, absolute within-judge standardized aggregate effect is at least the frozen 0.723 MDE, and manual review finds no repeated material treatment error. The interaction is descriptive because 15 cells provide limited precision.

Do not pool these results with earlier experiments. They use different context and evaluator conditions.
