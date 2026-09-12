# SQLite legal-structure chunking probe — Origin

Status: **ready for no-call preflight**

## Decision at stake

Decide whether legal-structure chunking deserves one experimental retrieval
option and an answer-quality test, or whether AltBench should stop chunking
work and move to query construction or reranking.

## Discussion summary

The completed `sqlite-law-level-retrieval-v1` probe was a valid negative
result. SQLite BM25 beat current lexical retrieval on mean recall, but the
effect changed by question. Even the Oracle known-law arm reached only
`0.283333` mean required-authority recall within 8,000 returned characters.
The swappable plugin boundary and exact provenance worked. The plugin remains
disabled by default.

The user selected the smallest next diagnostic: change chunking only. Compare
the current 1,800-character chunks with legal paragraph and legal subparagraph
chunks. Keep BM25, query construction, questions, sources, supplied known-law
selection, qrels, ten-result limit, and 8,000-character scoring budget fixed.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `sqlite-law-level-retrieval-v1/results-v1.md` | Oracle known-law SQLite led at `0.283333`; global SQLite was `0.227778`; current lexical was `0.097222`. | Valid frozen 12-cell deterministic run. | Four previously tested questions; no answer-quality evidence. |
| `sqlite-law-level-retrieval-v1/manual-review-v1.md` | Three qrels cross current 1,800-character chunk boundaries, but most misses have no returned overlap. | Complete audit of 120 candidates and 47 qrels. | Boundary evidence does not show that a new chunker improves rank. |
| `sqlite-law-level-retrieval-v1/analysis-v1.json` | SQLite gains changed sign by question; law filtering helped only FCRA-AN-01. | Exact stored computation. | The Oracle route is not a learned router. |
| `plugins/sqlite-law-retrieval/plugin.toml` | The retriever is selectable as `plugin:sqlite-law-retrieval` and is off by default. | Verified host boundary. | The frozen plugin supports only the current chunker. |

## Unresolved question

When BM25 searches the correct supplied law subset, does legal-structure
chunking recover authority broadly, or does it only repair the three known
split units?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Query construction | It changes a different mechanism. Run next if chunking does not produce broad recall gains. |
| Reranking | It adds a second rank stage before the smaller chunking cause is isolated. |
| Learned law router | The Oracle route itself remained weak and narrowed only FCRA-AN-01 in practice. |
| Semantic retrieval or graph retrieval | These are larger contrasts and cannot identify whether current chunk cuts caused the named misses. |
| Answer-quality replay | Retrieval adequacy is too low. Run only if a structured chunker clears the frozen broad-improvement rule. |
