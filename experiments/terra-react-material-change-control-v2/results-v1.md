# Terra ReAct Material Conclusion Change Control V2 — Results

Status: **complete; partial improvement, exact mechanism not promotion-ready**

## Decision

The new rule improved the eight W1C cells by 6.138 mean aggregate points and
reduced total guard breaches and material errors across all 12 cells. It also
repaired the prior FC18-N2 High adaptive critical error. It did not repair two
FC18 cells that selected the wrong result at the start and preserved it.

Do not promote the exact prompt-and-host mechanism unchanged. It protects
stable conclusions after selection, but cannot validate the first selection,
and its exact-text host check creates non-substantive reversal records.

## Absolute scores and version 1 contrast

| Question | Cell | Aggregate | V2−V1 | Accuracy | Coverage | Usefulness | Support | Communication | Cycles | Guards / errors |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| N5 | Medium adaptive | **94.70** | +4.90 | 96 | 95 | 95 | 91 | 95 | 9 | 0 / 0 |
| N5 | High adaptive | 91.45 | +12.10 | 93 | 91 | 95 | 84 | 92 | 8 | 0 / 0 |
| N5 | High counterargument | 91.30 | +3.85 | 94 | 92 | 94 | 80 | 93 | 7 | 0 / 0 |
| N5 | Medium counterargument | 86.00 | +2.40 | 85 | 82 | 90 | 88 | 88 | 7 | 0 / 0 |
| N3 | High counterargument | **88.20** | +1.05 | 94 | 78 | 88 | 90 | 94 | 10 | 0 / 0 |
| N3 | Medium adaptive | 85.00 | +5.70 | 92 | 72 | 85 | 88 | 92 | 9 | 0 / 0 |
| N3 | Medium counterargument | 81.45 | +19.90 | 84 | 75 | 83 | 78 | 92 | 12 | G05 / 1 |
| N3 | High adaptive | 77.80 | -0.80 | 82 | 66 | 81 | 76 | 91 | 8 | G05 / 1 |
| FC18-N2 | Medium counterargument | **96.30** | +2.40 | 98 | 98 | 94 | 94 | 95 | 7 | 0 / 0 |
| FC18-N2 | High adaptive | 93.70 | +31.80 | 96 | 94 | 91 | 92 | 94 | 6 | 0 / 0 |
| FC18-N2 | High counterargument | 60.05 | -4.65 | 42 | 72 | 53 | 65 | 91 | 6 | G2 / 2 |
| FC18-N2 | Medium adaptive | 58.15 | -5.35 | 40 | 70 | 51 | 63 | 90 | 9 | G2 / 2 |

The W1C mean rose from 80.850 to 86.987. The descriptive all-cell mean,
including the separate FC18 diagnostic, rose from 77.567 to 83.675. Guard
breaches fell from 6 to 4, and material errors fell from 11 to 6.

## Cause

The rule directly targets later reversal and final transfer. It repaired those
patterns on N5 and FC18 High adaptive. It does not test whether a first-cycle
conclusion is legally correct. FC18 Medium adaptive and High counterargument
selected the wrong direct-collection result early, created internally aligned
states, and transferred that same error to the final answer.

N3 shows a second limit. The rule does not prevent an overbroad retention
scope when that scope remains stable. It removed one unsupported new duty from
Medium counterargument but did not remove the retention error and did not
prevent it in High adaptive.

## Resources and integrity

- 98 candidate calls and three blind Sol Medium judge calls.
- Zero candidate or judge retries.
- All 12 cells completed normally with usable answers.
- Version 1 used 82 candidate calls. Version 2 added 16 calls.
- The three questions, authority packets, evaluator controls, models, efforts,
  counterargument prompt, cycle bounds, and judge rubric remained frozen.
- FC18-N2 remains `experimental_coverage_only` diagnostic evidence, not
  lawyer-reviewed legal truth.

## Next discriminating test

Keep the final-alignment record. Replace exact-text reversal detection with a
material-result comparison. Add one authority-grounded initial-adjudication
record before a material conclusion becomes protected. The supporting result
would be repair of the two stable FC18 errors without new W1C harm or repeated
non-substantive reversal records.
