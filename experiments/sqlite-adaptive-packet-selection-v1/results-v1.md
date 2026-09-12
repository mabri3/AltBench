# SQLite Adaptive Packet Selection V1 — Results

Status: **complete; does not advance**

## Decision

The 8,000-character budget is sufficient, but Luna's selection-only pass is
not reliable enough. Stored A1 remains the observed recall leader at
`0.583333`. S1 scored `0.497222`; B0 scored `0.283333`.

S1 repaired `RB-02:RB-STAGED-SYSTEM`, but it caused material losses against
both B0 and A1. It does not advance to repeated adaptive-retrieval replication.
Because Stage 1 proved adequate packets exist, the supported cause is model
packet selection and final coverage checking, not budget feasibility.

## Stage 1 — exact feasibility

| Question | Stored A1 recall | Best possible recall | Adequate recall | Adequate characters | Feasible? |
|---|---:|---:|---:|---:|---|
| W1C-DENIAL | 0.533333 | 0.533333 | 0.533333 | 6,863 | Yes |
| W1C-COUNTEROFFER | 0.333333 | 0.500000 | 0.444444 | 7,917 | Yes |
| RB-02 | 0.800000 | 1.000000 | 1.000000 | 6,272 | Yes |
| FCRA-AN-01 | 0.666667 | 1.000000 | 1.000000 | 7,433 | Yes |

The adequate-packet rule conservatively required every B0- or A1-positive
exact qrel, plus the staged-system unit. Oracle unit choices remained private.

## B0, A1, and S1 recall

| Question | B0 | A1 | S1 | S1 − B0 | S1 − A1 |
|---|---:|---:|---:|---:|---:|
| W1C-DENIAL | 0.200000 | 0.533333 | 0.133333 | -0.066667 | -0.400000 |
| W1C-COUNTEROFFER | 0.111111 | 0.333333 | 0.388889 | +0.277778 | +0.055556 |
| RB-02 | 0.600000 | 0.800000 | 0.800000 | +0.200000 | 0.000000 |
| FCRA-AN-01 | 0.222222 | 0.666667 | 0.666667 | +0.444445 | 0.000000 |
| **Mean** | **0.283333** | **0.583333** | **0.497222** | **+0.213889** | **-0.086111** |

S1 improved on A1 only for W1C-COUNTEROFFER, tied two questions, and was much
worse for W1C-DENIAL. It also fell below B0 for W1C-DENIAL.

## Advancement rule

| Gate | Required | Observed | Result |
|---|---|---|---|
| Adequate packet feasible | All questions | 4 of 4 | Pass |
| S1 recall versus A1 | No question lower | W1C-DENIAL lower by 0.400000 | **Fail** |
| Material loss versus B0 or A1 | None | Several material losses | **Fail** |
| Staged-system authority | Recovered | Coverage 0.915709 | Pass |
| Broad improvement over B0 | Preserved | Mean +0.213889, but one question regressed | **Fail** |
| Valid exact packets | 4 of 4 | 4 of 4 | Pass |

## Every S1 gain

### B0 → S1 gains

- `W1C-DENIAL:RB-COMPLETE-TIMING`
- `W1C-COUNTEROFFER:RB-ACCEPTED-COUNTEROFFER`
- `W1C-COUNTEROFFER:FCRA-NOTICE-TRIGGER`
- `W1C-COUNTEROFFER:FCRA-SCORE-CROSSREF`
- `W1C-COUNTEROFFER:FCRA-CRA-CONTENT`
- `W1C-COUNTEROFFER:FCRA-REPORT-RIGHTS`
- `W1C-COUNTEROFFER:RBP-GENERAL-CONTENT`
- `W1C-COUNTEROFFER:RBP-CLOSED-END-TIMING`
- `RB-02:RB-COMPLETE-TIMING`
- `FCRA-AN-01:FCRA-NOTICE-TRIGGER`
- `FCRA-AN-01:FCRA-SCORE-CROSSREF`
- `FCRA-AN-01:FCRA-CRA-CONTENT`
- `FCRA-AN-01:FCRA-REPORT-RIGHTS`

### A1 → S1 gains

- `W1C-COUNTEROFFER:RB-ACCEPTED-COUNTEROFFER`
- `W1C-COUNTEROFFER:FCRA-REPORT-RIGHTS`
- `W1C-COUNTEROFFER:RBP-CLOSED-END-TIMING`
- `RB-02:RB-STAGED-SYSTEM`

## Every S1 loss

### B0 → S1 losses

- `W1C-DENIAL:RB-PRINCIPAL-REASONS`
- `W1C-DENIAL:RB-ACTUAL-FACTORS`
- `W1C-COUNTEROFFER:RBP-COVERAGE`
- `W1C-COUNTEROFFER:RBP-GENERAL-RULE`

