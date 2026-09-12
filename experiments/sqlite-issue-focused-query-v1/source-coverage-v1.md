# SQLite Issue-Focused Query Comparison V1 — Source Coverage, Version 1

Status: `pass by exact inherited-source parity`

This experiment acquires no source. It reuses the 13 exact official-source
files and supplied question-to-law routes frozen in
`experiments/sqlite-law-level-retrieval-v1/`. B1 indexes those same routed
sources with the unchanged 1,800-character chunker. R1 uses exactly the first
128 candidates of each complete BM25 ranking, or all candidates when fewer
than 128 match. S1 uses the exact per-question
candidate pools frozen by the rank-depth experiment, 444 candidate instances
in total.

Source coverage is identical by design. The treatment changes query text only.
Exact source, route, source-file, candidate-text, offset, and hash checks are
required before scoring. No network source retrieval is permitted.
