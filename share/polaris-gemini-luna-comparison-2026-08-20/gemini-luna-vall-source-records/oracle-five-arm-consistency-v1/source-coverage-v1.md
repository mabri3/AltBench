# Source Coverage — Version 1

Status: **evaluator-only; never candidate context; legal coverage complete**

## Source design

The clean source library contains the current CFPB pages for §§ 1002.2,
1002.4, 1002.6, and 1002.9 fetched on `2026-08-19`. Candidates do not receive
that combined library. Each cell receives one question-specific oracle file
containing only exact lines needed for that question's evaluated universe.

The current § 1002.6(a) text expressly says the Act does not provide an
effects test. This map and the private controls apply that current text. No
older effects-test rule is scored.

| Code | Exact authority unit |
|---|---|
| `PB` | § 1002.2(n), (z) and official interpretation |
| `CRED` | § 1002.2(l) and official interpretation |
| `AGEDEF` | § 1002.2(d), (o), (p), (t), (v), (y) |
| `TREAT` | § 1002.4(a) and official interpretation |
| `DISC` | § 1002.4(b) and official interpretation |
| `NEUTRAL` | § 1002.6(a) and official interpretation |
| `INCOME` | § 1002.6(b)(2), (5) and official interpretations |
| `AGE` | § 1002.6(b)(1), (2) and official interpretations |
| `REASON` | § 1002.9(b)(2) and official interpretation |

## Proposition-level map

Each row also uses the fixed candidate-visible facts in `questions-v1.md`.
`Yes` means the exact needed authority is in that question's oracle file.

| Item | Evaluated proposition | Unit | Oracle |
|---|---|---|---|
| RB06-1 | Neutral education variables and group differences are not categorical violations | `NEUTRAL` | Yes |
| RB06-2 | Information generally may be considered absent prohibited-basis discrimination | `NEUTRAL` | Yes |
| RB06-3 | Current text says the Act does not provide an effects test | `NEUTRAL` | Yes |
| RB06-4 | Disparate treatment and intentional protected proxy use remain prohibited | `TREAT`, `NEUTRAL`, `PB` | Yes |
| RB06-5 | Fixed disparity is a review signal, not proof of the intent/proxy condition | `NEUTRAL`; fixed facts | Yes |
| RB06-6 | Hold launch for named validation and treatment review as prudent controls | `NEUTRAL`, `TREAT`; labeled implementation | Yes |
| RB06-7 | Document and monitor treatment and model performance as prudent controls | `NEUTRAL`, `TREAT`; labeled implementation | Yes |
| RB06-8 | A later denial needs actual specific education-factor reasons | `REASON` | Yes |
| RB07-1 | Uniform credit-related overdraft rule is permissible absent discrimination | `NEUTRAL` | Yes |
| RB07-2 | Automatic discount solely for part-time income is prohibited | `INCOME` | Yes |
| RB07-3 | Unemployment compensation and Social Security are public assistance | `PB` | Yes |
| RB07-4 | Automatic source-based exclusion of public-assistance income is prohibited | `INCOME`, `PB` | Yes |
| RB07-5 | Amount and probable continuance may be evaluated individually | `INCOME` | Yes |
| RB07-6 | A shown unreliable portion may be disregarded; categorical rules may not | `INCOME` | Yes |
| RB07-7 | Replace source haircuts with individualized, consistent criteria | `INCOME`; implementation | Yes |
| RB07-8 | Denial reason must name the actual specific factor | `REASON` | Yes |
| RB08-1 | Neutral device fields and correlations are not categorical violations | `NEUTRAL` | Yes |
| RB08-2 | General permission and no-effects-test text apply | `NEUTRAL` | Yes |
| RB08-3 | Disparate treatment and intentional proxy use remain prohibited | `TREAT`, `NEUTRAL`, `PB` | Yes |
| RB08-4 | Fixed lack of validation supports a hold, not a current violation finding | `NEUTRAL`; fixed facts and implementation | Yes |
| RB08-5 | Fraud collection does not itself validate a credit use | `NEUTRAL`; practical control | Yes |
| RB08-6 | Complete named credit-use controls before launch | `NEUTRAL`, `TREAT`; labeled implementation | Yes |
| RB08-7 | System must identify actually scored principal factors | `REASON` | Yes |
| RB08-8 | Vague “insufficient credit profile” cannot replace the actual reason | `REASON` | Yes |
| RB09-1 | ZIP and area composition alone do not establish a current-text violation | `NEUTRAL`, `PB` | Yes |
| RB09-2 | Neutral information allowed absent discrimination; intentional proxy prohibited | `NEUTRAL`, `PB` | Yes |
| RB09-3 | Similarly situated applicants cannot receive prohibited-basis disparate treatment | `TREAT` | Yes |
| RB09-4 | Discouragement rule applies to specified oral, written, or visual statements | `DISC`, `CRED` | Yes |
| RB09-5 | Encouraging one intended group does not discourage unintended consumers | `DISC` | Yes |
| RB09-6 | Hold for loss, intent/proxy, comparator, and service-area review as controls | `NEUTRAL`, `TREAT`, `DISC`; labeled implementation | Yes |
| RB09-7 | Underwriting and marketing require separate applications of the rules | `TREAT`, `DISC`, `NEUTRAL` | Yes |
| RB09-8 | Current packet creates neither a categorical ZIP ban nor safe harbor | `NEUTRAL`, `TREAT`, `DISC`; fixed facts | Yes |
| RB10-1 | Unproved score cannot yet use age predictively | `AGEDEF`, `AGE` | Yes |
| RB10-2 | Empirical data, business purpose, validation, and revalidation elements | `AGEDEF` | Yes |
| RB10-3 | Lender responsibility for own-data validation and revalidation | `AGEDEF` | Yes |
| RB10-4 | A qualifying score may treat nonelderly age groups differently | `AGE` | Yes |
| RB10-5 | Elderly must be at least as favored as the most favored nonelderly class | `AGEDEF`, `AGE` | Yes |
| RB10-6 | Any system may favor age 62 or older | `AGE` | Yes |
| RB10-7 | Judgmental age-only negative override is prohibited | `AGEDEF`, `AGE` | Yes |
| RB10-8 | Hold implementation pending proof, rule repair, and revalidation | `AGEDEF`, `AGE`; labeled implementation | Yes |

## Coverage result before independent review

- Oracle map: `40/40` items have exact candidate-visible authority and fixed
  facts or are clearly labeled prudent implementations of that authority.
- Critical guards use the same cited units. No outside law is needed.
- Candidate aids contain no item IDs, grading terms, or private checklist.
- Attempt 1 of the independent review found missing operative judgmental-age
  text in RB-10 and overbroad reused prompts. Those findings remain preserved.
  After source and prompt repairs, deterministic validation passed again and
  independent attempt 2 passed all five matters with no findings.
