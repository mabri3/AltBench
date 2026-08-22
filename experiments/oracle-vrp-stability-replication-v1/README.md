# Oracle Verifier-Packet Stability Replication

Status: **complete**

## Decision

VRP did not repeat as the stable generic winner. VALL ranked first under the
primary Sol Medium judge. VC ranked first under the required Sol High check.
VR ranked second under both judges. No arm had an incorrect required item or a
critical-guard breach. Do not select an application default or build routing
from this result.

## Purpose

This experiment tested all six oracle verifier packets on five new Regulation B
questions. It asked whether the prior VRP lead would repeat for Luna and Gemini
when all legal materials were complete and checked before candidate calls.

## Main artifacts

| Artifact | Purpose |
|---|---|
| `results-v1.md` | Decision, rankings, dimensions, errors, cause analysis, and next test. |
| `analysis-v1.json` | Machine-readable scores, contrasts, item states, and resources. |
| `manual-review-v1.md` | Human review of answers, judgments, errors, and legal materials. |
| `test-protocol-v1.md` | Frozen design and decision rules. |
| `source-coverage-v1.md` | Exact mapping from 40 required items and five guards to candidate authority. |
| `freeze-manifest-v1.json` | Frozen files, hashes, models, schedules, and blind maps. |
| `run-log-v1.md` | Attempts, execution history, and the second-judge runner deviation. |
| `run-v1/` | Exact drafts, ledgers, revised answers, metrics, and judgments. |

## Scope boundary

The run used Luna Medium and Gemini 3.7 Flash Medium. It compared V, VR, VC,
VP, VRP, and VALL on RB-21 through RB-25. It did not use DeepSeek or Opus. It
did not change application code, routing, or defaults. It did not commit, push,
or deploy anything.
