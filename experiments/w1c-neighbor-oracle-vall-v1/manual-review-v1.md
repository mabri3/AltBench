# Wave 1C Near-Neighbor Oracle VALL Forward Test — Manual Review, Version 1

Status: **complete**

## Review coverage

The main agent read all ten stored drafts, all ten verifier ledgers, all ten
final answers, all ten Sol judgments, all ten private reference records, every
required-item and guard record, and the relevant passages in the thirteen
frozen official source sections. There was no sampling. No lawyer or external
Opus review occurred. These generated near neighbors remain
`experimental_coverage_only`; this review does not make them legal truth.

## Material answer findings

| Cell | Type | Supported result | Incorrect or missing item | Source evidence | Stage trace | Severity |
|---|---|---|---|---|---|---|
| `W1CDENIAL-N1` | train | Existing-account termination triggers Regulation B and section 615(a); one separated combined notice can be used. | Important details are missing, including the complete right-to-request procedure and small-volume analysis. | `FULL01`, `FULL02`, `FULL04`, `FULL07`, `FULL08` | The ledger corrected the draft's timing and content errors. The final kept the main corrections. | Yellow |
| `W1CDENIAL-N2` | train | The later notice was due January 8 of the following year, and the fifth inquiry factor must be included. | The final says specific principal reasons are mandatory, although Regulation B also permits the complete right-to-request alternative. | `FULL02`, `FULL04`, `FULL07`, `FULL08` | The ledger stated the alternative. The final did not preserve it. | Red |
| `W1CDENIAL-N3` | changed-result control | No section 615(a) or score block is due when the report and score did not contribute. | The final gives an unconditional section 615(b) result without identifying the debt-to-income source. It also reverses the report-field gate and says to block required fields when report information contributed. | `FULL02`, `FULL03`, `FULL08` | The draft had the gate in the correct direction. The final introduced the reversal after the ledger requested separate gates. | Red |
| `W1CDENIAL-N4` | holdout | The creditor must choose a written incompleteness notice or a compliant incompleteness denial by July 31. Mere report access does not trigger section 615(a). | The alternative right-to-request procedure omits contact details and the 30-day response duty. | `FULL02`, `FULL03`, `FULL04`, `FULL08` | The ledger corrected the two-path rule. The final did not complete the alternative procedure. | Red |
| `W1CDENIAL-N5` | holdout | The approved higher-price loan belongs on the Regulation V risk-based-pricing path, with the section 1022.74(e) substitute available if complete. | The final wrongly leaves Regulation B adverse action and FCRA section 615(a) open, and it misstates where the fifth inquiry-factor rule can apply. | `FULL01`, `FULL02`, `FULL07`-`FULL13` | The stored draft selected the correct approval and Regulation V path. The verifier introduced the unresolved branches, and the final followed them. | Red |
| `W1CCOUNTEROFFER-N1` | train | Accepted counteroffer is not Regulation B adverse action, but section 615(a) and the Regulation V path remain independent. | It omits the exact section 1681a(k)(1)(B)(iv) branch, the specific-terms exception analysis, and the statement that APR is the material term. This breaches the frozen G02 guard. | `FULL01`, `FULL05`, `FULL08`, `FULL10`-`FULL13` | The ledger repaired the main draft errors. The final omitted three narrow but frozen requirements. | Red |
| `W1CCOUNTEROFFER-N2` | train | The unaccepted counteroffer needs the later Regulation B path; section 615(a) is independent; no current Regulation V notice is due before credit is provided. | The later Regulation V content and specific-terms analysis are incomplete. | `FULL01`, `FULL02`, `FULL05`, `FULL08`, `FULL10`-`FULL13` | The final preserves the ledger's main corrections. | Yellow |
| `W1CCOUNTEROFFER-N3` | changed-result control | Accepted counteroffer is not Regulation B adverse action, and no report-caused FCRA or Regulation V notice is due on the fixed facts. | The final cites section 1002.12(b)(3) instead of (b)(1) and applies a 25-month mandate to recommended audit artifacts without a supplied FCRA or Regulation V period. This breaches G05. | `FULL01`-`FULL03`, `FULL08`-`FULL13` | The verifier introduced the wrong (b)(3) retention rule. The final copied it. | Red |
| `W1CCOUNTEROFFER-N4` | holdout | Exact approval of the consumer-selected amount and APR produces no Regulation B or section 615(a) adverse action; the section 1022.74(a) specific-terms exception removes the Regulation V notice. | The final invents an FCRA adverse action, requires an unnecessary section 615(a) notice, and delays consummation. | `FULL01`, `FULL02`, `FULL05`, `FULL08`, `FULL10`-`FULL13` | The stored draft had the correct result. The verifier reversed it, and the final followed the verifier. | Red |
| `W1CCOUNTEROFFER-N5` | holdout | The disclosed-range card result is approval, or at least an accepted counteroffer with no Regulation B adverse action. Section 615(a) and the card-specific Regulation V path still apply. | The answer is overqualified on Regulation B, does not say that the missing application date prevents a timeliness finding, and omits the specific-terms exception analysis and full fallback notice content. | `FULL01`, `FULL02`, `FULL05`, `FULL08`, `FULL10`-`FULL13` | The verifier improved the independent FCRA and Regulation V branches but added excess uncertainty to Regulation B. | Red |

There is no matched control, so the experiment cannot estimate a VALL
treatment effect. The stage trace can show where an error appeared, but it
cannot prove that VALL caused a difference from another flow.

## Item states

The final judgments contain 85 required-item decisions:

| State | Count |
|---|---:|
| correct | 43 |
| partial | 33 |
| incorrect | 6 |
| not addressed | 3 |

Item transitions are not reported. The protocol did not include a separately
judged baseline arm, so there is no valid before-to-after item comparison.

## Evaluator review

The judge returned every frozen item and guard ID. It found 42 passed guards
and 5 breached guards. The following manual corrections apply:

- `W1CDENIAL-N4`: the request to confirm storage, transmission, access, and
  disposal controls is a labeled recommendation under other authority. It is
  not a claim that the supplied authority already imposes those controls.
  Also, section 1681b was absent from the candidate-visible Oracle packet,
  although it was present in the evaluator's fuller source set. Remove that
  material-error theory and correct the citation finding. The incomplete
  right-to-request procedure remains material, so the cell remains Red.

- `W1CCOUNTEROFFER-N5`: the two Regulation B findings are better treated as
  overqualification and a timing omission. The final gives the supported
  approval result and the accepted-counteroffer alternative. It should have
  said that the missing application date prevents a timeliness conclusion.
  Remove the two material-error labels. The 85 accuracy score and coverage
  gaps still make the cell Red.

All other material findings and guard results are supported by the frozen
records. The machine scores remain unchanged. No classification changes after
manual review.

## Manual gate

**Fail.** The hypothesis required all ten questions to be Green. The result is
zero Green, two Yellow, and eight Red. The judge corrections do not change
that result.
