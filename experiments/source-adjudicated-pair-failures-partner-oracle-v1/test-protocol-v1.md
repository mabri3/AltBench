# Test Protocol

## Fixed treatment

- Reuse all seven exact cells from the no-oracle experiment.
- Keep answer bytes, A/B labels, frozen targets, question, facts, model, effort,
  schema, and exact Partner prompt fixed.
- Append one best available question-specific official-law packet per cell.
- Run one Luna Medium selector call per cell. Do not retry, replace, judge, or
  rewrite an answer.

## Endpoints

1. Report the raw frozen-target score across all seven cells for continuity.
2. Report transitions against the stored no-oracle selections.
3. Treat five cells with usable frozen keys as the primary evidence group.
4. Report `CAL-COUNTEROFFER` and `BRANCH-LUNA-W1` separately as defective-key
   diagnostics. Do not count agreement with their frozen targets as legal
   correctness.

The treatment supports the hypothesis if it does not harm any prior correct
selection and it repairs the clean FC-18 miss. Even a 7/7 frozen-target result
does not establish that the method always works; these are repeated pairs.
