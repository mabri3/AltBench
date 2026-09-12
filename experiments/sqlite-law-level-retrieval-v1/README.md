# Swappable SQLite law-level retrieval probe

Status: **complete; does not advance**

## Decision

The Oracle known-law SQLite arm is the observed retrieval leader, but all arms
have low absolute primary recall. S1 scored `0.283333`, S0 scored `0.227778`,
and current lexical scored `0.097222`. S0 improved two questions and lost two;
S1 improved over S0 only on FCRA-AN-01. Do not promote the plugin or build a
router yet. Test one generic legal-paragraph chunking alternative with the
same SQLite ranker first.

## Purpose

Test whether SQLite FTS5 improves hidden required-authority recall over current
lexical retrieval, and measure the Oracle ceiling from correct law-level source
narrowing. This does not test a router or a legal answer.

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

The new ready plugin remains absent from `config/harness.toml`. No application
code, dependency, model, network call, existing experiment, or default changed.
The authorized next action is the frozen 12-cell deterministic run.
