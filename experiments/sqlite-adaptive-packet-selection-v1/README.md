# SQLite Adaptive Packet Selection V1

Status: `complete; does not advance`

## Decision

Stage 1 proved that adequate packets fit within 8,000 characters. Stage 2
repaired `RB-02:RB-STAGED-SYSTEM` but reduced mean recall from A1's `0.583333`
to `0.497222` and caused material losses. A1 remains the observed leader. S1
does not advance.

## Purpose

Test whether final packet selection can preserve adaptive retrieval gains and
restore the material RB-02 staged-system authority without any new retrieval.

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

Reuse stored B0, A1, searches, reads, sources, and qrels. Change only final
selection. No retrieval, answer, judge, application, plugin, Harness,
dependency, commit, push, or deployment change is allowed.
