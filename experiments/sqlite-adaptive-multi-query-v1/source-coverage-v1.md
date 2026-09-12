# SQLite Adaptive Multi-Query Retrieval V1 — Source Coverage

Status: `pass`

The treatment receives every complete frozen source in each supplied known-law
subset. It does not receive qrels, excerpts, answer keys, or evaluator labels.
The evaluator-side preflight checked all 47 qrels against the exact source
bytes, offsets, text hashes, and question route. All 47 are present in a source
that Luna can list, search, and read for that question.

The exact control file hash is
`8c69e8644bc10ab9530c9d4450b396404905443eba0d34ad3961b799e30f3091`.
Every control selection reconstructs exactly from the same source files, and
each control packet contains exactly 8,000 source characters.

This is a candidate-availability gate, not a claim that a BM25 query will rank
each unit well. The known-law subset is supplied. Therefore, this experiment
cannot establish a deployable law router.
