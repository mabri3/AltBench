# SQLite Issue-Focused Query Comparison V1 — Run Log

Status: `complete`

- The four Q1 strings and their nonnumeric review froze before evaluator
  access. Two initially entered word-count fields were corrected to match the
  unchanged text before the query artifact froze.
- Six pre-run focused tests passed. Stored B0, R0, S0, pool-parity, model,
  plugin, source, and qrel hashes matched. Candidate provenance passed.
- Q0 BM25 reproduced all four complete rankings. The reranker and semantic
  cache probes scored locally under offline settings.
- B1, R1, and S1 processes started concurrently. B1 finished first, S1 second,
  and R1 last. R1 scored Q0 diagnostics over the full bounded pools and exactly
  reproduced every stored R0 top-ten order and score before freezing Q1.
- The candidate-only merger ran after all three outputs froze. It produced 24
  planned cells and 240 returned candidates. Only then did the analyzer execute
  against the private qrels.
- Analysis produced 282 qrel-cell evaluations, complete transitions, full-pool
  rank and score diagnostics, and all named split-unit results. The reviewer
  table contains all 282 rows.
- Manual review found two material R1 losses. Thus R1 passes its numeric gate
  but fails the full advancement rule. No treatment advances.
- Seven post-run focused tests, 167 repository tests, the frontend production
  build, exact candidate provenance, exact metric and transition recomputation,
  and `git diff --check` passed.
- There were zero network, model API, legal-answer, judge, paid, retry,
  replacement, or exclusion events. Failed V1 scorer output was not used.
