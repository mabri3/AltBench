# Wave 1C clean interaction-resolution-only replication — Source Coverage, Version 1

Status: **pass**

## Coverage rule

Every scored legal proposition and critical guard maps to exact candidate-
visible authority. The judge receives the same operative authority. Teaching
aids are not authority. The private checklist and guards are not shown to a
candidate.

## Proposition matrix

| Item | Legal proposition | Candidate-visible exact unit | Candidate file | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|
| 1 | Denial is adverse action; completed-application notice is due within 30 days of completion. | § 1002.2(c)(1)(i); § 1002.9(a)(1)(i); Comment 9(a)(1)-1 | Base `regulation_b.md`, official-authority lines 10-33 | Yes | No | Include. |
| 2 | Written content and actual principal-reason requirements. | § 1002.9(a)(2), (b)(1)-(2); Comments 9(b)(2)-1 through -8 | Base `regulation_b.md`, official-authority lines 28-76 | Yes | No | Include. |
| 3 | Report-caused adverse action triggers every § 615(a) item. | 15 U.S.C. §§ 1681a(k)(1)(A)-(B), 1681m(a)(1)-(4) | Base `fcra.md`, A1-A6 | Yes | No | Include. |
| 4 | Used-score block and fifth enquiries factor. | 15 U.S.C. § 1681g(f)(1)(B)-(E), (2)(A)-(B), (9) | Base `fcra.md`, A7-A10 | Yes | No | Include. |
| 5 | Regulation B reasons and FCRA score factors serve different functions. | Comment 9(b)(2)-9; 15 U.S.C. § 1681g(f)(1)(C), (2)(B), (9) | Base `interaction.md`, official Comment 9(b)(2)-9; base `fcra.md`, A7, A9-A10 | Yes | No | Include. |
| 6 | One document can carry both sets when each remains complete and clear. | Comment 9(b)(2)-9 and its reference to Appendix C combined forms | Base `interaction.md`, official Comment 9(b)(2)-9 | Yes | No | Include. |
| 7 | Preserve decision inputs, notice, reasons, and related records for 25 months; maintain concrete release evidence. | 12 C.F.R. § 1002.12(b)(1)(i)-(iii); other controls are recommendations tied to fixed facts and notice duties | `authority-1002.12-b1-v1.md`; base path aids | Yes | No | Include and label recommendations. |
| Guard 1 | Score factors cannot replace actual Regulation B reasons. | Comment 9(b)(2)-9 | Base `interaction.md` | Yes | No | Include. |
| Guard 2 | CRA did not make the decision and cannot give the creditor's reasons. | 15 U.S.C. § 1681m(a)(3)(B) | Base `fcra.md`, A5 | Yes | No | Include. |
| Guard 3 | Enquiries must be added despite the usual four-factor limit. | 15 U.S.C. § 1681g(f)(9) | Base `fcra.md`, A10 | Yes | No | Include. |
| Guard 4 | Deadline runs from the July 1 completed application, not the July 10 decision. | § 1002.9(a)(1)(i); Comment 9(a)(1)-1 | Base `regulation_b.md` | Yes | No | Include. |

## Packet assembly and evaluator alignment

- Regulation B candidate packet: the frozen original `regulation_b.md` plus
  `authority-1002.12-b1-v1.md`.
- FCRA candidate packet: the frozen original `fcra.md`.
- Interaction packet: the frozen original `interaction.md`.
- Judge authority: the frozen original denial oracle plus the exact same
  `authority-1002.12-b1-v1.md`.
- The addendum is an exact excerpt of the frozen official § 1002.12 source.
- The assembled Regulation B and FCRA path packets remain below 4,000 words.

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-item checklist.
- [x] No private critical-error guard.
- [x] No exact answer to the fixed matter is added by this experiment.

The existing reviewed teaching aids remain unchanged. Their R7/C1/P4
cross-law deferral is a known coordination defect. This experiment holds that
defect constant so it can test whether the narrow integration instruction can
overcome it. This is not a claim that the aids are optimal.

## Gate

Status: **pass**. Candidate and evaluator authority are complete and aligned
for all seven items and four guards. No private control leaks into candidate
context.
