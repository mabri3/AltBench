# SQLite reranker, semantic, and hybrid comparison V2 — Source Coverage

Status: **pass before run**

V2 uses the unchanged 47 exact qrels and 444 exact shared chunks. The prior
rank-depth diagnostic proves that all qrels reach 80% coverage somewhere in
this pool.

| Question | Qrels | Chunks |
|---|---:|---:|
| W1C-DENIAL | 15 | 136 |
| W1C-COUNTEROFFER | 18 | 172 |
| RB-02 | 5 | 57 |
| FCRA-AN-01 | 9 | 79 |

Candidate scorers receive questions and chunks only. Qrels remain private
until all candidate output freezes.
