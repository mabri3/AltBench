# SQLite BM25 rank-depth diagnostic — Source Coverage, Version 1

Status: **verified before run**

The evaluated universe is the exact 47 question-specific qrels in
`experiments/sqlite-law-level-retrieval-v1/private/qrels-v1.json`. The prior
source-coverage record maps each qrel to exact source ID, offsets, text, and
hash. This experiment does not add or change a legal item.

| Question | Qrels | Candidate-visible law subset |
|---|---:|---|
| W1C-DENIAL | 15 | Regulation B and FCRA |
| W1C-COUNTEROFFER | 18 | Regulation B, FCRA, and Regulation V |
| RB-02 | 5 | Regulation B |
| FCRA-AN-01 | 9 | FCRA |

The candidate-side runner receives only exact questions and frozen sources.
It does not receive qrels, qrel labels, answers, evaluator packages, prior
analysis, or required-item data. The analyzer reads qrels only after rankings
and the top-ten parity record are frozen.

Named split evaluations are `W1C-DENIAL:RB-ADVERSE-CONTENT`,
`W1C-COUNTEROFFER:RBP-SCORE-CONTENT`, and
`RB-02:RB-ADVERSE-CONTENT`.

Gate: **pass**.
