# Luna JIT with supplied full Regulation B, Regulation V, and FCRA texts

Status: **failed input-size gate; no legal-quality result**

## Decision

The three-source packet passed legal coverage, but all four Luna map calls
exceeded the provider's 1,048,576-character input limit. No revision or judge
call ran. Full texts must be reduced in active context or accessed through a
bounded external source mechanism. Read `results-v1.md` first.

## Purpose

Determine whether the three complete supplied legal texts can remain uncut for
the next wider question test, or whether source reduction is needed first.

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

Authorized: one Luna Medium map and revision and one Sol Medium judgment for
each of four questions. Excluded: source reduction, prompt changes, additional
questions, models, repetitions, research, and application changes.
