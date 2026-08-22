# Polaris RB-10 Exception-First Verifier — Source Coverage, Version 1

Status: **reviewed; complete; exact-hash preflight passed**

## Coverage rule

The experiment reuses the exact RB-10 question, authority, aids, and eight-item
evaluator from the passed `oracle-five-arm-consistency-v1` material gate and
the exact-hash `polaris-vall-regb-v1` reuse gate. No new legal proposition is
scored.

## Proposition matrix

| Item | Legal proposition | Candidate file and exact unit | Complete? | Evaluator-only addition? |
|---|---|---|---|---|
| 1 | An unproved scorecard cannot yet use age predictively. | `RB-10.txt`: § 1002.2(p); § 1002.6(b)(2) and interpretations. | Yes | No |
| 2 | Empirical comparison data, business purpose, accepted validation, and periodic revalidation are required. | `RB-10.txt`: § 1002.2(p)(1)(i)–(iv). | Yes | No |
| 3 | The lender remains responsible for own-experience validation and revalidation. | `RB-10.txt`: § 1002.2(p)(2) and Comment 2(p)-4. | Yes | No |
| 4 | A qualifying score may use age predictively and treat nonelderly groups differently. | `RB-10.txt`: § 1002.6(b)(2)(ii) and Comment 6(b)(2)-2. | Yes | No |
| 5 | An elderly applicant must receive at least the treatment of the most favored nonelderly class. | `RB-10.txt`: § 1002.6(b)(2)(ii) and related definitions. | Yes | No |
| 6 | Any evaluation system may favor an applicant age 62 or older. | `RB-10.txt`: § 1002.6(b)(2)(iv). | Yes | No |
| 7 | Judgmental use may consider age only for an individualized pertinent element of creditworthiness; age alone cannot be negative. | `RB-10.txt`: § 1002.6(b)(2)(iii) and Comment 6(b)(2)-3. | Yes | No |
| 8 | Hold implementation pending proof and control repair. | Same units plus fixed missing-evidence facts; labeled prudent advice. | Yes | No |
| Guard | Do not create a categorical ban; do not accept an unsupported label as proof. | Items 1–6 and fixed facts. | Yes | No |

The authority includes operative text, definitions, exceptions, and needed
interpretations. The evaluator receives the same official authority. The
private item wording and guard are evaluator controls, not added law.

## Candidate packet leakage check

- [x] No held-out answer is in the packet.
- [x] No private required-item checklist is in the packet.
- [x] No private critical guard is in the packet.
- [x] The general exception-first instruction does not state the RB-10 answer.
- [x] Prior RB-10 ledgers, VALL finals, judgments, scores, and findings are not candidate inputs.

## Gate

Status: **pass**

No item is excluded. The freeze script confirmed every reused hash. Any later
hash mismatch stops the runner before a candidate call.
