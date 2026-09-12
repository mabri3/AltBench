# SQLite Adaptive Packet Selection Sol High V1 — Results, Version 1

Status: **complete; selector-model escalation stops**

## Decision

Changing only the selector from Luna Medium to Sol High did not fix free-form
packet selection. H1 scored `0.491667`, slightly below L1 at `0.497222` and
well below A1 at `0.583333`. A1 remains the observed leader. Stop selector-
model escalation. If packet selection is tested again, change the visible
selection structure, such as an issue-to-unit ledger, not model strength alone.

## Recall by question

| Question | B0 | A1 | L1 | H1 | H1−L1 | H1−A1 | H1−B0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| W1C-DENIAL | 0.200000 | 0.533333 | 0.133333 | 0.400000 | +0.266667 | -0.133333 | +0.200000 |
| W1C-COUNTEROFFER | 0.111111 | 0.333333 | 0.388889 | 0.388889 | 0.000000 | +0.055556 | +0.277778 |
| RB-02 | 0.600000 | 0.800000 | 0.800000 | 0.400000 | -0.400000 | -0.400000 | -0.200000 |
| FCRA-AN-01 | 0.222222 | 0.666667 | 0.666667 | 0.777778 | +0.111111 | +0.111111 | +0.555556 |
| **Mean** | **0.283333** | **0.583333** | **0.497222** | **0.491667** | **-0.005555** | **-0.091666** | **+0.208334** |

H1 helped two questions relative to L1, tied one, and substantially harmed
RB-02. The question-level instability defeats a model-capability explanation.

## Frozen gates

| Gate | Required | Observed | Result |
|---|---|---|---|
| H1 versus A1 | No question lower | Denial -0.133333; RB-02 -0.400000 | Fail |
| Material loss versus B0 or A1 | None | Eight unique material losses | Fail |
| Staged-system authority | Recovered | 0.084291 coverage | Fail |
| Broad B0 improvement | Preserve across questions | Mean improved, but RB-02 fell -0.200000 | Fail |
| Exact valid H1 packets | 4 of 4 | 4 of 4 on attempt 1 | Pass |

The conclusion is not `selection capability supported`.

## Packet quality and size

| Arm | Mean recall | Mean precision | Mean unrelated rate | Mean characters |
|---|---:|---:|---:|---:|
| B0 | 0.283333 | 0.199500 | 0.800500 | 8,000.00 |
| A1 | 0.583333 | 0.397423 | 0.602576 | 7,434.50 |
| L1 | 0.497222 | 0.378142 | 0.621858 | 7,326.75 |
| H1 | 0.491667 | 0.349892 | 0.650108 | 7,519.50 |

H1 was also less precise than L1 and A1. No frozen tradeoff rule gives packet
size or precision power to excuse lost authority.

## Every gain and loss

H1 gained 16 units and lost 4 against B0; gained 4 and lost 6 against A1; and
gained 6 and lost 3 against L1. Exact transition rows and coverage values are
in `analysis-v1.json` and `qrel-review-v1.json`.

Against A1, gains were:

- `W1C-COUNTEROFFER:RB-ACCEPTED-COUNTEROFFER`
- `W1C-COUNTEROFFER:FCRA-REPORT-RIGHTS`
- `W1C-COUNTEROFFER:RBP-CLOSED-END-TIMING`
- `FCRA-AN-01:FCRA-KEY-FACTOR-ORDER`

Against A1, losses were:

- `W1C-DENIAL:RB-PRINCIPAL-REASONS`
- `W1C-DENIAL:RB-ACTUAL-FACTORS`
- `W1C-COUNTEROFFER:RB-ACTION-TIMING`
- `W1C-COUNTEROFFER:RBP-GENERAL-CONTENT`
- `RB-02:RB-COMPLETE-TIMING`
- `RB-02:RB-ADVERSE-CONTENT`

Against L1, gains were the four W1C-DENIAL FCRA notice units,
`W1C-COUNTEROFFER:RBP-GENERAL-RULE`, and
`FCRA-AN-01:FCRA-KEY-FACTOR-ORDER`. Losses were
`W1C-COUNTEROFFER:RBP-GENERAL-CONTENT`, `RB-02:RB-COMPLETE-TIMING`, and
`RB-02:RB-STAGED-SYSTEM`.

