# SQLite reranker, semantic, and hybrid comparison — Protocol, Version 1

Status: **frozen before treatment scoring**

## Decision question

Which of reranking, semantic ranking, or BM25-semantic fusion gives the best
required-authority recall on the four frozen questions, and does it improve
broadly enough to test answer quality?

## Experimental unit and arms

The unit is one question-method result set. Four questions by four arms give
16 analyzed cells. C0 is reused; 12 treatment cells are newly produced.

| Arm | Frozen method |
|---|---|
| C0-bm25 | Stored unchanged BM25 ranks 1–10. |
| R1-cross-encoder | Score the first 128 BM25 candidates with pinned `Xenova/ms-marco-MiniLM-L-6-v2`; return 10. |
| S1-semantic | Score every exact shared chunk with pinned `BAAI/bge-small-en-v1.5`; return 10. |
| H1-rrf-hybrid | Fuse full BM25 and semantic ranks with `1/(60+bm25_rank) + 1/(60+semantic_rank)`; return 10. |

R1 and S1 run concurrently after freeze. H1 is deterministic and runs after
S1 because it needs the semantic order.

## Held constant and separation

Hold exact question text, supplied known-law subsets, sources, current
1,800-character chunks, chunk provenance, qrels, ten returned candidates, and
the 8,000-character budget fixed. The stored pool must contain 444 unique
chunks, and each question's candidate count must equal its indexed chunk
count. Stored C0 parity must already pass.

Candidate runners cannot read qrels, evaluator packages, answers, required
labels, or prior analysis. All candidate outputs freeze before the separate
analyzer reads the exact 47 qrels.

## Endpoints

Primary endpoint: mean per-question required-authority recall within 8,000
returned characters. Secondary endpoint: mean recall across the ten complete
candidates. Report every absolute arm, every question, all qrel gains and
losses, the three named split evaluations, returned characters, local runtime,
and exact provenance.

## Decision rule

Rank arms by primary recall, then recall at 10, then frozen arm order. Always
name the observed leader.

A treatment advances to a separately authorized answer-quality test only if
it improves mean primary recall by at least `+0.10` over C0, improves at least
three of four questions, loses no question, and gains at least one qrel outside
the three named split evaluations. If no arm passes, stop these exact methods.
This run cannot select an application default.

## Failures and scope

There are no automatic retries, replacements, or exclusions. An invalid
model, incomplete pool, provenance error, or missing cell stops the setup or
run. Preserve failures and do not pool a repair.

No model API or paid call is used. The two pinned local models may use their
prepared ignored caches. Do not change plugins, app code, Harness, sources,
qrels, chunking, queries, dependencies, or prior experiments. Do not commit,
push, or deploy.
