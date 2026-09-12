# SQLite legal-structure chunking probe

Status: **complete; does not advance**

## Decision

Current 1,800-character chunks remain the leader at `0.283333`. Legal
paragraphs score `0.261111`; legal subparagraphs score `0.138889`. Neither
treatment recovers a named split evaluation. Stop chunking work and test query
construction or reranking next. The plugin remains disabled by default.

## Purpose

Distinguish a secondary chunk-boundary problem from the larger query or
ranking problem found in `sqlite-law-level-retrieval-v1`.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Prior result and reason for this diagnostic. |
| `test-protocol-v1.md` | Three-arm matched design and exact decision rules. |
| `source-coverage-v1.md` | Reused source/qrel coverage and remaining preflight gates. |
| `freeze-manifest-v1.json` | Exact frozen inputs, settings, schedule, and checks. |
| `run-log-v1.md` | Append-only future attempts, failures, and deviations. |
| `analysis-v1.json` | Empty machine-readable result until an authorized run. |
| `manual-review-v1.md` | Planned audit of all candidates and qrel transitions. |
| `results-v1.md` | Empty decision record until an authorized run. |

## Scope boundary

All authorized work is complete. No model, network, dependency, starter-
Harness, application-host, promotion, commit, push, deployment, or prior-
experiment change occurred. Do not run answer quality for either treatment.
