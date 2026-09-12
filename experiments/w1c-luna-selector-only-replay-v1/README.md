# W1C Luna Selector-Only Replay V1

Status: **version 3 complete; short Partner prompt passed 3/3**

## Decision

Luna Medium selected the frozen preferred answer in two of three original
Wave 1C matters. It correctly chose the improved counteroffer answer and the
better account control, but chose the worse denial treatment answer. The exact
selector fails the strict `3/3` gate and does not advance. The version 2 label
swap then selected all three frozen preferred answers. It kept the same answer
content in two cells and kept Candidate B while changing content in denial.
This supports content following and does not support a general Candidate B
preference.

Version 3 changed only the system instruction to the user's exact short
Partner sentence. It reproduced all three version 2 answer choices and matched
all three frozen preferred answers.

## Purpose

This is the minimal reuse version of the proposed answer, challenge, and
lawyer-choice flow. It reuses six exact stored answers and adds only one fresh
selection call per question.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen categorical selection design and gates. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Exact frozen inputs, model, labels, paths, and hashes. |
| `run-log-v1.md` | Complete attempt and deviation record. |
| `analysis-v1.json` | Machine-readable selections and reused quality profiles. |
| `manual-review-v1.md` | Complete answer-level and selector review. |
| `results-v1.md` | Final decision, evidence, limits, and next test. |
| `origin-v2.md` | Authorization and reason for the exact label swap. |
| `test-protocol-v2.md` | Frozen label-swap hypotheses and endpoints. |
| `freeze-manifest-v2.json` | Exact version 2 inputs, model, labels, and hashes. |
| `run-log-v2.md` | Complete version 2 attempt record. |
| `analysis-v2.json` | Machine-readable cross-order comparison. |
| `manual-review-v2.md` | Answer-level version 2 review. |
| `results-v2.md` | Label-swap result and limits. |
| `selector-prompt-v3.md` | Exact user-supplied Partner instruction. |
| `freeze-manifest-v3.json` | Exact version 3 prompt and reused inputs. |
| `analysis-v3.json` | Machine-readable version 3 result. |
| `manual-review-v3.md` | Answer-level review and reasoning defect. |
| `results-v3.md` | Short-prompt result and limits. |

## Scope boundary

Each version made three Luna Medium calls and zero judge calls. It changed no
application, shared prompt, source, prior experiment, plugin, dependency,
commit, push, or deployment state.
