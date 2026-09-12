# SQLite Adaptive Packet Selection V1 — Origin

Status: **frozen; not run**

## Decision at stake

Decide whether one bounded selection-only Luna pass can preserve the stored
adaptive-retrieval gains and repair its material final-packet loss. A positive
result may advance only to repeated adaptive-retrieval replication.

## Prior evidence

The completed `sqlite-adaptive-multi-query-v1` probe increased mean recall from
`0.283333` to `0.583333` across the four frozen questions. It improved every
question and recovered 16 BM25 misses. It did not advance because Luna fully
retrieved `RB-02:RB-STAGED-SYSTEM` and then omitted it from the final packet.
Fifteen of 23 remaining misses had full intermediate coverage.

The rank-depth diagnostic showed that the unchanged BM25 matching pool
contains every qrel somewhere, but this experiment does not reopen retrieval.
It uses only the exact stored control, search-result, read, and adaptive-packet
artifacts.

## Why this test has priority

The strongest supported cause is intermediate-to-final transfer, not missing
retrieval for the material RB-02 loss. The smallest discriminating test changes
only packet selection. New search, reranking, semantic retrieval, routing, or a
graph would change the wrong mechanism.

## Rivals

- The 8,000-character budget or stored candidate composition may make an
  adequate packet impossible.
- An adequate packet may be feasible, but Luna may still omit unique authority
  during selection or fail its final coverage check.
- Luna may preserve the material loss but remove another B0- or A1-positive
  authority unit.

## Limits

The supplied known-law subsets remain an upper bound. This is one stored run
per question, one model, and no answer-quality test. It cannot establish
stability, a working router, or an application default.
