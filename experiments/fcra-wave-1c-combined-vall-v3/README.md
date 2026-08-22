# Wave 1C v3: Luna and Gemini Oracle V versus VALL

Status: **ready for no-call preflight**

## Decision

Pending execution. This fresh version compares the ordinary oracle verifier
baseline with full oracle VALL for Luna Medium and Gemini 3.7 Flash Medium on
the three frozen combined Regulation B and FCRA questions.

## Arms

- `oracle:V`: exact official authority, verifier, and revision; no teaching
  aids.
- `oracle:VALL`: the same authority plus rules, casebook, and playbook.

Each model-question draft is fresh and shared across its two arms. Existing
DeepSeek outputs are preserved and are not candidate inputs.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | User direction, prior result, and decision at stake. |
| `test-protocol-v1.md` | Frozen two-model, two-arm design and stopping rules. |
| `source-coverage-v1.md` | Exact candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Models, questions, schedules, packets, controls, and hashes. |
| `run-log-v1.md` | Append-only execution and deviations. |
| `analysis-v1.json` | Machine-readable scores, contrasts, items, and resources. |
| `manual-review-v1.md` | Answer, ledger, and judge audit. |
| `results-v1.md` | Final quality ranking and interpretation. |

## Boundary

Authorized: both model lanes, V and VALL, three questions, and Sol Medium pair
grading. No other model, dose, arm, repetition, judge, research, application
change, deployment, commit, or push is authorized.
