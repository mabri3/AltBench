# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison

Status: **failed execution; superseded by V2**

## Decision

No quality result. One verifier completed, four reached the 600-second timeout,
and a runner text-match defect prevented the pre-registered retry. Remaining
calls were cancelled. V2 starts every call fresh and does not pool V1 output.

## Purpose

Select the observed legal-quality leader between Luna Medium and Luna Max on
the ten stored Wave 1C near-neighbor questions. This test does not decide an
application default.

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

Authorized: reuse the exact frozen Medium inputs and finals, make 20 fresh Luna
Max candidate calls, make 10 blind paired Sol Medium judgments, analyze every
cell, and update the control plane. Out of scope: question, packet, prompt,
judge, application, or default changes; new questions; commits; pushes; and
deployment.
