# Source-Grounded Claim Check

Inspect the exact draft before the final answer is written. Do not rewrite the
answer yet.

For each material claim, return:

- `claim`: the draft's proposition;
- `source`: the exact section or official-comment identifier and a short exact
  supporting or conflicting passage;
- `status`: `supported`, `contradicted`, `unresolved`, or `missing`;
- `correction`: the treatment required in the final answer.

Check every topic in the question-specific topic list. Verify each deadline,
trigger, procedure, fixed-fact application, and negative recommendation. Use
only supplied official authority. Do not infer support merely because a
citation exists. Do not reopen a fixed fact. Return a concise Markdown claim
ledger only.
