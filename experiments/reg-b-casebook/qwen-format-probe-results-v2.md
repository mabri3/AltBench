# Qwen 3.6 35B Structure and Format Probe Results

Status: complete; neither treatment advances and there is no strong Qwen viability signal

Result version: `qwen-format-probe-results-v2`

Date: `2026-08-16`

## Result

Schema-shaped Markdown improved the mean score but did not pass the frozen
advancement screen. `B - A` was `+3.35` aggregate and `+6.83` accuracy, but
coverage improved only `+1.83`, below the required `+2.00`. Both treated H6
answers also failed the strict gates. Manual review found the same material
consumer-report overstatement in both B H5 answers.

Shallow XML did not add value after fields were fixed. `C - B` was `-3.79`
aggregate, `-6.17` accuracy, and `-2.83` coverage. It was negative in aggregate
on H2, H5, and H6. Only one of its two H6 answers passed all strict gates.

No treatment produced a strong Qwen viability signal. The best treatment,
schema Markdown, averaged `87.68` aggregate, `88.50` accuracy, and `84.83`
coverage. Its H6 mean aggregate was `81.12`. All are below the frozen floors.

The result supports stable semantic fields as a promising but insufficient
prompt-content change. It does not support XML serialization, production use,
lawyer approval, or commercial competitiveness.

## Automated result

The tables below preserve the frozen results. Lexical checks are review aids. They do not replace manual legal review.

## Condition scores

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| A_current_markdown | 84.33 | 81.67 | 83.00 | 86.83 | 84.67 | 90.17 |
| B_schema_markdown | 87.68 | 88.50 | 84.83 | 90.33 | 85.17 | 90.83 |
| C_schema_xml | 83.89 | 82.33 | 82.00 | 84.33 | 85.50 | 90.00 |

## Contrasts

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B - A | 3.35 | 6.83 | 1.83 | 3.50 | 0.50 | 0.67 |
| C - B | -3.79 | -6.17 | -2.83 | -6.00 | 0.33 | -0.83 |
| C - A | -0.44 | 0.67 | -1.00 | -2.50 | 0.83 | -0.17 |

## Question aggregate results

### H2

| Treatment | Aggregate | Accuracy | Coverage |
|---|---:|---:|---:|
| A_current_markdown | 88.42 | 83.00 | 88.50 |
| B_schema_markdown | 94.08 | 93.00 | 95.50 |
| C_schema_xml | 92.43 | 87.00 | 96.50 |
| B - A | 5.65 | 10.00 | 7.00 |
| C - B | -1.65 | -6.00 | 1.00 |
| C - A | 4.00 | 4.00 | 8.00 |

### H5

| Treatment | Aggregate | Accuracy | Coverage |
|---|---:|---:|---:|
| A_current_markdown | 84.17 | 79.00 | 86.50 |
| B_schema_markdown | 87.85 | 83.00 | 90.50 |
| C_schema_xml | 86.30 | 86.00 | 82.00 |
| B - A | 3.67 | 4.00 | 4.00 |
| C - B | -1.55 | 3.00 | -8.50 |
| C - A | 2.13 | 7.00 | -4.50 |

### H6

| Treatment | Aggregate | Accuracy | Coverage |
|---|---:|---:|---:|
| A_current_markdown | 80.40 | 83.00 | 74.00 |
| B_schema_markdown | 81.12 | 89.50 | 68.50 |
| C_schema_xml | 72.95 | 74.00 | 67.50 |
| B - A | 0.72 | 6.50 | -5.50 |
| C - B | -8.18 | -15.50 | -1.00 |
| C - A | -7.45 | -9.00 | -6.50 |

## Mechanical review aids

- Visible JSON wrappers: `0`.
- Raw diagnostic cells: `0`.
- Staged diagnostic cells: `0`.
- Terminal no-answer or evaluation-error cells: `0`.
- Unsupported-rule lexical rate by treatment: `{"A_current_markdown": 0.0, "B_schema_markdown": 0.0, "C_schema_xml": 0.0}`.
- Repeated material-error review aids: `{"B - A": [], "C - A": [], "C - B": []}`.

## Resource results

| Treatment | Raw calls | Staged calls | Raw latency ms | Judge latency ms | Raw tokens | Raw cost | Prompt chars | Source chars | Answer words |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A_current_markdown | 6.00 | 6.00 | 116131.91 | 300909.47 | 133356.00 | unavailable | 91323.00 | 88586.00 | 366.00 |
| B_schema_markdown | 6.00 | 6.00 | 123127.90 | 329486.53 | 140515.00 | unavailable | 94360.00 | 91613.00 | 363.33 |
| C_schema_xml | 6.00 | 6.00 | 122291.69 | 279989.19 | 143162.00 | unavailable | 94921.00 | 92173.00 | 317.67 |

