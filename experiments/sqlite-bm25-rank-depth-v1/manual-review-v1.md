# SQLite BM25 rank-depth diagnostic — Manual Review, Version 1

Status: **complete**

## Review coverage

Reviewed four complete rankings, all 444 candidates, all 47 qrel evaluations,
all 30 top-ten misses, all first-overlap and first-80% ranks, and the three
named split evaluations. Candidate source IDs, offsets, exact text, hashes,
and rank sequence passed the runner validation. The four top tens passed exact
stored-C0 parity.

Every qrel reaches at least 80% cumulative coverage at full depth. Therefore
no never-satisfied reason applies. There are no `absent_from_pool` or
`partial_only` misses. The complete item-level record is in
`analysis-v1.json`.

## Matter review

| Question | Top-ten misses | By rank 50 | After rank 50 | Finding |
|---|---:|---:|---:|---|
| W1C-DENIAL | 11 | 4 | 7 | Regulation B timing and two FCRA score units are rankable by 50; most FCRA notice units and adverse-content coverage are deeper. |
| W1C-COUNTEROFFER | 15 | 8 | 7 | Regulation V supplies most top-50 gains; most FCRA notice units remain at ranks 58–90. |
| RB-02 | 2 | 1 | 1 | Timing is at 23; complete adverse-content coverage is at 56. |
| FCRA-AN-01 | 2 | 1 | 1 | Adverse-action definition is at 13; permissible purpose is at 69. |

## Named split review

The Regulation V score-content qrel first overlaps at rank 15 and needs
several current chunks to reach full coverage at rank 40. This is one split
unit that a top-50 reranker could recover.

The Regulation B adverse-content qrel first overlaps at rank 41 for denial and
23 for RB-02. At rank 50 each evaluation has only `0.464677` coverage. The
second required current chunk arrives at rank 108 for denial and rank 56 for
RB-02. These two evaluations remain beyond the proposed top-50 reranking pool.

## Manual decision

The frozen result is mixed. The 14 top-50 recoveries span all four questions,
but they are only 46.6667% of the 30 top-ten misses. The 16 deeper recoveries
also span all four questions. Query construction is not selected because no
miss is absent or permanently partial. A later bounded reranker test must state
its candidate depth and must not assume that rank 50 contains every authority
unit.
