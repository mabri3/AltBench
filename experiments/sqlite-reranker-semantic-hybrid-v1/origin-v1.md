# SQLite reranker, semantic, and hybrid comparison — Origin, Version 1

Status: **complete before run**

The rank-depth diagnostic found every one of 47 qrels somewhere in the
unchanged BM25 pool. Fourteen of 30 top-ten misses were fully recoverable by
rank 50, while 16 required a deeper rank. This contradicted query absence but
did not show whether a second scorer can identify the useful chunks.

The user asked whether reranking, semantic search, and a hybrid could be tested
together without rebuilding the system. The user then authorized the combined
experiment. This design reuses the already frozen 444-chunk pool and runs the
two local scoring lanes concurrently. It changes no product code or plugin.

The decision is which tested retrieval method gives the strongest required-
authority recall on these four questions, and whether the improvement is broad
enough to justify a separate answer-quality test.