### A1 → S1 losses

- `W1C-DENIAL:RB-PRINCIPAL-REASONS`
- `W1C-DENIAL:RB-ACTUAL-FACTORS`
- `W1C-DENIAL:FCRA-NOTICE-TRIGGER`
- `W1C-DENIAL:FCRA-SCORE-CROSSREF`
- `W1C-DENIAL:FCRA-CRA-CONTENT`
- `W1C-DENIAL:FCRA-REPORT-RIGHTS`
- `W1C-COUNTEROFFER:RB-ACTION-TIMING`
- `W1C-COUNTEROFFER:RBP-GENERAL-RULE`
- `RB-02:RB-ADVERSE-CONTENT`

Manual review found material losses in both comparisons. The detailed review
is in `manual-review-v1.md`.

## Named units

| Unit | A1 coverage | S1 coverage | Result |
|---|---:|---:|---|
| `W1C-DENIAL:RB-ADVERSE-CONTENT` | 0.000000 | 0.464677 | Still missed |
| `W1C-COUNTEROFFER:RBP-SCORE-CONTENT` | 0.149505 | 0.149505 | Still missed |
| `RB-02:RB-ADVERSE-CONTENT` | 1.000000 | 0.464677 | Regressed to missed |
| `RB-02:RB-STAGED-SYSTEM` | 0.000000 | 0.915709 | Recovered |

The correction exchanged one RB-02 authority unit for another. The feasible
Oracle packet proves both could have fit together.

## Precision and packet size

| Arm | Mean recall | Mean precision | Mean unrelated rate | Mean characters |
|---|---:|---:|---:|---:|
| B0 | 0.283333 | 0.199500 | 0.800500 | 8,000.00 |
| A1 | 0.583333 | 0.397423 | 0.602576 | 7,434.50 |
| S1 | 0.497222 | 0.378142 | 0.621858 | 7,326.75 |

S1 did not improve precision over A1. Its smaller mean packet did not justify
the lost authority under any frozen tradeoff rule.

## Resource measurements

| Question | Calls | Packet characters | Session latency |
|---|---:|---:|---:|
| W1C-DENIAL | 1 | 6,975 | 31.630 s |
| W1C-COUNTEROFFER | 1 | 7,885 | 43.243 s |
| RB-02 | 1 | 7,847 | 19.191 s |
| FCRA-AN-01 | 1 | 6,600 | 22.293 s |
| **Total** | **4** | **29,307** | **116.358 s summed** |

The four calls ran concurrently. The longest session was 43.243 seconds. All
four outputs were valid on attempt 1. There were no retries, provider failures,
invalid IDs, duplicates, over-budget packets, retrieval calls, legal-answer
calls, judge calls, or network calls.

The provider returned latency only. Tokens and monetary cost are unavailable,
not zero.

## Cause analysis

| Hypothesis | Evidence | Status |
|---|---|---|
| The budget prevents correction. | Adequate packets exist for all four questions; RB-02 can cover all five qrels in 6,272 characters. | Contradicted |
| S1 can preserve A1 and restore staged-system authority. | It restored staged-system authority but lost nine A1-positive units and four B0-positive units. | Contradicted |
| The model's packet selection or final coverage check fails. | S1 omitted known feasible units and selected peripheral replacements. The largest loss was W1C-DENIAL. | Supported |
| The evaluator caused the result. | Exact metrics and both transition sets recomputed; no qrel or provenance error was found. | Contradicted |

## Integrity and limits

All model calls, prompts, raw outputs, metrics, selected IDs, exact spans, and
hashes are preserved. The candidate runner had no qrel, feasibility, search,
or read access. The initial metadata-only qrel inspection deviation is recorded:
it exposed only container keys and four counts, not substantive qrel content,
and deterministic builder-isolation tests passed.

Verification passed: 10 focused experiment tests, 167 full repository Python
tests, the frontend production build, and `git diff --check`. A browser demo
was not run because no application behavior changed.

This is one selection call per previously tested question, one model, supplied
known-law subsets, and no legal-answer test. It is not stability evidence and
does not test a deployable router.

## Next step

Stop this free-form selection method. Do not repeat it unchanged and do not add
a graph, router, semantic model, reranker, or larger architecture.

A later experiment would need a new discriminating hypothesis at the selection
boundary, such as a candidate-visible issue-to-unit ledger before packing.
That is not authorized by this result and would require a new protocol.

## Simple explanation

All the needed pages fit in the folder. The model added the page we wanted, but
threw away several other important pages. The folder was big enough. The model
packed it badly.
