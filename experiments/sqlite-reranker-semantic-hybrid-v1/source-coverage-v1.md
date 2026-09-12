# SQLite reranker, semantic, and hybrid comparison — Source Coverage, Version 1

Status: **pass before run**

The evaluated universe is the unchanged 47 qrels from
`sqlite-law-level-retrieval-v1`. The prior rank-depth diagnostic proves that
all 47 reach at least 80% coverage somewhere in the exact shared chunk pool.

| Question | Qrels | Shared chunks |
|---|---:|---:|
| W1C-DENIAL | 15 | 136 |
| W1C-COUNTEROFFER | 18 | 172 |
| RB-02 | 5 | 57 |
| FCRA-AN-01 | 9 | 79 |

Candidate runners see only questions and exact source chunks. The analyzer
alone reads private qrels after outputs freeze. No answer, evaluator package,
required-item label, or prior conclusion enters candidate scoring.
