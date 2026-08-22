# Gemma and Qwen Joint-Credit Full-Packet Extension

Status: frozen before candidate calls

Freeze date: `2026-08-16`

## Design

Run Gemma and Qwen through the exact A/B/C/D experiment frozen in
`test-protocol-v1.md` and `freeze-manifest-v1.json`.

- Gemma: `neuralwatt / gemma-4-31b / default`.
- Qwen: `neuralwatt / qwen3.6-35b / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.

Reuse the four held-out matters, two repetitions, fourteen frozen official
sources, matched rules, casebook, playbook, audit, core and judge prompts,
answer schema, candidate block order, five contrasts, score dimensions,
manual checklists, error guards, advancement screen, and no-retry rule.

This extension contains 64 candidate calls and 80 blinded paired judge calls.
Keep calls sequential within each model. Because both candidates use
NeuralWatt, run Gemma and Qwen sequentially. Do not start until the original
Luna, Gemini, and DeepSeek candidate and judge processes have stopped.

The base freeze manifest hash, exact model choices, and deterministic neutral
candidate-order seed are frozen in `gemma-qwen-extension-v1.json`. Keep all
extension manifests, logs, candidates, judges, analysis, and results separate.
Do not retry, replace, exclude, or pool a terminal cell.
