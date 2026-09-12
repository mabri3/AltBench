# W1C Luna Selector Label-Swap Replay — Manual Review, Version 2

Status: **complete; content-following hypothesis supported**

## Findings

| Matter | Version 1 choice | Version 2 choice | Same answer | Target match |
|---|---|---|---:|---:|
| W1C-DENIAL | Candidate B / Statement A | Candidate B / control | No | Yes |
| W1C-COUNTEROFFER | Candidate B / Statement A | Candidate A / Statement A | Yes | Yes |
| W1C-ACCOUNT | Candidate B / control | Candidate A / control | Yes | Yes |

The denial row needs a precise interpretation. The version 2 selector did not
retain the version 1 answer there. It again selected Candidate B, but Candidate
B now contained control. Therefore two cells followed content and one cell
followed position. The primary content-following rule is met at `2/3`, not
`3/3`.

The denial reason correctly identified the version 1 miss: Statement A treated
the fixed causal link as uncertain and would delay release. The legal choice
is improved, but the repeated Candidate B label means the denial cell alone
does not distinguish fresh legal correction from position preference.

Across the three cells, the exact position-bias rule is not met because only
one changed answer hash while Candidate B was selected once in version 2.
Content following is supported by the two exact same-answer hashes. The full
pattern does not prove deterministic stability.

No prior target or score required correction. All version 2 choices match the
frozen lawyer-preferred target.