The complete B0 gain and loss lists are machine-readable in `analysis-v1.json`.
All losses, including overlapping comparator losses, received manual review.

Against B0, gains were:

- `W1C-DENIAL:RB-COMPLETE-TIMING`
- `W1C-DENIAL:FCRA-NOTICE-TRIGGER`
- `W1C-DENIAL:FCRA-SCORE-CROSSREF`
- `W1C-DENIAL:FCRA-CRA-CONTENT`
- `W1C-DENIAL:FCRA-REPORT-RIGHTS`
- `W1C-COUNTEROFFER:RB-ACCEPTED-COUNTEROFFER`
- `W1C-COUNTEROFFER:FCRA-NOTICE-TRIGGER`
- `W1C-COUNTEROFFER:FCRA-SCORE-CROSSREF`
- `W1C-COUNTEROFFER:FCRA-CRA-CONTENT`
- `W1C-COUNTEROFFER:FCRA-REPORT-RIGHTS`
- `W1C-COUNTEROFFER:RBP-CLOSED-END-TIMING`
- `FCRA-AN-01:FCRA-NOTICE-TRIGGER`
- `FCRA-AN-01:FCRA-SCORE-CROSSREF`
- `FCRA-AN-01:FCRA-CRA-CONTENT`
- `FCRA-AN-01:FCRA-REPORT-RIGHTS`
- `FCRA-AN-01:FCRA-KEY-FACTOR-ORDER`

Against B0, losses were:

- `W1C-DENIAL:RB-PRINCIPAL-REASONS`
- `W1C-DENIAL:RB-ACTUAL-FACTORS`
- `W1C-COUNTEROFFER:RBP-COVERAGE`
- `RB-02:RB-STAGED-SYSTEM`

## Split and staged units

None of the three named split units reached 80% under H1. Coverage was
`0.464677`, `0.000000`, and `0.000000`. H1 also missed
`RB-02:RB-STAGED-SYSTEM` at `0.084291`, reversing L1's `0.915709` recovery.

## Resource measurements

| Question | Calls | Characters | Latency |
|---|---:|---:|---:|
| W1C-DENIAL | 1 | 6,934 | 54.924 s |
| W1C-COUNTEROFFER | 1 | 7,899 | 96.344 s |
| RB-02 | 1 | 7,359 | 36.576 s |
| FCRA-AN-01 | 1 | 7,886 | 27.765 s |
| **Total** | **4** | **30,078** | **215.609 s summed** |

The calls ran concurrently. Longest wall-clock call latency was 96.344 seconds.
There were no retries or errors. The provider returned latency only. Tokens and
monetary cost are unavailable, not zero.

## Cause analysis

The budget cause is contradicted. Exact complete units were available, H1 left
101 to 1,066 characters unused, and prior exact enumeration proved adequate
packets fit. Schema, wrapper, fabricated-ID, duplicate-ID, and provenance
causes are also contradicted.

The verified failure is unit selection. Sol omitted complete units and chose
partial, neighboring, or peripheral units. For staged-system authority, it
selected the 8.4% tail and omitted the unit with the other 91.6%. Because the
frozen output contains IDs but no rationale, whether Sol failed to see each
issue or saw it and declined the unit remains unknown.

## Integrity and limits

All 40 prior manifest hashes passed before setup. The exact prior prompt and
complete resolved messages were reused. H1 had no path to evaluator-private
data or Luna selections. Four of four exact packets were frozen before qrel
access. There was no retrieval, legal answer, judge, retry, fallback, or
application call.

This is one call per four previously tested questions. It does not establish
stability or answer quality.

Verification passed: six focused tests, 167 full repository Python tests, the
frontend production build, `git diff --check`, and the final forced Graphify
refresh. No browser demo was needed because application behavior did not
change.

## Next step

Retain A1 as the observed leader and stop selector-model escalation. A later
selection diagnostic should expose a neutral issue-to-unit ledger and test
coverage checking directly. Do not repeat the unchanged free-form selector or
try a still stronger selector model from this result.

## Simple explanation

The smarter packer did not pack the folder better. It found some pages that the
first packer missed, but it threw away other important pages. On average, it
did a little worse. The problem is the packing method, not only the packer.
