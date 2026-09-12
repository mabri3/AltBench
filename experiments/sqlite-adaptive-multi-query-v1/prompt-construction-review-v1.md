# Adaptive Retrieval Prompt Construction Review V1

Status: `pass; frozen before treatment calls`

This is a nonnumeric construction review. It used the public questions, source
index metadata, requested tool contracts, and operation limits only. It did not
use qrels, evaluator packages, Oracle excerpts, required items, answer keys,
prior legal answers, retrieval scores, treatment queries, or descriptions of
missed authority.

## Exact diff review

`prompt-diff-v1.patch` adds one new prompt from no prior adaptive-retrieval
prompt. The diff and the exact seven-line prompt were read in full. It changes
no shared prompt or application prompt.

## Complete resolved-prompt review

All four complete initial resolved prompts in `resolved-prompts-v1.json` were
read in full. Their candidate-visible differences are limited to the exact
public question and the supplied known-law source index. The common prompt,
tool descriptions, and limits are identical.

- `W1C-DENIAL`: pass. Resolved prompt SHA-256
  `2bd42d502bab2608fce6acc89bf6035d663b1aec3eabf3b2577e091e09f87c0a`.
- `W1C-COUNTEROFFER`: pass. Resolved prompt SHA-256
  `21f653f37194d279701226abe98e4e288713d1f8544c8f8af463f8cf1405f346`.
- `RB-02`: pass. Resolved prompt SHA-256
  `375b1b45f8901b14d21ac3a1b38d90b530e65a2937af9aee69549d21b52bb50e`.
- `FCRA-AN-01`: pass. Resolved prompt SHA-256
  `3c539a1771f6c1dcac67c28814088ecc4a46e88b84090470e7d9ec08de18d095`.

## Boundary review

- Desired result first: pass. The first sentence asks for the exact-source
  packet and forbids a legal answer.
- Useful context only: pass. The prompt contains the public question, compact
  supplied source index, operations, and limits.
- Required output clear: pass. The model must return a structured operation and
  finish through `submit_packet`.
- Important boundaries only: pass. Exact spans, packet size, source boundary,
  and prohibited legal-answer behavior address direct experiment risks.
- No duplicate or conflicting instructions: pass.
- No unnecessary process directions: pass. Separate searches, term revision,
  and neighboring reads describe the adaptive mechanism under test.
- Proportionate final check: pass. The model checks support for each material
  part before one final packet submission.

## Decision

Pass. The prompt is safe to test. This decision does not claim that the prompt
is effective, stable, or suitable for automatic production use.
