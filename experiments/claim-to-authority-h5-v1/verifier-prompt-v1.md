# Source-Grounded Claim Check

Inspect the exact draft before the final answer is written. Do not rewrite the
answer yet.

For each material claim, return:

- `claim`: the draft's proposition;
- `source`: the exact section or official-comment identifier and a short exact
  supporting or conflicting passage;
- `status`: `supported`, `contradicted`, `unresolved`, or `missing`;
- `correction`: the treatment required in the final answer.

Check these topics:

1. Whether the application is incomplete and who can provide the missing item.
2. Each option available within 30 days after receiving an incomplete
   application.
3. Every required element of a notice of incompleteness.
4. Whether the fixed email satisfies those elements.
5. The separate consequences of timely response and nonresponse.
6. The deadline triggered if the creditor takes adverse action on the
   incomplete application.
7. The duty for a consumer report the creditor normally obtains itself.
8. The branch where enough information supports denial for another reason.
9. Fixed facts versus unresolved facts. Do not reopen a fixed fact.

Use only supplied official authority. Do not infer support merely because a
citation exists. Return a concise Markdown claim ledger only.
