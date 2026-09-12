# Gemini 3.7 Flash Selector Historical Top-Pair Replay V1 — Source Coverage

Status: **pass**

This run reuses the exact upstream schedule:
`experiments/luna-selector-historical-top-pair-replay-v1/schedule-v1.json`.
For every cell, that schedule contains only the question, the candidate-visible
official authority, and two compared answers. It excludes private evaluator
checks, historical scores, and answer paths from the selector request.

The local preflight verifies the upstream schedule hash, each authority-text
hash, and every answer-file hash before any Gemini call. The source coverage
and evaluator-separation finding from the upstream replay applies unchanged,
because the candidate-visible content is identical.
