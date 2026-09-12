# Manual Review — Terra ReAct Material Conclusion Change Control V2

Status: **complete**

The change-control rule improved the two W1C questions and repaired FC18-N2
High adaptive. It did not repair a wrong conclusion when that conclusion was
adopted in the first cycle and then preserved consistently.

## Question findings

- `W1CDENIAL-N5`: all four cells selected the correct approval and
  risk-based-pricing path, passed every guard, and had no material legal error.
  The version 1 High adaptive factor-rule error and High counterargument
  content-transfer breach did not recur.
- `W1CCOUNTEROFFER-N3`: High counterargument and Medium adaptive had no guard
  breach or material error. Medium counterargument removed its invented
  section 615(b) duty but still overextended the 25-month retention rule. High
  adaptive newly breached the retention guard. The exact rule is therefore
  not uniformly protective on this question.
- `FC18-N2`: High adaptive changed from the wrong direct-collection result to
  the correct prohibition and rose 31.80 points. Medium counterargument
  remained correct. Medium adaptive and High counterargument adopted the wrong
  direct-collection reading early and preserved it; each breached G2 and had
  two material errors.

## Mechanism review

The rule worked when Terra had to preserve or restore a supported conclusion.
It could not challenge an initially wrong but internally stable conclusion.
That explains the split FC18 result.

The host compared conclusion text exactly. Several cells shortened correct
conclusions, then created accepted records saying that no substantive reversal
had occurred and restored the earlier wording. This produced real audit
evidence but also mechanical work that did not improve legal analysis. The
longest cell, N3 Medium counterargument, used 12 cycles.

The final-alignment check prevented silent omission at completion. No final
answer completed without affirmative alignment for every current material
conclusion. That proves schema compliance, not legal correctness: the two
wrong FC18 conclusions were aligned faithfully into wrong final answers.

## Manual decision

The prompt concept is supported as a partial control. Do not promote the exact
host implementation unchanged. Replace exact-text change detection with a
bounded material-result comparison, and add an authority-grounded initial
adjudication check before a conclusion can become protected state.
