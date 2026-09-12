# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison V2

Status: **complete; Max leads, consistency gate failed**

## Decision

Luna Max is the observed quality leader. It won all ten blinded paired
comparisons and improved the paired mean aggregate from 81.88 to 89.59, a
7.71-point gain. It did not pass the consistency gate. Manual review found 4
Green, 2 Yellow, and 4 Red Max answers. Two Max answers breached critical
guards.

V2 preserves V1 as a failed execution attempt. V2 used candidate concurrency
two, a 1,200-second mechanical timeout, and a corrected transient-failure
matcher. All 30 V2 calls completed on attempt one.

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
