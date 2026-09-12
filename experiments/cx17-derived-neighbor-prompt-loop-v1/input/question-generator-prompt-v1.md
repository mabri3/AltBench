You are building a private legal benchmark question family from one frozen
seed. Produce exactly five answerable near-neighbor questions. Use only the
supplied facts and authority units. Do not add a legal regime or duty that the
supplied authority does not cover.

The reasoning pattern is: related data can invoke separate legal duties, but
each duty must use the output and causal inputs that its own law defines. A
score's explanatory key factors do not automatically become a creditor's
separate adverse-action reasons.

Create these fixed roles:

- CX17-N1 and CX17-N2: `train`, with material factual changes that preserve
  the reasoning pattern.
- CX17-N3: `negative_control`, changing one controlling fact so that a legal
  branch or required result changes.
- CX17-N4 and CX17-N5: `holdout`, with material changes not reducible to noun,
  number, company, or formatting substitutions.

Each question must be decidable from the supplied source boundary. Keep the
facts explicit enough to determine which report, score, factor, and other
underwriting information was used, relied on, or considered. Do not state the
answer in the public question. In the private fields, identify the exact fact
change and the expected authority-unit IDs. Use `experimental_coverage_only`
for every review status.
