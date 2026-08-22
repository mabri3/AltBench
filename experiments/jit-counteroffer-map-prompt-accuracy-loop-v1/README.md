# JIT counteroffer map-prompt legal-accuracy loop

Status: **complete; stopped at iteration 6**

## Decision

Map prompt v6 plus revision prompt v17 produced `97` Sol legal accuracy and
`96.950` aggregate. The loop stopped after six completed iterations. This is
an observed one-matter prompt result, not stability or promotion evidence.

## Purpose

Test whether explicit independent-branch treatment repairs the verified
counteroffer map application error without changing the component, revision
prompt, legal inputs, model, or scoring instrument.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen quality objective, causal design, and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Loop identity, fixed inputs, and iteration status. |
| `iterations/*/freeze-manifest-v1.json` | Exact per-iteration prompt and input hashes. |
| `run-log-v1.md` | Append-only attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable results and validation. |
| `manual-review-v1.md` | Answer-level legal and judge review. |
| `results-v1.md` | Scores, cause analysis, stopping result, and limits. |

## Scope boundary

Only versioned generic prompt files and experiment-local records may change.
Application code, the JIT component and schema, question, facts, packet, draft,
revision v16, core prompt, answer schema, evaluator controls, models, and
efforts remain fixed.
