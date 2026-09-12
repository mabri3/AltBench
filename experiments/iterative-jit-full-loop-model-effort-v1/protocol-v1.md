# Iterative JIT Full-Loop Model and Effort Screen V1

## Decision

Test whether a persistent model-owned plan, JIT branch map, and answer loop
improves legal quality over one-pass JIT for Luna Medium, Terra Medium, and
Terra High.

## Frozen cells

Use `W1CCOUNTEROFFER-N4`, `FC18-N2`, `CX-17`, and `FC-18`. For each question,
run matched one-pass and full-loop cells with:

- `chatgpt/gpt-5.6-luna/medium`
- `chatgpt/gpt-5.6-terra/medium`
- `chatgpt/gpt-5.6-terra/high`

The one-pass cell is Draft -> JIT v24 map -> Revision v19. The full-loop cell
starts from that exact answer and map. It preserves a complete plan, branch
map, and answer after every main-model call. The model selects its next work.
The host validates map structure and source/fact references. The loop permits
one same-model, fresh-context two-position fork when the main model requests
it. A finish request triggers a fresh-context same-model verifier. A verifier
finding counts only if all cited source and fact IDs are valid. Valid material
findings return to the main loop. The loop requires at least one
reconsideration, permits at most ten main iterations, two verifier calls, and
one fork. A non-empty answer is preserved at the limit with unresolved
diagnostics.

## Separation

Candidate calls receive only the public question, fixed facts, assumptions,
candidate authority, frozen candidate prompts, prior candidate state, and
candidate-generated diagnostics. They never receive required-item labels,
guards, reference answers, prior scores, or judge output.

All candidate calls finish and freeze before judging starts. Sol Medium scores
the six final answers per question under blinded labels and the five frozen
dimensions. Sol Medium also scores each preserved full-loop answer snapshot
after candidate freeze. Runtime, calls, tokens, and cost remain separate from
legal quality.

## Promotion rule

This is a mechanism screen, not a product promotion. Report absolute scores,
paired deltas, guard breaches, required-item changes, trajectory regressions,
completion behavior, and resources. Do not integrate or default-enable the
loop from this result.

## Stop rules

Do not retry a completed cell for quality. Retry only a retryable technical
failure, at most twice. Preserve all attempts. Stop if candidate/evaluator
separation fails, a frozen hash changes, or a question lacks exact evaluator
coverage.
