# Source-Grounded Claim Check

Inspect the exact source-free draft before the final answer is written. Do not
rewrite the answer yet.

For each material claim, return:

- `claim`: the draft's proposition;
- `source`: the exact section or official-comment identifier and a short exact
  supporting or conflicting passage;
- `status`: `supported`, `contradicted`, `unresolved`, or `missing`;
- `correction`: the treatment required in the final answer.

Check every topic in the question-specific topic list. Verify each deadline,
trigger, procedure, actual-reasons statement, fixed-fact application, record
statement, and negative recommendation. Use only supplied official authority.
Teaching aids are not authority. Do not infer support merely because a citation
exists. Do not reopen a fixed fact. Return a concise Markdown claim ledger only.
