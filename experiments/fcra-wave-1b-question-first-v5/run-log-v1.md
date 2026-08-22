# Wave 1B v5: Three-family question-first legal-aids build — Run Log, Version 1

Status: **running**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20 | BUILD-INPUTS | 1 | Freeze three questions, public brief, source pool, and method | Complete; hashes recorded | No | `freeze-manifest-v1.json` | No |
| 2026-08-20 | FRESH-BUILDER | 1 | Dispatch isolated public-only builder | Complete; 44 public package files | No | `forward-run-v1/` | No |
| 2026-08-20 | STRUCTURAL-VALIDATOR | 1 | Run public structural validator | Pass; `valid=true`, no errors | No | `forward-run-v1/validation/structural-validation.json` | No |
| 2026-08-20 | AUTHORED-VALIDATOR | 1 | Run authored-aids validator | Failed because the validator accepted only question IDs beginning with `Q`, while the unchanged frozen IDs begin with `W1C-` | Yes, after a validator-only correction | Preserved in terminal evidence; defect was in shared validator, not candidate aids | Yes |
| 2026-08-20 | VALIDATOR-REGRESSION | 1 | Correct stable-ID extraction and add a focused regression test | Pass; `1 passed` | No | `.agents/skills/build-legal-aids/scripts/validate_authored_aids.py`; `tests/test_build_legal_aids_validator.py` | Yes |
| 2026-08-20 | AUTHORED-VALIDATOR | 2 | Rerun authored-aids validator after the validator-only correction and builder packet-count correction | Pass; `valid=true`, no errors | No | `forward-run-v1/validation/authored-aids-validation.json`; `validation-tool-manifest-v1.json` | Yes |
| 2026-08-20 | INPUT-INTEGRITY | 1 | Compare builder input copies with frozen public inputs | Pass; both files match byte for byte | No | `forward-run-v1/input/` | No |
| 2026-08-20 | INDEPENDENT-REVIEW | 1 | Dispatch source-grounded reviewer with independent-map-first ordering | Running | Focused correction and rereview only if needed | `forward-run-v1/validation/authored-aids-review.md` | No |
| 2026-08-20 | INDEPENDENT-REVIEW | 1 | Complete source-grounded review | Fail; source fidelity 0 and scope coverage 0 | Yes, focused correction and rereview | `forward-run-v1/validation/authored-aids-review.md` | No |
| 2026-08-20 | EVALUATOR-CONTROL | 1 | Compare private counteroffer and packet-size guards with frozen law and public build contract | Two evaluator guards were wrong: the statute contains an additive § 1681a(k)(1)(B) branch, and the public contract permits multiple packets per question | Yes, correct evaluator controls without changing public facts | `private/evaluator-controls-v1.json`; `source-coverage-v1.md` | Yes |
| 2026-08-20 | FOCUSED-CORRECTION | 1 | Correct all surviving public-package findings | Complete; added § 1681b, corrected accepted-counteroffer FCRA path, split compound units, and updated aids and routing | No | `forward-run-v1/`; original failed review hash `5b978eb100675bbc1be359ec68a73a488d30c495ab230ecc17fce4b5e11523d4` before rereview | No |
| 2026-08-20 | STRUCTURAL-VALIDATOR | 2 | Independently rerun public structural validator after correction | Pass; exit 0, `valid=true`, no errors | No | `forward-run-v1/validation/structural-validation.json` | No |
| 2026-08-20 | AUTHORED-VALIDATOR | 3 | Independently rerun authored-aids validator after correction | Pass; exit 0, `valid=true`, no errors | No | `forward-run-v1/validation/authored-aids-validation.json` | No |
| 2026-08-20 | INDEPENDENT-REREVIEW | 1 | Dispatch focused source-grounded rereview of the integrated corrected package | Running | No | `forward-run-v1/validation/authored-aids-review.md` | No |
| 2026-08-20 | INDEPENDENT-REREVIEW | 1 | Complete first focused rereview | Fail on altered § 1022.75 clean bytes and pending evaluator coverage; all substantive legal categories except source fidelity scored 2 | Yes, final record correction | `forward-run-v1/validation/authored-aids-review.md` | No |
| 2026-08-20 | SOURCE-FIDELITY | 1 | Restore frozen § 1022.75 bytes, then remove its immaterial sub-line claim because the frozen line cannot be split under the contract | Complete; selected sources 9 and atomic authority units 28 | No | `forward-run-v1/` | No |
| 2026-08-20 | EVALUATOR-COVERAGE | 1 | Replace preliminary coverage map with exact question, guard, authority, aid, and packet mappings | Pass; no evaluator-only legal addition | No | `source-coverage-v1.md` | No |
| 2026-08-20 | INDEPENDENT-REREVIEW | 2 | Final focused review after source restoration and coverage finalization | Pass; all automatic gates pass and all eight categories score 2/2 | No | `forward-run-v1/validation/authored-aids-review.md` | No |
| 2026-08-20 | REPOSITORY-VERIFY | 1 | Run full Python suite and frontend production build after shared validator correction | Pass; 139 tests and Vite build | No | `uv run pytest -q`; `npm --prefix web run build` | No |

## Deviations from frozen protocol

- The authored-aids validator had a hard-coded `Q...` identifier pattern. That
  pattern could not recognize the unchanged frozen `W1C-*` IDs. The shared
  validator now accepts any nonempty backtick-delimited stable question ID.
  A focused regression test covers the `W1C-*` case. This correction changed
  validation mechanics only; it did not change the frozen questions or legal
  materials.
- The builder corrected packet counts before the final authored-aids
  validation. The final report and exact validator hashes are preserved.
- The independent reviewer found that the first private counteroffer control
  asserted a statutory exclusion that is absent from the frozen text. It also
  found that a private combined-load guard contradicted the public contract,
  which limits each packet but permits multiple material packets. Those two
  evaluator controls were corrected. The review's separate public-package
  failures remain and require a focused rebuild.
