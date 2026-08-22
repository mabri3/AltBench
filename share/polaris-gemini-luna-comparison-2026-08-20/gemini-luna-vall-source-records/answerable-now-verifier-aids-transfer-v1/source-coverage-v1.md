# Source Coverage — Version 1

Status: **evaluator-only; never candidate context; legal coverage complete**

## Source doses

The clean dose contains current text extracted from the CFPB pages for
§§ 1002.2, 1002.9, 1002.12, and Appendix C. It is a clean relevant-section
packet, not the complete statute or complete Regulation B.

The oracle dose contains one exact question-specific excerpt file. It contains
only the paragraphs needed for that question's scored universe. Oracle text is
generated only by copying exact lines from the clean files. The fixed matter
facts are supplied separately in `questions-v1.md`.

Abbreviations used below:

| Code | Exact authority unit |
|---|---|
| `APP` | § 1002.2(f) and official comments 2(f)-1 through -6 |
| `AA` | § 1002.2(c)(1)(i) |
| `PREQ` | official comments 2(f)-3 through -5 and 9-5 |
| `TIME` | § 1002.9(a)(1) and comments 9(a)(1)-1 through -6 |
| `CONTENT` | § 1002.9(a)(2) and § 1002.9(b)(1) |
| `REASONS` | § 1002.9(b)(2) and comments 9(b)(2)-1 through -8 |
| `INCOMP` | § 1002.9(c)(1)-(3) and its official comments |
| `RET` | § 1002.12(b)(1), (3), and comment 12(b)(3)-1 |
| `APP-C` | Appendix C general comments 1, 3-5 and the stated sample-form excerpts |

## Proposition-level map

`Yes` means the exact parts of the stated unit required for that proposition
are present in that dose. Every row also depends on the fixed facts in
`questions-v1.md`, which are candidate-visible in all arms.

| Item | Evaluated proposition | Unit | Clean | Oracle |
|---|---|---|---|---|
| RB01-1 | Completed-application denial; 30-day notice | `TIME` | Yes | Yes |
| RB01-2 | Written notice and either-reasons path | `CONTENT` | Yes | Yes |
| RB01-3 | Specific, principal, actual factors | `REASONS` | Yes | Yes |
| RB01-4 | Readable or closest sample mapping is insufficient | `REASONS`, `APP-C` | Yes | Yes |
| RB01-5 | No single reason-selection method required | `REASONS` comment 5 | Yes | Yes |
| RB01-6 | Scoring-only factors; no principal factor omitted | `REASONS` comment 4 | Yes | Yes |
| RB01-7 | No fixed four-reason maximum | `REASONS` comment 1 | Yes | Yes |
| RB01-8 | Test mapping before automation so it returns actual reasons | `REASONS`, `APP-C` | Yes | Yes |
| RB02-1 | No need to run unused downstream stage | `REASONS` comments 2, 4, 7 | Yes | Yes |
| RB02-2 | Reasons come from component that caused denial | `REASONS` comment 7 | Yes | Yes |
| RB02-3 | Supplied cash-flow factors are candidate reasons | `REASONS` comments 2-4 | Yes | Yes |
| RB02-4 | No passed, unused, score, policy, vendor, or source reason | `REASONS` chapeau and comments 2, 7 | Yes | Yes |
| RB02-5 | 30-day timing and written contents | `TIME`, `CONTENT` | Yes | Yes |
| RB02-6 | Stopping at cash flow does not remove the completed-application notice duty | `TIME`, `REASONS` | Yes | Yes |
| RB02-7 | Preserve stage, factors, wording, and output as a practical control | Practical control derived from `REASONS` comments 2 and 7; not a separate record-retention rule | Yes | Yes |
| RB02-8 | Do not reopen no-manual/no-report facts | Fixed facts and candidate source boundary | Yes | Yes |
| RB03-1 | Unaccepted counteroffer leaves adverse action | `AA` | Yes | Yes |
| RB03-2 | Counteroffer within 30 days of completed application | `TIME` | Yes | Yes |
| RB03-3 | 90 days after June 1 is August 30, 2026 | `TIME` § 1002.9(a)(1)(iv); calendar arithmetic | Yes | Yes |
| RB03-4 | Compliant combined notice avoids second notice | `TIME` comment 6; `APP-C` C-4 | Yes | Yes |
| RB03-5 | Offer need not remain open 90 days | `TIME` comment 5 | Yes | Yes |
| RB03-6 | Notice contents and actual reason for original amount | `CONTENT`, `REASONS`, `APP-C` | Yes | Yes |
| RB03-7 | Send promptly; 90 days is an outside deadline | `TIME` | Yes | Yes |
| RB03-8 | Do not reopen nonacceptance or message content | Fixed facts | Yes | Yes |
| RB04-1 | Actual practices make this an application | `APP` comments 1-2 | Yes | Yes |
| RB04-2 | Applicant-completable missing information prevents decision | `APP`, `INCOMP` | Yes | Yes |
| RB04-3 | Within 30 days choose action or written incompleteness notice | `INCOMP` § 1002.9(c)(1) | Yes | Yes |
| RB04-4 | Required contents of incompleteness notice | `INCOMP` § 1002.9(c)(2); `APP-C` C-6 | Yes | Yes |
| RB04-5 | Oral or in-product request alone is insufficient | `INCOMP` § 1002.9(c)(3) and comment | Yes | Yes |
| RB04-6 | No further duty only after compliant notice and no response | `INCOMP` § 1002.9(c)(2) | Yes | Yes |
| RB04-7 | Inactivity is not express withdrawal | official comment 9-2; fixed no-withdrawal fact | Yes | Yes |
| RB04-8 | Operational closure is separate from 25-month retention | `RET` | Yes | Yes |
| RB05-1 | Evaluation plus communicated decline is an application | `APP` comment 3; `PREQ` | Yes | Yes |
| RB05-2 | Product label does not control | `APP` comments 2-3; `PREQ` | Yes | Yes |
| RB05-3 | Application is complete under the fixed process | `APP` definition | Yes | Yes |
| RB05-4 | 30-day completed-application notice | `TIME` | Yes | Yes |
| RB05-5 | Written adverse-action content | `CONTENT` | Yes | Yes |
| RB05-6 | Actual debt-to-income reason, not “no offers” | `REASONS` chapeau and comments 2-3 | Yes | Yes |
| RB05-7 | Contrast final decline with possible-terms inquiry | `PREQ` | Yes | Yes |
| RB05-8 | Product, creditor, notice, and record controls | `APP`, `CONTENT`, `REASONS`; practical implementation | Yes | Yes |

## Coverage result

- Clean: `40/40` scored items have the required candidate-visible law and
  fixed facts.
- Oracle: `40/40` scored items have the required candidate-visible law and
  fixed facts.
- No FCRA proposition or no-FCRA conclusion is scored. FCRA is outside the
  stated question and evaluator scope.
- Withdrawn CFPB complex-model circulars are excluded from both doses and from
  the aids. Model-reason items are scored only against current § 1002.9 and
  Appendix C text.

This private map must remain outside every draft, verifier, and revision call.
It completes the legal-coverage part of preflight. Candidate calls remain
separately blocked until the exposure audit, model and schema probes, exact
hashes, and freeze manifest are complete.
