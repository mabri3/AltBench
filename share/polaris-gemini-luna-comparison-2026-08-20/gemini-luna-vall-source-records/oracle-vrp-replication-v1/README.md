# Oracle Rules-Plus-Playbook Replication

Status: **complete**

## Decision

VRP is the observed leader on the fresh five-matter, two-model test. It scored
`93.460`, ranked first for Luna and Gemini, led four of five pooled dimensions,
and had no incorrect required item. This supports VRP as the working hypothesis for
one more fresh replication. It does not authorize application integration,
routing, or a default.

Read `results-v1.md` first. Read `manual-review-v1.md` for answer-level errors,
item categories, and cause analysis. `analysis-v1.json` is the machine-readable
score record.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen quality objective, causal design, and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Exact frozen inputs, models, schedules, and hashes. |
| `run-log-v1.md` | Attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable results and validation. |
| `manual-review-v1.md` | Complete answer-level legal and judge review. |
| `results-v1.md` | Quality ranking, consistency, evidence, cause analysis, and next test. |

## Scope boundary

This experiment changed only experiment-local records and the required control
plane. It did not change application code, packet routing, an application
default, or a provider endpoint. It made no DeepSeek or Opus call. It did not
commit, push, or deploy.
