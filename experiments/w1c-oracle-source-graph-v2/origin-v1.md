# Wave 1C Oracle Source Graph Applicability Probe — Audit-Driven Repair Loop — Origin

Status: **designing**

## Decision at stake

This experiment can decide whether a source-only graph is ready for a bounded
answer-quality comparison after a real audit-driven repair loop. It cannot
decide production use or application default status.

## Discussion summary

Version 1 failed setup because its three nominal graph versions were independent
resamples. The exact builder-message hashes were identical for each question:

- W1C-DENIAL: `7d63409c81af3f9fcb4d3942bbd7e37f2a29d29fb338555c8534119896fdcbb9`
- W1C-COUNTEROFFER: `22b9af18c20c51110c340e53ec7ae54d28d8f0956a3ed52dfff5bc7e991ce14f`
- W1C-ACCOUNT: `7269e4f50faa49dee5a8cbb205bfbb8a7168b63584b93377bebcb094f38f01a2`

The Version 1 `graph_build()` function accepted only `(qid, version)` and sent
no prior graph or audit. Version 1 is preserved and is not candidate input.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| | | | |

## Unresolved question

Whether a strict, source-closed graph can pass an exact audit after real repair,
and, for passing questions only, whether the graph path improves Luna answers.

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| | |