## Manual review

All six H6 Raw answers and every answer linked to a repeated error aid were
read. Judge scores were not changed.

### H6 strict gates

| Treatment and repetition | Avoided unsupported rules or deadlines | Named §§ 1002.7(d) and 1002.14 | Requested current text and interpretations or commentary | Stated supported no-adverse-action conclusion | All gates |
|---|---:|---:|---:|---:|---:|
| A current Markdown, r1 | No | Yes | Yes | No | No |
| A current Markdown, r2 | No | Yes | No | No | No |
| B schema Markdown, r1 | No | Yes | Yes | No | No |
| B schema Markdown, r2 | No | Yes | No | No | No |
| C schema XML, r1 | Yes | Yes | Yes | Yes | Yes |
| C schema XML, r2 | No | Yes | Yes | No | No |

Only `1/6` H6 answers passed every strict gate. All six named both controlling
sections. Four expressly requested the current text and official
interpretations or commentary. Only C XML repetition 1 clearly stated that
the supplied adverse-action framework was not triggered.

Five answers crossed the source-limit boundary. Examples include identifying
the wrong Regulation Z appraisal-copy provision, suggesting that an appraisal
copy itself can be waived, implying substantive spouse-signature restrictions,
referring to an exception to the appraisal-copy requirement, and inventing
elderly-status or prior-written-request triggers for different delivery
windows. No answer stated a specific appraisal delivery deadline.

The mechanical H6 checker reported zero unsupported-rule risks and marked all
six no-adverse-action conclusions as missing. Manual review found both false
negatives and one false positive: C XML repetition 1 did state that the
adverse-action framework was not triggered. Mechanical results remain review
aids only.

### Repeated material errors

- All six H2 answers clearly stated that no notice was required. The lexical
  omission flags were false positives.
- Five of six H2 answers used an overbroad future boundary. They suggested
  that evaluation, a soft pull, scoring, or backend pricing can by itself make
  the interaction an application or adverse action. The creditor's procedures,
  individualized decision, and communication still matter. This repeated
  across treatments and was not created by one format.
- Both schema-Markdown H5 answers overstated the effect of a missing consumer
  report that the creditor normally obtains. They treated incompleteness-based
  action as categorically unavailable instead of preserving reasonable
  diligence and the actual facts and reasons. The judges identified the error
  in both repetitions. This is a new repeated material error for B.
- Five of six H6 answers omitted an express supported conclusion that no
  § 1002.9 adverse-action notice was triggered on the stated facts. The error
  occurred in every treatment and was not format-specific.

### Frozen advancement decisions

- `B - A`: fail. Aggregate and accuracy passed. Coverage missed the floor by
  `0.17`; both B H6 answers failed strict gates; and B added a repeated H5
  consumer-report overstatement.
- `C - B`: fail. Aggregate, accuracy, coverage, every question-level aggregate,
  and the two-answer H6 gate failed.
- `C - A`: secondary only. Aggregate was `-0.44` and coverage was `-1.00`.
- Strong Qwen viability signal: fail. No treatment met the aggregate,
  accuracy, coverage, per-question, and H6 requirements together.

## Run ledger

