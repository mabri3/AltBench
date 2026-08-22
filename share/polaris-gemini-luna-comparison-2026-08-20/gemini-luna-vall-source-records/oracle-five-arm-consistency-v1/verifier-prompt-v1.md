# Source-Grounded Claim Check

Inspect the exact source-free draft before the final answer is written. Do not
rewrite the answer yet.

For each material claim, return:

- `claim`: the draft's proposition;
- `source`: the exact section or official-comment identifier and a short exact
  supporting or conflicting passage;
- `status`: `supported`, `contradicted`, `unresolved`, or `missing`; and
- `correction`: the treatment required in the final answer.

Check every question-specific topic. Apply the fixed facts. Verify the current
neutral-information, disparate-treatment, intentional-proxy, discouragement,
protected-income, age-scoring, judgmental-age, and actual-reasons rules only
when they are relevant to this question. Confirm that the draft does not apply
an older effects-test rule. Distinguish a legal requirement from a prudent
control. Use only supplied official authority. Teaching aids are not authority.
Do not reopen a fixed fact or infer support merely because a citation exists.
Return a concise Markdown claim ledger only.
