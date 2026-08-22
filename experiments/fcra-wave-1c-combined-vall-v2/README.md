# Wave 1C v2: Combined Regulation B and FCRA VALL smoke

Status: **complete**

## Decision

The combined materials are eligible for a later routing-only test because no
systematic corpus defect appeared. The VALL flow is not ready for promotion:
mean quality was 81.917, and the account answer breached the permissible-
purpose guard after the verifier missed supplied authority.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Reason and prior evidence. |
| `test-protocol-v1.md` | Frozen design and stopping rules. |
| `source-coverage-v1.md` | Candidate and evaluator source alignment. |
| `freeze-manifest-v1.json` | Exact inputs, packets, prompts, models, and hashes. |
| `run-log-v1.md` | Append-only execution record. |
| `analysis-v1.json` | Machine-readable quality and resource results. |
| `manual-review-v1.md` | Answer, verifier, and judge audit. |
| `results-v1.md` | Decision and next test. |

## Scope boundary

Authorized: three source-free drafts, three source-grounded verifications,
three final revisions using the repository default candidate model, and one
Sol Medium judgment per usable final answer. Not authorized: Wave 2, a second
sample or judge, application changes, promotion, commit, push, or deployment.
