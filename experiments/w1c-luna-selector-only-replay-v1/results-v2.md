# W1C Luna Selector Label-Swap Replay — Results, Version 2

Status: **complete; content-following hypothesis supported**

## Result

The exact label swap does not support a general Candidate B preference. Luna
Medium selected the same answer content as version 1 in two of three cells and
selected the frozen lawyer-preferred answer in all three cells.

| Matter | V1 label / answer | V2 label / answer | Same answer | V2 target match |
|---|---|---|---:|---:|
| W1C-DENIAL | B / Statement A | B / control | No | Yes |
| W1C-COUNTEROFFER | B / Statement A | A / Statement A | Yes | Yes |
| W1C-ACCOUNT | B / control | A / control | Yes | Yes |

The predeclared content-following screen passed at `2/3`. The position-bias
screen failed: Candidate B was selected in only one version 2 cell, and only
one answer hash changed.

## Legal-quality result

All three version 2 choices match the frozen prior preference. The selected
profile therefore equals the per-cell target profile from version 1: aggregate
`92.350`; legal accuracy `93.667`; coverage `89.667`; usefulness `92.333`;
source support `93.333`; communication `93.667`.

The denial selector corrected the prior legal error. Its reason expressly
identified the reopened fixed causal fact and delayed release in Statement A.
However, it again chose Candidate B in that cell. The denial result alone is
therefore compatible with both legal re-evaluation and position preference.

## Integrity and resources

- Exact label swap and artifact hashes: passed.
- New Luna Medium calls: `3`.
- New judge calls: `0`.
- Retries, replacements, missing cells, and deviations: `0`.
- Summed selector latency: `28.771` seconds.
- Provider token and monetary-cost totals were not reported.

## Conclusion and limit

The version 1 all-B pattern was not a stable general position effect. Answer
content controlled the choice in counteroffer and account. The combined two-
run evidence is still only one sample per ordering on three old matters. It
does not prove repeatability, new-question transfer, or lawyer readiness.

The smallest next step, if needed, is repeated selectors on the denial pair in
both orders. Do not add debate, synthesis, or new legal material to that test.

