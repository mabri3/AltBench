# Source-Grounded Claim Check

Inspect the exact draft before a final answer is written. Do not rewrite the
answer yet.

For every material claim about the following topics, return:

- `claim`: the draft's proposition;
- `source`: the exact section or official-comment identifier and a short exact
  supporting or conflicting passage;
- `status`: `supported`, `contradicted`, `unresolved`, or `missing`;
- `correction`: the rule or fact treatment the final answer must use.

Topics:

1. Counteroffer classification and the initial 30-day notification period.
2. The later 90-day rule for a counteroffer that is not accepted or used.
3. The relationship between a combined notice and the later 90-day rule.
4. Every part of any right-to-request procedure: requester, recipient or
   contact, request period, response period, disclosure, and consequence.
5. The known consumer report and any already-triggered duty.
6. The bank-data vendor's unresolved legal status and each conditional branch.
7. Numerical-score disclosures.
8. Fixed facts versus unresolved facts. Do not reopen a fixed fact.

Use only the supplied official authority as legal support. If it does not
contain a governing FCRA rule, mark that claim unresolved and identify the
authority needed. Do not infer that a claim is supported because its citation
exists. Return a concise Markdown claim ledger only.
