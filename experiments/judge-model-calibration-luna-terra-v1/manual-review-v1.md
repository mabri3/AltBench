# Luna and Terra Medium Judge Calibration — Manual Review, Version 1

Status: **complete for the stopped first pass**

## Review coverage

Reviewed all 24 Sol candidate profiles from eight grouped calls, all rankings,
all material-error and omission text, the 12 historical anchors, the seven
source-adjudicated finding IDs, and the known RB-02 false-positive boundary.

## Finding normalization

The exact mapping is in `finding-normalization-v1.json`. Both contexts recalled
all seven confirmed findings. Neither missed a confirmed material error.

Both contexts added `RB02_OVERSEVERITY_CAUTION` for the prior-isolated RB-02
answer. This is not in the source-adjudicated answer record. The answer's
caution is conservative and less direct, but it does not reverse the correct
legal result. Treating it as a material legal error is too severe.

## Winner review

- Package-only matched all four source-adjudicated winners.
- Sample-only matched three. It preferred `new_luna_jit` over
  `prior_isolated` for W1C-COUNTEROFFER.
- The sample-only change is plausible as a holistic preference, but it does not
  override the frozen source-adjudicated ranking for calibration.

## Manual gate

Fail. Both contexts have one false material finding. Sample-only also changes a
winner. The stop before Luna and Terra is required.
