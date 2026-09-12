# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison V2 — Manual Review, Version 1

Status: **complete**

## Review coverage

The main agent read all ten stored Luna Medium finals, all ten fresh Luna Max
verifier ledgers, all ten fresh Luna Max finals, and all ten paired Sol Medium
judgments. The review also checked every private reference record, required
item, critical guard, and the relevant official sections listed in the frozen
source-coverage record. No answer or judgment was sampled.

The run used generated `experimental_coverage_only` questions and reference
packages. This review is an experiment-integrity review. It is not lawyer
review of the legal truth.

## Material answer findings

| Cell | Correct Max result | Incorrect or missing Max item | Source evidence | Treatment effect | Manual class |
|---|---|---|---|---|---|
| `W1CDENIAL-N1` | Combined Regulation B and FCRA notice; October 6 deadline; separate reasons and score factors | It makes score disclosure conditional even though score use is fixed. | §§ 1002.2, 1002.9, 1002.12; 15 U.S.C. §§ 1681g, 1681m | Limited item loss | Green |
| `W1CDENIAL-N2` | January 8 deadline from October 10; full Regulation B and FCRA content | Two release-record fields are grouped rather than listed. | § 1002.9 and interpretations; §§ 1681g, 1681m | No material loss | Green |
| `W1CDENIAL-N3` | July 31 Regulation B notice; no § 615(a) or score fields from procurement alone | It asks about the known overdraft source instead of the unknown DTI-verification source. | § 1002.9; § 1681m(a)-(b); §§ 1022.70, 1022.72 | Repairs Medium's guard breach | Yellow |
| `W1CDENIAL-N4` | Written incompleteness notice or denial by July 31; no FCRA duty from retrieval alone | No material legal defect after correcting the packet-boundary finding. | §§ 1002.9, 1002.12; candidate packet omits § 1681b | No material loss | Green |
| `W1CDENIAL-N5` | Risk-based-pricing path and § 1022.74(e) content and timing | It wrongly leaves Regulation B adverse action and § 615(a) open and omits the every-consumer condition. | §§ 1002.9, 1022.70-.74; §§ 1681g, 1681m | Same core failure as Medium | Red; guard breach |
| `W1CCOUNTEROFFER-N1` | Accepted counteroffer is not Regulation B adverse action; independent § 615(a) and tier notice paths | One unnecessary future hypothetical does not alter the present result. | § 1002.2; §§ 1681a, 1681m; §§ 1022.72-.74 | Repairs Medium's FCRA guard breach | Green |
| `W1CCOUNTEROFFER-N2` | Current counteroffer and independent § 615(a); Regulation V only after credit is provided | It does not expressly reject the requested-specific-terms exception and omits one record category. | § 1002.9; §§ 1681a, 1681m; §§ 1022.72-.74 | No material loss | Yellow |
| `W1CCOUNTEROFFER-N3` | No § 615(a) or Regulation V notice when the report did not cause the terms | It applies 25 months too broadly and omits timing and exception details. | § 1002.12(b)(1); §§ 1681m, 1022.70-.74 | Same guard failure; Max is more complete | Red; guard breach |
| `W1CCOUNTEROFFER-N4` | No Regulation B adverse action; requested-specific-terms exception applies | It wrongly invents FCRA adverse action, requires § 615(a), and blocks consummation. | § 1002.2; § 1681a(k)(1)(B)(iv); §§ 1022.72, 1022.74(a) | Both efforts make the core error | Red; outcome-determinative |
| `W1CCOUNTEROFFER-N5` | Independent § 615(a), credit-card pricing rule, and pre-first-transaction control | It reopens the fixed range-program fact and overqualifies Regulation B. | § 1002.2; §§ 1681a, 1681m; §§ 1022.72-.74 | Max is more complete but not correct | Red |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 42 | Core timing, notice-content, and record items across all ten pairs. |
| partial → correct | 22 | Max repairs section 615(a), exception, notice-content, and release-control gaps. |
| not addressed → correct | 2 | Max adds previously absent branch analysis. |
| incorrect → partial | 1 | Max narrows one wrong Medium result but does not fully resolve it. |
| incorrect → incorrect | 2 | Denial N5 approval classification and counteroffer N4 FCRA classification remain wrong. |
| partial → partial | 14 | Both efforts retain incomplete timing, records, or branch detail. |
| correct → partial | 2 | Denial N1 rechecks fixed score use; counteroffer N4 rechecks fixed report causation. |

Critical guards changed as follows: 43 passed → passed, 2 breached → passed,
and 2 breached → breached. Max introduced no new guard breach.

## Evaluator review

The paired judge's rankings and numeric direction are supported. Max is better
in every pair, including counteroffer N4 where both answers are wrong but Max
is slightly more complete.

Three severity corrections are recorded in
`analysis-reconciliation-v1.json`:

- In denial N4, the judge used its fuller authority set to fault both
  candidates for accurately stating that section 1681b was absent from the
  candidate-visible packet. Remove that theory. Max becomes Green; Medium
  remains Red for other omissions and accuracy below 90.
- In counteroffer N1, Max's future-condition sentence is unnecessary but not a
  material error. Max becomes Green.
- In counteroffer N5, one timing statement is an omission rather than a second
  material error. Max remains Red because it changes the fixed range-program
  assumption.

## Manual gate

**Fail.** Luna Max is the observed quality leader, but it is not the frozen
consistent leader. After reconciliation, Max has 4 Green, 2 Yellow, and 4 Red
answers. Denial N5 and counteroffer N3 breach critical guards. Counteroffer N4
still gives the wrong FCRA notice and release result.
