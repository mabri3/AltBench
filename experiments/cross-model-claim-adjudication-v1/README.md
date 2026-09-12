# Cross-Model Claim Adjudication V1

Status: **Version 1 failed setup; Version 2 complete**

## Decision

DeepSeek V4 Flash and Kimi K3 independently selected direct in all four cells.
Both score `91.563` under the frozen Sol evaluator, fail the Terra G2 gate, and
do not advance. Their shared Terra reasoning also exposes a plausible evaluator
defect: the official statute does not expressly state the direct-collection ban
required by the generated FC18-N2 key. Audit that oracle before another loop.

## Purpose

Test whether model-family diversity improves legal branch selection without
debate context, answer rewriting, voting, or judge assistance.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md`, `test-protocol-v2.md` | Frozen design and the transport-only Version 2 correction. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json`, `freeze-manifest-v2.json` | Exact frozen inputs, models, schedules, hashes, and transport correction. |
| `run-log-v1.md`, `run-log-v2.md` | Failed setup and complete Version 2 run history. |
| `analysis-v2.json`, `analysis-reconciliation-v2.json` | Machine result and preserved W1 classification correction. |
| `manual-review-v2.md` | Complete answer-level, evidence, and evaluator review. |
| `results-v1.md`, `results-v2.md` | Failed setup and final experiment result. |

## Scope boundary

The experiment changed only this folder and required control-plane records. It
made no application, prompt-default, source, dependency, plugin, prior
artifact, commit, push, or deployment change.
