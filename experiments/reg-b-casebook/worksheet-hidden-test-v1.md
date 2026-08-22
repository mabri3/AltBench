# Hidden Worksheet Judge-Only Test, Version 1

Status: frozen before judge calls

Freeze date: 2026-08-16

## Question

How would the existing worksheet-treatment answers score if the judge and user
saw only each answer's final `Answer to counsel` section?

## Design

Use the 17 complete pairs from the Markdown worksheet test. Make no new
candidate call and do not change an original answer.

For every pair, one fresh blinded Sol Medium judge call compares:

1. The original control answer in full.
2. The original worksheet answer with the worksheet hidden.

Pairing the original control in the same new judge call controls ordinary
judge variation better than comparing new hidden scores only with old control
scores. Candidate order is randomized behind neutral labels.

The DeepSeek H6 repetition 2 pair remains absent because its original control
returned no answer. Do not score that control as zero and do not replace it.

## Frozen Extraction

1. If the saved worksheet answer is a valid top-level JSON object with a string
   `answer` field, use that string without editing it.
2. For Luna and Gemini, require exactly one line matching the Markdown or plain
   heading `Answer to counsel`. Retain that heading and every later character.
3. For DeepSeek, retain the complete saved answer. DeepSeek ignored the
   worksheet output contract and supplied no worksheet section to hide.
4. Do not summarize, repair, reformat, add, or remove any other text.

The deterministic preparation produced 17 inputs. All 12 Luna and Gemini
extracts begin with the required heading and contain no required-worksheet
heading. All five complete DeepSeek treatments are byte-for-byte the full
saved answer after outer whitespace normalization. Three Gemini answers were
unwrapped from valid top-level JSON.

## Fixed Judge

- `chatgpt / gpt-5.6-sol / medium`
- Same resolved H2, H5, and H6 judge prompts and evaluator-only checklists as
  the original test.
- Same question and source-provenance list as the original control snapshot.
- Same five dimensions and weights.
- Aggregate recomputed in code.
- One sequential lane per candidate model; the three lanes may run at the same
  time.

Do not retry or exclude a judge error. Preserve the randomized mapping, exact
judge input, raw output, diagnostics, and normalized result.

## Reporting

Report:

- Absolute control and hidden scores.
- Hidden minus control by model, question, and equal model weight.
- All five dimensions.
- The corresponding visible-worksheet result as a separate prior result.
- Words removed by extraction and judge latency.
- Every judge error or missing pair.

This is a post-hoc presentation test. It can show how the saved final counsel
sections score when displayed alone. It cannot prove that a future model will
perform the same reasoning when a worksheet is technically hidden during
generation.

## Frozen Hashes

- Source worksheet analysis:
  `171e9cb0abc23010ed82f8d2621c9022653efce91f9e354a6a0906d540cb02d3`
- Prepared 17-cell input:
  `8de5b25f31811dc9c392e3e204ad67e1981fe0b5c6d41047c24c7156b2f1d468`
- Preparation script:
  `8cff7f5da56624f03bb35ab31ac5e7ad2645821140d80b6dec706f39eec2ddab`
- Runner:
  `eb60d0493463d99242f074cab1abbba711a2409ada8b4794e962deac6e3c1172`
- Analyzer:
  `fa39e475bc1050b81605add3f303d5c0b04f3e678779813c2babc0380219a236`
- H2 judge prompt:
  `8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c`
- H5 judge prompt:
  `9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839`
- H6 judge prompt:
  `d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb`

## Stop Condition

Stop after the 17 planned judge calls reach complete or judge-error status.
Do not make any candidate call. Do not retry, replace, or exclude a cell.

