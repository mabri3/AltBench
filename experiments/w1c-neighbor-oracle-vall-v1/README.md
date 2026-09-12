# Wave 1C Near-Neighbor Oracle VALL Forward Test

Status: **complete; absolute adequacy gate failed**

## Decision

Oracle VALL did not pass the frozen all-Green gate. The result was zero Green,
two Yellow, and eight Red. Both changed-result controls and all four held-out
questions were Red. This one-arm run does not estimate a VALL treatment effect.

## Purpose

Decide whether the current Luna Medium Oracle VALL flow can answer every
available Wave 1C near-neighbor type at the frozen Green threshold. The run is
one-arm and cannot estimate a VALL treatment effect.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen quality objective, causal design, and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Exact frozen inputs, models, schedules, and hashes. |
| `run-log-v1.md` | Append-only attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable results and validation. |
| `analysis-reconciliation-v1.json` | Manual judge corrections and unchanged terminal gate. |
| `manual-review-v1.md` | Answer-level legal and judge review. |
| `results-v1.md` | Quality ranking, consistency, evidence, cause analysis, and next test. |

## Scope boundary

Authorized: packet assembly, no-call validation, 20 Luna candidate calls, 10
Sol judgments, automatic retries under the protocol, complete trace review,
and experiment/control-plane updates. Out of scope: new questions, prompt
changes, a matched control, Gemini or other models, application changes,
promotion, commits, pushes, and deployment.
