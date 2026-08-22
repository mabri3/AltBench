# Wave 1B v2 — Run Log

Status: **complete**

| Time | Attempt | Event | Outcome | Artifact or error | Deviation? |
|---|---:|---|---|---|---|
| 2026-08-20 | 1 | Initialized `build-legal-aids` and standard experiment. | Complete | `.agents/skills/build-legal-aids/` | No |
| 2026-08-20 | 1 | Prepared clean files from frozen raw sources. | Complete | `workspace-v2/source-manifest.json` and `clean/` | No |
| 2026-08-20 | 1 | Applied the Appendix H XML selector. | Complete | Selected appendix is 5,268 characters; prior full XML was 272,782 characters. | No |
| 2026-08-20 | 1 | Built exact authority map, candidate aids, and three oracle packets. | Complete | `workspace-v2/candidate/`; `workspace-v2/oracle/` | No |
| 2026-08-20 | 1 | Ran structural validator. | Pass, zero errors | `workspace-v2/validation/structural-validation.json` | No |
| 2026-08-20 | 1 | Ran fresh-context public build. | Initial package built; validation blocked by an instruction conflict. | Public scope asked for private outputs that the test withheld. | No |
| 2026-08-20 | 2 | Added explicit `public` and `complete` validation profiles and a forward-only public scope. | Public validation passed with zero errors. | `forward-test-v2/validation/structural-validation.json` | Authorized correction within Wave 1B |
| 2026-08-20 | 1 | Ran independent source-grounded review. | Nine content or contract findings. | Reviewer report summarized in `manual-review-v1.md`. | No |
| 2026-08-20 | 2 | Corrected findings and ran focused rereview. | One remaining exception/trigger wording issue; corrected. All 19 authority quotes verified. | `workspace-v2/validation/legal-content-review.md` | No |

No candidate-answer or judge call was made. Fresh-context building and review
were skill-development checks, not benchmark answer calls.
