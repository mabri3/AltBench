# Wave 1C isolated legal paths versus combined VALL — Source Coverage, Version 1

Status: **pass after independent packet review**

## Coverage rule

Every scored legal proposition and critical guard maps to candidate-visible
official authority. Teaching aids help application but do not replace the
official text. The treatment routes each rule through its own legal path and
routes cross-law rules through the interaction packet.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate path | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| DENIAL | I1, G4 | Regulation B denial; notice within 30 days of completed application | Regulation B | § 1002.2(c)(1); § 1002.9(a)(1)(i) | Yes | No | Include |
| DENIAL | I2, G1 | Written content and actual principal reasons | Regulation B | § 1002.9(a)(2), (b)(1)-(2); comment 9(b)(1)-1 and comments 9(b)(2)-1 through -4 | Yes | No | Include |
| DENIAL | I3, G2 | Report-caused denial triggers complete FCRA § 615(a) notice | FCRA | A1-A6 | Yes | No | Include |
| DENIAL | I4, G3 | Used score block and fifth enquiries factor | FCRA | A4, A7-A10 | Yes | No | Include |
| DENIAL | I5 | Principal reasons and score factors are separate fields | Interaction | § 1002.9(b)(2); A4, A7, A9-A10; R7 | Yes | No | Include |
| DENIAL | I6 | One document can carry distinct complete duties | Interaction | comment 9(b)(2)-9; R7 | Yes | No | Include |
| DENIAL | I7 | Decision, source, notice, delivery, and timing controls | All paths | P1, P4, Regulation B playbook sections 4-6 | Yes | No | Include as recommendation |
| COUNTEROFFER | I1, G1 | Expressly accepted counteroffer is not Regulation B adverse action | Regulation B | § 1002.2(c)(1)(i); comments 2(c)(2)(v)-1 and 9(a)(1)-5 through -6 | Yes | No | Include |
| COUNTEROFFER | I2, G2 | Additional FCRA application branch separately covers report-caused worse action | FCRA | A1-A4 | Yes | No | Include |
| COUNTEROFFER | I3 | Report-caused materially worse closed-end APR triggers Regulation V | Regulation V | A11-A18 | Yes | No | Include |
| COUNTEROFFER | I4, G4 | Specific-terms exception fails when requested terms were not granted | Regulation V | A19 | Yes | No | Include |
| COUNTEROFFER | I5, G3 | Standard notice content and timing before consummation; actual § 615(a) notice exception | Regulation V and interaction | A15-A18, A20 | Yes | No | Include |
| COUNTEROFFER | I6 | Acceptance, terms, comparator, causation, notice-path, and delivery controls | All paths | P2, P4, path playbooks | Yes | No | Include as recommendation |
| ACCOUNT | I1, G2 | Report access fits application/account-review permissible purpose | FCRA | A24-A26 | Yes | No | Include |
| ACCOUNT | I2, G3 | Current active non-class-wide line cut is Regulation B adverse action; existing-account timing applies | Regulation B | § 1002.2(c); § 1002.9(a)(1)(iii) and official interpretations | Yes | No | Include |
| ACCOUNT | I3 | Report-caused line cut triggers full FCRA and used-score content | FCRA | A1-A10 | Yes | No | Include |
| ACCOUNT | I4, G1 | Regulation V account-review branch requires an APR increase | Regulation V | A22 | Yes | No | Include |
| ACCOUNT | I5, G4 | Combined document must preserve distinct reasons and score factors | Interaction | § 1002.9(b)(2); A4, A7, A9-A10; R7 | Yes | No | Include |
| ACCOUNT | I6 | Immediate notice, cause-code, report-access, and delivery controls | All paths | P3-P5 and Regulation B playbook | Yes | No | Include as recommendation |

## Path and interaction coverage

| Matter | Independent paths | Interaction packet |
|---|---|---|
| W1C-DENIAL | Regulation B; FCRA | Combination and reason/score separation |
| W1C-COUNTEROFFER | Regulation B; FCRA; Regulation V | Independent FCRA branch and Regulation V § 1022.74(b) interaction |
| W1C-ACCOUNT | Regulation B; FCRA; Regulation V | Combined notice, permissible purpose, and no-APR boundary |

## Candidate packet leakage check

- [x] No held-out answer or prior candidate answer.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] No judgment, score, or experiment result.
- [x] Worked examples are reviewed teaching aids and use materially changed
  facts, not the exact held-out matter.
- [x] Official authority and teaching aids have clear labels.
- [x] Each active path packet is below 4,000 words.
- [x] Each interaction packet is smaller than the prior combined VALL packet.

## Prior gates

The Regulation B matched materials were the reviewed v2 casebook set. The FCRA
and Regulation V candidate package passed both authored-aid validators and the
final independent review at
`experiments/fcra-wave-1b-question-first-v5/forward-run-v1/validation/authored-aids-review.md`.

## Gate

Pass for source-to-score coverage and evaluator separation. The first review
failed. The focused rereview passed after the exact corrections. Candidate
calls may start only under the corrected frozen manifest.

The prior Wave 1C v3 `exact_source_families` text named § 1022.75(a), although
the final Wave 1B v5 review removed that section as immaterial to the frozen
question. This experiment does not change the old frozen record. Its new
`evaluator-controls-v1.json` supersedes that stale source-family list while
preserving every required item and critical guard verbatim.