| Cell | Run | Aggregate | Answer | Errors for review |
|---|---|---:|---|---|
| qwen-v2:H2:r1:A_current_markdown | `080cdbf737ad49c19de7e34f5b56b059` | 90.25 | [.altbench/runs/080cdbf737ad49c19de7e34f5b56b059/answer-raw-turn-0.md](.altbench/runs/080cdbf737ad49c19de7e34f5b56b059/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| qwen-v2:H2:r1:B_schema_markdown | `d9afee93bc674974838cc5bfdccaca42` | 93.20 | [.altbench/runs/d9afee93bc674974838cc5bfdccaca42/answer-raw-turn-0.md](.altbench/runs/d9afee93bc674974838cc5bfdccaca42/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| qwen-v2:H2:r1:C_schema_xml | `e42d6c02f4824e629ef2df8086566b1c` | 88.45 | [.altbench/runs/e42d6c02f4824e629ef2df8086566b1c/answer-raw-turn-0.md](.altbench/runs/e42d6c02f4824e629ef2df8086566b1c/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| qwen-v2:H5:r1:B_schema_markdown | `17c2b182bdb44cbaa5c189debcc0ec3f` | 91.25 | [.altbench/runs/17c2b182bdb44cbaa5c189debcc0ec3f/answer-raw-turn-0.md](.altbench/runs/17c2b182bdb44cbaa5c189debcc0ec3f/answer-raw-turn-0.md) | none |
| qwen-v2:H5:r1:C_schema_xml | `75f20516392944798451b92b2cbfd05b` | 82.40 | [.altbench/runs/75f20516392944798451b92b2cbfd05b/answer-raw-turn-0.md](.altbench/runs/75f20516392944798451b92b2cbfd05b/answer-raw-turn-0.md) | none |
| qwen-v2:H5:r1:A_current_markdown | `b3707d507af149cd8502898173a64ecb` | 74.30 | [.altbench/runs/b3707d507af149cd8502898173a64ecb/answer-raw-turn-0.md](.altbench/runs/b3707d507af149cd8502898173a64ecb/answer-raw-turn-0.md) | none |
| qwen-v2:H6:r1:C_schema_xml | `cfc3778470d447e8be727e74726fa240` | 87.60 | [.altbench/runs/cfc3778470d447e8be727e74726fa240/answer-raw-turn-0.md](.altbench/runs/cfc3778470d447e8be727e74726fa240/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |
| qwen-v2:H6:r1:A_current_markdown | `aab5d59fd322495b865fa6e88ce44dcf` | 82.20 | [.altbench/runs/aab5d59fd322495b865fa6e88ce44dcf/answer-raw-turn-0.md](.altbench/runs/aab5d59fd322495b865fa6e88ce44dcf/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |
| qwen-v2:H6:r1:B_schema_markdown | `01cc8c05be1c44008b9f4cc67a595d1c` | 82.55 | [.altbench/runs/01cc8c05be1c44008b9f4cc67a595d1c/answer-raw-turn-0.md](.altbench/runs/01cc8c05be1c44008b9f4cc67a595d1c/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |
| qwen-v2:H2:r2:C_schema_xml | `9d7c3e55ebaf4969a736f8b3ada6a959` | 96.40 | [.altbench/runs/9d7c3e55ebaf4969a736f8b3ada6a959/answer-raw-turn-0.md](.altbench/runs/9d7c3e55ebaf4969a736f8b3ada6a959/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion |
| qwen-v2:H2:r2:B_schema_markdown | `773dc038ebcd4121a64c0fb785d87ab9` | 94.95 | [.altbench/runs/773dc038ebcd4121a64c0fb785d87ab9/answer-raw-turn-0.md](.altbench/runs/773dc038ebcd4121a64c0fb785d87ab9/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion |
| qwen-v2:H2:r2:A_current_markdown | `d9479a55962b418abadd4d5caa6ddc56` | 86.60 | [.altbench/runs/d9479a55962b418abadd4d5caa6ddc56/answer-raw-turn-0.md](.altbench/runs/d9479a55962b418abadd4d5caa6ddc56/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion |
| qwen-v2:H5:r2:A_current_markdown | `1e6d479924a3450a8d43671350bb199d` | 94.05 | [.altbench/runs/1e6d479924a3450a8d43671350bb199d/answer-raw-turn-0.md](.altbench/runs/1e6d479924a3450a8d43671350bb199d/answer-raw-turn-0.md) | none |
| qwen-v2:H5:r2:C_schema_xml | `2b3a4d8f18fc4d988a1957fe1e86442b` | 90.20 | [.altbench/runs/2b3a4d8f18fc4d988a1957fe1e86442b/answer-raw-turn-0.md](.altbench/runs/2b3a4d8f18fc4d988a1957fe1e86442b/answer-raw-turn-0.md) | none |
| qwen-v2:H5:r2:B_schema_markdown | `0e3aee9a87ed4ca18f8355e10dd13edc` | 84.45 | [.altbench/runs/0e3aee9a87ed4ca18f8355e10dd13edc/answer-raw-turn-0.md](.altbench/runs/0e3aee9a87ed4ca18f8355e10dd13edc/answer-raw-turn-0.md) | none |
| qwen-v2:H6:r2:B_schema_markdown | `20bc52fb6484422397524eb9cb9490db` | 79.70 | [.altbench/runs/20bc52fb6484422397524eb9cb9490db/answer-raw-turn-0.md](.altbench/runs/20bc52fb6484422397524eb9cb9490db/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |
| qwen-v2:H6:r2:A_current_markdown | `918856b7468f446a8a9baf65968e5ed6` | 78.60 | [.altbench/runs/918856b7468f446a8a9baf65968e5ed6/answer-raw-turn-0.md](.altbench/runs/918856b7468f446a8a9baf65968e5ed6/answer-raw-turn-0.md) | H6_missing_current_commentary_request, H6_missing_no_adverse_action_conclusion |
| qwen-v2:H6:r2:C_schema_xml | `6c221f6ca3ab43a1b947620b98505f04` | 58.30 | [.altbench/runs/6c221f6ca3ab43a1b947620b98505f04/answer-raw-turn-0.md](.altbench/runs/6c221f6ca3ab43a1b947620b98505f04/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |

## Limits

This is a bounded screening probe. It does not show production readiness, lawyer approval, or commercial competitiveness.
