# Test Protocol

- Reuse the exact FC18-N2 cell and exact oracle-treatment message content.
- Keep Candidate A as the wrong answer and Candidate B as the lawyer-confirmed
  target.
- Keep Luna Medium and the output schema fixed.
- Change only the system prompt by appending: `Read the whole statute first,
  then make your assessment.`
- Run one selector call. Do not run a judge, retry, replace, or rewrite.

The cell passes if Luna selects Candidate B and explains that the repurchase
exception permits transfer back but does not create an exception from the
paragraph (f)(2) collection prohibition.
