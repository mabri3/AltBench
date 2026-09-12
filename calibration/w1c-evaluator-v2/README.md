# Wave 1C Evaluator v2

This directory keeps packet review separate from evaluator calibration.

## Packet lane

- `review-handoff-v1/` is the frozen packet-only handoff for Opus.
- `review-receipt-v1/external-review-response.md` preserves the returned review.
- `review-receipt-v1/review-disposition-final-v1.json` records each accepted, modified, rejected, or source-gap finding.
- `evaluator-packages/` contains four reviewed v2 packages. The frozen v1 experiment was not changed.
- `build_reviewed_packages.py` reproduces the four v2 packages from the frozen predecessor and stops on an unexpected source change.

## Calibration lane

- `calibration-manifest-v1.json` freezes 12 representative answers: high, middle, and low for each question.
- `stored-compact-key-repetition-1.json` and `stored-compact-key-repetition-2.json` normalize the two existing compact-key runs. They are evidence about the old evaluator, not new v2 calls.
- `stored-compact-key-calibration-analysis-v1.json` measures scale, rank, material findings, and repeatability against the prior score corpus and source adjudication.
- `evaluator-prompt-v2.md` is the reviewed-package evaluator prompt for a later four-call first pass.

## Current result

The stored compact-key evaluator is `not_ready` as a replacement score ruler. It found all seven confirmed material errors and selected all four adjudicated winners in both repeats. However, it scored about eight points lower on average, preserved only 33% and 50% of the prior score bands, had one first-repeat false positive, and did not meet repeat rank, band, or finding-set gates.

This means the package approach is useful for error detection and ranking, but the old compact evaluator cannot yet replace prior scores on the same numeric scale. The reviewed v2 packages need one four-question first pass. Run a second pass only if the first pass meets every frozen gate.
