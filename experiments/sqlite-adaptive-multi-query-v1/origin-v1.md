# SQLite Adaptive Multi-Query Retrieval V1 — Origin

Status: `frozen; not run`

The earlier SQLite experiments found that original-question BM25 is the
retrieval leader, but mean required-authority recall within 8,000 characters is
only `0.283333`. Structured chunking did not help. A fixed cross-encoder,
semantic ranker, hybrid, and one manually written short query rule also failed
their complete advancement gates.

The next bounded hypothesis is different. A model may search separately for
several issue branches, inspect neighboring text, and choose an exact packet
without requiring a new scorer. The user authorized this four-question
mechanism probe to test that hypothesis with Luna Medium.

This experiment does not test legal answers, a law router, semantic retrieval,
or a new ranker. The known-law source subset remains supplied and is an Oracle
boundary. A positive result can authorize only a repeated replication.
