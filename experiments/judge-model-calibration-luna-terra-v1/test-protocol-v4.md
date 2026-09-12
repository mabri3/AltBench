# Compact Package plus Model-Answer Benchmark — Protocol v4

Status: **frozen before calls**

## Question

Does instructing Luna Medium or Terra Medium to use the compact package's model
answer as a substantive benchmark make their judgments more similar to the
historical Sol Medium judgments?

## Design

- Reuse the same four questions and 12 exact answers.
- Give each judge the complete reviewed v2 compact package, including its model
  answer, required items, guards, boundaries, and source references.
- Use `compact-model-benchmark-prompt-v4.md`.
- Accept legally equivalent wording and organization. Do not reward copied
  language or surface similarity.
- Use the same five dimensions, weights, labels, schema, and medium effort.
- Run Luna and Terra once per question: eight grouped calls.
- Compare with historical Sol scores, dimensions, rankings, and winners.
- Also compare with reused package-only and exact-historical-context results.

Retry only empty output or a retryable technical failure, at most twice. Never
replace a usable judgment because of its score. No candidate or Sol call.
