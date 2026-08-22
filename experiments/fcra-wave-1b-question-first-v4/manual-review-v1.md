# Wave 1B v4: Question-first indexed legal aids — Manual Review, Version 1

Status: **complete — fail**

## Review coverage

The independent reviewer read the frozen public question and brief, all seven
selected clean sources, all 26 authority units, all 14 authored-aid files, the
guide, coverage plan, packet index, and relations. The reviewer first created
an independent question-to-issue map. No private control, prior FCRA aid,
candidate answer, or judge output was used. There was no sampling.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| Q1 | Question-first build | The main Regulation V trigger, timing, notice-path separation, and Regulation B stop were substantially supported. | The ordinary multiple-score rule, the incorporated numerical-score definition, the enquiry key-factor rule, and the facial FCRA adverse-action branch were omitted. | 12 C.F.R. § 1022.73(d); 15 U.S.C. §§ 1681a(k)(1)(B)(iv), 1681g(f)(2)(A), 1681g(f)(9) | Yes | Material |
| Q1 | Question-first build | The package treated the non-mortgage score path as available. | Q1 did not state that the loan lacked residential collateral, so the mortgage branch could not be excluded. | 12 C.F.R. § 1022.74(d); 15 U.S.C. § 1681g(g) | Yes | Material |
| Q1 | Question-first build | Every aid file appeared in the index. | The guide routed the adverse-action stop point to PK2 while the index placed it in PK3. | `candidate/guide.md`; `candidate/packet-index.json` | Yes | Material |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | Not applicable | No paired answer outputs were generated. |
| incorrect → correct | Not applicable | No paired answer outputs were generated. |
| missing → correct | Not applicable | No paired answer outputs were generated. |
| incorrect → incorrect | Not applicable | No paired answer outputs were generated. |
| missing → missing | Not applicable | No paired answer outputs were generated. |
| correct → incorrect | Not applicable | No paired answer outputs were generated. |
| correct → missing | Not applicable | No paired answer outputs were generated. |

## Evaluator review

No automated judge was used. The reviewer verified all 26 quoted authority
units against the clean text. After review, the user corrected one method rule:
the repository and full material needed for one question may exceed 4,000
words. The review's combined 7,639-word observation remains factual, but it is
not a failure under the current skill. Each retrieval packet remains below
4,000 words.

## Manual gate

Fail. The source omissions, false scope exclusion, and routing mismatch remain
material even after removing the superseded complete-question size gate.
