# SQLite Adaptive Multi-Query Retrieval V1

Status: `complete; treatment does not advance`

## Decision

Adaptive retrieval is the absolute retrieval leader. Mean recall increased from
`0.283333` to `0.583333`, and all four questions improved. The treatment does
not advance to replication because it omitted one material BM25-positive unit
for RB-02 after fully retrieving it. This is a packet-selection and final
coverage-check failure.

## Purpose

Test whether bounded Luna Medium planning, repeated BM25 searches, source reads,
and exact packet assembly improve authority retrieval. The known-law source
subset is supplied, so this does not test a deployable law router.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen quality objective, causal design, and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Exact frozen inputs, models, schedules, and hashes. |
| `run-log-v1.md` | Append-only attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable results and validation. |
| `manual-review-v1.md` | Answer-level legal and judge review. |
| `results-v1.md` | Quality ranking, consistency, evidence, cause analysis, and next test. |

## Scope boundary

The experiment uses four frozen questions, 1,800-character SQLite BM25 chunks,
and an 8,000-character packet. It does not generate legal answers. It does not
use a judge, network research, semantic retrieval, reranking, hybrid fusion, or
a graph. It changes no application or plugin behavior.
