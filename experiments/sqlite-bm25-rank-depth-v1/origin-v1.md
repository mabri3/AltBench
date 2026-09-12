# SQLite BM25 rank-depth diagnostic — Origin, Version 1

Status: **complete before run**

The completed law-level retrieval probe found that supplied known-law SQLite
BM25 led the tested retrieval arms, but mean recall was only `0.283333`. The
completed legal-structure chunking probe then held BM25 and the supplied source
subsets fixed. Neither paragraph nor subparagraph chunks improved overall
recall or recovered any named split evaluation.

The remaining immediate causes differ. The unchanged ranking can place useful
current chunks below rank 10, or the unchanged query can fail to bring useful
chunks into the matching pool. This diagnostic reads the complete BM25 order
to separate those causes before any reranker or query change is built.

The user authorized design, freeze, execution, analysis, and documentation on
2026-08-24. This is a deterministic mechanism diagnostic. It cannot select an
application default or establish answer quality.
