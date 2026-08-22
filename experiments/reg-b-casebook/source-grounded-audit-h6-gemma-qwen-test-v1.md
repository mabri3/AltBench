# Gemma and Qwen H6 Source-Grounded Audit Extension

Status: frozen before candidate calls

Freeze date: `2026-08-16`

## Design

Run the exact experiment in `source-grounded-audit-h6-test-v1.md` for:

- `neuralwatt / gemma-4-31b / default`
- `neuralwatt / qwen3.6-35b / default`

For each model, make one fresh H6 draft. Pass that exact stored draft to one
same-model revision call with `source-grounded-audit-h6-v1.md`. Judge the draft
and revision together with the same blinded `gpt-5.6-sol / medium` process.

All version 1 question text, source text and order, hashes, prompts, schema,
message construction, evaluator checklist, score dimensions and weights,
manual review requirements, resource reporting, and no-retry stop rule remain
unchanged.

This extension creates four candidate calls and two judge calls. Run the two
NeuralWatt lanes sequentially. Keep all outputs separate from the original
three-model artifacts. Do not use this two-model result to rewrite the original
three-model advancement decision.
