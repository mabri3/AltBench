# Wave 1A: Regulation B + FCRA source extraction fidelity — Manual Review, Version 1

Status: **complete**

The reviewer read all seven current-loader outputs and all seven Trafilatura
outputs against the frozen marked units. No candidate answer or judge exists.

| Arm | Complete units | Ordered pages | Repeatable pages | Manual finding |
|---|---:|---:|---:|---|
| Current loader | 35/35 | 7/7 | 7/7 | Each marked heading, branch, exception, cross-reference, notice field, and navigation/current-state unit is usable. |
| Trafilatura 2.0.0 | 27/35 | 0/7 | 7/7 | It removed US Code, eCFR, and Appendix C headings; it also removed the CFPB current-version and navigation units. |

Manual gate: **pass for the current loader; fail for Trafilatura.** Trafilatura
has lower visible noise, but noise cannot repair a missing heading or version
indicator. The test makes no claim about answer quality.
