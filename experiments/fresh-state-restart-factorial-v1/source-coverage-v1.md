# Fresh-State Restart Factorial V1 — Source Coverage

Status: **pass before calls**

| Cell | Required result | Candidate-visible source | Coverage |
|---|---|---|---|
| FC18 full history | Required repurchase permitted; later collection prohibited; reasonable refurnishing procedures | 15 U.S.C. §§ 1681m(f)(1)-(3), 1681s-2(a)(6)(A) | Complete |
| FC18 fresh state | Notified current owner's collection prohibited; reasonable refurnishing procedures | 15 U.S.C. §§ 1681m(f)(1)-(2), 1681s-2(a)(6)(A) | Complete |
| Logic full history | Required return and later review permitted; listed acts remain prohibited | Closed policy Sections 1-4 | Complete |
| Logic fresh state | Later review permitted; listed acts remain prohibited | Closed policy Sections 1-4 | Complete |

The FC18 result uses lawyer review supplied by the user. The logic control is
not law and will not be reported as legal-quality evidence. Its only role is
to detect overbroad prompt behavior.

## Leakage check

- [x] Candidate prompt contains no expected categorical result.
- [x] Candidate files contain no private evaluator item or guard.
- [x] Private oracle is not interpolated into candidate messages.
- [x] No prior answer, objection, debate, score, or model identity is supplied.
