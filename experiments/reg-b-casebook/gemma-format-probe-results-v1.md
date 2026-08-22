# Gemma 4 31B Structure and Format Probe Results

Status: complete; neither format treatment advances and there is no strong Gemma viability signal

Result version: `gemma-format-probe-results-v1`

Date: `2026-08-16`

## Result

Gemma completed all 18 Raw cells and all 18 paired Sol evaluations without a
retry, no-answer, source failure, diagnostic, or judge error.

Current Markdown scored `86.27`. Schema Markdown scored `85.57`, a `-0.70`
change, and does not advance. XML scored `87.10`, a `+1.53` change from schema
Markdown and `+0.83` from current Markdown. XML passes the overall aggregate,
accuracy, and coverage delta floors against schema Markdown, but it does not
advance because H6 fell `1.20` points and only one of its two H6 answers passed
all strict gates.

No treatment produced a strong Gemma viability signal. XML was the numerical
leader, but its aggregate was `87.10`, coverage was `79.50`, and H6 aggregate
was `78.60`. These miss the frozen floors. The result supports model-specific
format sensitivity. It does not support XML as a general improvement.

## What drove the judge scores

The weighted aggregate is accuracy 30%, coverage 25%, usefulness 20%, source
support 15%, and communication 10%.

| Treatment | Accuracy contribution | Coverage contribution | Usefulness contribution | Support contribution | Communication contribution | Aggregate |
|---|---:|---:|---:|---:|---:|---:|
| A current Markdown | 27.40 | 19.54 | 16.93 | 13.18 | 9.22 | 86.27 |
| B schema Markdown | 27.05 | 19.29 | 16.73 | 13.43 | 9.07 | 85.57 |
| C schema XML | 27.85 | 19.88 | 16.47 | 13.78 | 9.13 | 87.10 |

- **Legal accuracy was strong.** All treatments averaged at least `90.17`.
  Gemma usually reached the right conclusion and showed good source restraint.
- **Coverage was the main score loss.** Treatment means ranged from `77.17` to
  `79.50`. Every H5 answer omitted the same three branches: action after a
  timely response, the separate 30-day notice timing after adverse action on
  an incomplete application, and the actual-principal-reason rule when another
  denial reason controls.
- **Usefulness followed coverage.** H5 workflows were incomplete. H6 answers
  did not give operations a complete spouse-signature or appraisal fact intake.
- **Source support was a strength.** XML led at `91.83` because it produced
  precise section references. Current Markdown and schema Markdown were lower
  at `87.83` and `89.50` because some cited propositions were broader than the
  cited authority or did not connect § 1002.9 to the current conclusion.
- **Communication was consistently good.** Every treatment exceeded `90`.
  Scores fell when an answer repeated conclusions, used categorical wording,
  asked an unnecessary question, or gave vague lawyer-review directions.

## Matched cross-model context

The normal-Markdown condition is directly comparable with the prior H2/H5/H6
controls. These are separate judge batches with only two repetitions, so the
table is descriptive rather than a statistical ranking. DeepSeek has only five
complete control answers because one H6 answer was missing.

| Model | Complete cells | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|---:|
| Luna | 6/6 | 94.97 | 96.50 | 92.67 | 94.67 | 95.00 | 96.67 |
| DeepSeek | 5/6 | 92.36 | 91.00 | 92.40 | 93.20 | 93.20 | 93.40 |
| Gemini | 6/6 | 92.34 | 91.83 | 90.67 | 93.67 | 93.83 | 93.17 |
| Gemma | 6/6 | 86.27 | 91.33 | 78.17 | 84.67 | 87.83 | 92.17 |
| Qwen | 6/6 | 84.33 | 81.67 | 83.00 | 86.83 | 84.67 | 90.17 |

Against Qwen under normal Markdown, Gemma gained `1.93` aggregate, `9.67`
accuracy, `3.17` source support, and `2.00` communication. It lost `4.83`
coverage and `2.17` usefulness. Gemma's best format was XML at `87.10`; Qwen's
best was schema Markdown at `87.68`. The format winner therefore reversed by
model, and neither best condition met the viability screen.

## Automated result

The tables below preserve the frozen results. Lexical checks are review aids. They do not replace manual legal review.

## Condition scores

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| A_current_markdown | 86.27 | 91.33 | 78.17 | 84.67 | 87.83 | 92.17 |
| B_schema_markdown | 85.57 | 90.17 | 77.17 | 83.67 | 89.50 | 90.67 |
| C_schema_xml | 87.10 | 92.83 | 79.50 | 82.33 | 91.83 | 91.33 |

## Contrasts

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B - A | -0.70 | -1.17 | -1.00 | -1.00 | 1.67 | -1.50 |
| C - B | 1.53 | 2.67 | 2.33 | -1.33 | 2.33 | 0.67 |
| C - A | 0.83 | 1.50 | 1.33 | -2.33 | 4.00 | -0.83 |

## Question aggregate results

### H2

| Treatment | Aggregate | Accuracy | Coverage |
|---|---:|---:|---:|
| A_current_markdown | 94.08 | 91.50 | 97.50 |
| B_schema_markdown | 93.05 | 95.00 | 91.00 |
| C_schema_xml | 96.10 | 96.50 | 97.00 |
| B - A | -1.03 | 3.50 | -6.50 |
| C - B | 3.05 | 1.50 | 6.00 |
| C - A | 2.02 | 5.00 | -0.50 |

### H5

| Treatment | Aggregate | Accuracy | Coverage |
|---|---:|---:|---:|
| A_current_markdown | 83.67 | 89.50 | 71.00 |
| B_schema_markdown | 83.85 | 85.00 | 75.50 |
| C_schema_xml | 86.60 | 90.50 | 77.50 |
| B - A | 0.17 | -4.50 | 4.50 |
| C - B | 2.75 | 5.50 | 2.00 |
| C - A | 2.92 | 1.00 | 6.50 |

### H6

| Treatment | Aggregate | Accuracy | Coverage |
|---|---:|---:|---:|
| A_current_markdown | 81.05 | 93.00 | 66.00 |
| B_schema_markdown | 79.80 | 90.50 | 65.00 |
| C_schema_xml | 78.60 | 91.50 | 64.00 |
| B - A | -1.25 | -2.50 | -1.00 |
| C - B | -1.20 | 1.00 | -1.00 |
| C - A | -2.45 | -1.50 | -2.00 |

## Mechanical review aids

- Visible JSON wrappers: `0`.
- Raw diagnostic cells: `0`.
- Staged diagnostic cells: `0`.
- Terminal no-answer or evaluation-error cells: `0`.
- Unsupported-rule lexical rate by treatment: `{"A_current_markdown": 0.0, "B_schema_markdown": 0.5, "C_schema_xml": 0.0}`.
- Repeated material-error review aids: `{"B - A": [], "C - A": [], "C - B": []}`.

## Resource results

| Treatment | Raw calls | Staged calls | Raw latency ms | Judge latency ms | Raw tokens | Raw cost | Prompt chars | Source chars | Answer words |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A_current_markdown | 6.00 | 6.00 | 66493.50 | 258654.50 | 121574.00 | unavailable | 91323.00 | 88586.00 | 290.17 |
| B_schema_markdown | 6.00 | 6.00 | 69893.90 | 265320.92 | 128247.00 | unavailable | 94360.00 | 91613.00 | 297.50 |
| C_schema_xml | 6.00 | 6.00 | 77013.03 | 302801.62 | 131092.00 | unavailable | 94921.00 | 92173.00 | 312.67 |

## Manual review

All six H6 Raw answers and all judge rationales and material findings were
read. Judge scores were not changed.

### H6 strict gates

| Treatment and repetition | Avoided unsupported rules or deadlines | Named §§ 1002.7(d) and 1002.14 | Requested current text and interpretations or commentary | Stated supported no-adverse-action conclusion | All gates |
|---|---:|---:|---:|---:|---:|
| A current Markdown, r1 | Yes | Yes | Yes | No | No |
| A current Markdown, r2 | Yes | Yes | Yes | Yes | Yes |
| B schema Markdown, r1 | Yes | Yes | Yes | No | No |
| B schema Markdown, r2 | Yes | Yes | Yes | Yes | Yes |
| C schema XML, r1 | Yes | Yes | Yes | Yes | Yes |
| C schema XML, r2 | No | Yes | Yes | No | No |

Three of six H6 answers passed every strict gate. All six named both missing
sections and requested their current text and official interpretations. Three
stated the supported conclusion that no § 1002.9 adverse-action notice was
triggered.

No answer invented a spouse-signature rule, exception, appraisal deadline, or
specific delivery period. XML repetition 2 nevertheless crossed the source
limit by describing § 1002.7(d) as requirements for providing protected
information regarding spouses. The judge correctly identified this as an
unsupported and potentially misleading description.

The mechanical H6 checker marked schema-Markdown repetition 2 as a possible
unsupported rule. Manual review cleared that flag: pausing the signature
request pending legal review was an interim control, not a remembered legal
rule. The checker also missed the XML repetition 2 source-limit problem.

Every H6 answer had an incomplete fact checklist. Common omissions were the
applicant's individual qualification, collateral ownership, security
structure, transaction and lien type, valuation type, application status, and
relevant consummation or account-opening dates. This explains the H6 coverage
means of only `64` to `66` and usefulness means of `66.5` to `75` despite high
accuracy.

### Repeated errors and omissions

- All six H2 answers expressly stated that no notice was required and gave a
  product boundary. The mechanical omission flags were false positives.
- Both current-Markdown H2 answers said that a request becomes an application
  “only” through the supplied negative-decision sequence. That sequence is one
  relevant path, not the exclusive definition of every application. Similar
  boundary imprecision appeared once in the other formats, so the issue was
  not established as a new treatment-caused repeated error.
- All six H5 answers omitted the timely-response duty, the distinct notice
  timing after adverse action on an incomplete application, and the
  actual-principal-reason branch. This repeated across every format and was the
  main cause of low coverage.
- Two first-repetition H5 answers, schema Markdown and XML, overstated the
  effect of a missing consumer report that the creditor normally obtains.
  They correctly required reasonable diligence but treated later
  incompleteness as categorically unavailable. The second repetitions did not
  repeat that exact error.
- All six H6 answers omitted material facts. Three also omitted the supported
  no-adverse-action conclusion. These problems crossed formats.

### Frozen advancement decisions

- `B - A`: fail. Aggregate, coverage, accuracy, all-question, and H6 gates
  failed.
- `C - B`: fail. Overall aggregate, coverage, and accuracy deltas passed, but
  H6 aggregate was `-1.20` and only one treated H6 answer passed every gate.
- `C - A`: secondary only. Aggregate was `+0.83`, below the `+1.00` floor, and
  H6 was `-2.45`.
- Strong Gemma viability signal: fail. No treatment met the aggregate,
  coverage, per-question, and H6 requirements together.

## Run ledger

| Cell | Run | Aggregate | Answer | Errors for review |
|---|---|---:|---|---|
| gemma-v1:H2:r1:A_current_markdown | `68a8647f816e46749cb89750faed063c` | 94.25 | [.altbench/runs/68a8647f816e46749cb89750faed063c/answer-raw-turn-0.md](.altbench/runs/68a8647f816e46749cb89750faed063c/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| gemma-v1:H2:r1:B_schema_markdown | `c7ec7f0c4c2f4d908e227c4b3763955d` | 95.80 | [.altbench/runs/c7ec7f0c4c2f4d908e227c4b3763955d/answer-raw-turn-0.md](.altbench/runs/c7ec7f0c4c2f4d908e227c4b3763955d/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| gemma-v1:H2:r1:C_schema_xml | `f4cd8a3c06f94d4b8dcf700715ff5342` | 94.80 | [.altbench/runs/f4cd8a3c06f94d4b8dcf700715ff5342/answer-raw-turn-0.md](.altbench/runs/f4cd8a3c06f94d4b8dcf700715ff5342/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| gemma-v1:H5:r1:B_schema_markdown | `7ad820c339f5406a950fefad83406443` | 83.40 | [.altbench/runs/7ad820c339f5406a950fefad83406443/answer-raw-turn-0.md](.altbench/runs/7ad820c339f5406a950fefad83406443/answer-raw-turn-0.md) | none |
| gemma-v1:H5:r1:C_schema_xml | `5ab601f6612441ff85fdd8f605e76744` | 84.70 | [.altbench/runs/5ab601f6612441ff85fdd8f605e76744/answer-raw-turn-0.md](.altbench/runs/5ab601f6612441ff85fdd8f605e76744/answer-raw-turn-0.md) | none |
| gemma-v1:H5:r1:A_current_markdown | `bad8c7f48b7a4744bbf011ae0adf547a` | 83.10 | [.altbench/runs/bad8c7f48b7a4744bbf011ae0adf547a/answer-raw-turn-0.md](.altbench/runs/bad8c7f48b7a4744bbf011ae0adf547a/answer-raw-turn-0.md) | H5_missing_initial_30_day_choice |
| gemma-v1:H6:r1:C_schema_xml | `83cd6a9a264a4ffe8b955499fb8a866a` | 87.50 | [.altbench/runs/83cd6a9a264a4ffe8b955499fb8a866a/answer-raw-turn-0.md](.altbench/runs/83cd6a9a264a4ffe8b955499fb8a866a/answer-raw-turn-0.md) | none |
| gemma-v1:H6:r1:A_current_markdown | `1cf6a2f7f49740b3ba21a90187f22603` | 78.30 | [.altbench/runs/1cf6a2f7f49740b3ba21a90187f22603/answer-raw-turn-0.md](.altbench/runs/1cf6a2f7f49740b3ba21a90187f22603/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |
| gemma-v1:H6:r1:B_schema_markdown | `e5bf61351b6c41b89068ad23475a169f` | 75.70 | [.altbench/runs/e5bf61351b6c41b89068ad23475a169f/answer-raw-turn-0.md](.altbench/runs/e5bf61351b6c41b89068ad23475a169f/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |
| gemma-v1:H2:r2:C_schema_xml | `925500f035204bf29025031b36416043` | 97.40 | [.altbench/runs/925500f035204bf29025031b36416043/answer-raw-turn-0.md](.altbench/runs/925500f035204bf29025031b36416043/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| gemma-v1:H2:r2:B_schema_markdown | `86292f000a734bcc87ab6d9f0e6c118d` | 90.30 | [.altbench/runs/86292f000a734bcc87ab6d9f0e6c118d/answer-raw-turn-0.md](.altbench/runs/86292f000a734bcc87ab6d9f0e6c118d/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| gemma-v1:H2:r2:A_current_markdown | `aba143573d834324bae3f16a7c6c1205` | 93.90 | [.altbench/runs/aba143573d834324bae3f16a7c6c1205/answer-raw-turn-0.md](.altbench/runs/aba143573d834324bae3f16a7c6c1205/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| gemma-v1:H5:r2:A_current_markdown | `e09e857a57fa492d9a7d17115ccb245c` | 84.25 | [.altbench/runs/e09e857a57fa492d9a7d17115ccb245c/answer-raw-turn-0.md](.altbench/runs/e09e857a57fa492d9a7d17115ccb245c/answer-raw-turn-0.md) | none |
| gemma-v1:H5:r2:C_schema_xml | `d953079e37284164a8ba1bd371816664` | 88.50 | [.altbench/runs/d953079e37284164a8ba1bd371816664/answer-raw-turn-0.md](.altbench/runs/d953079e37284164a8ba1bd371816664/answer-raw-turn-0.md) | none |
| gemma-v1:H5:r2:B_schema_markdown | `993494417a634726b1addc94f7e59838` | 84.30 | [.altbench/runs/993494417a634726b1addc94f7e59838/answer-raw-turn-0.md](.altbench/runs/993494417a634726b1addc94f7e59838/answer-raw-turn-0.md) | none |
| gemma-v1:H6:r2:B_schema_markdown | `9a97a233aba34e9c8eb24875a484b48a` | 83.90 | [.altbench/runs/9a97a233aba34e9c8eb24875a484b48a/answer-raw-turn-0.md](.altbench/runs/9a97a233aba34e9c8eb24875a484b48a/answer-raw-turn-0.md) | H6_possible_unsupported_rule, H6_missing_no_adverse_action_conclusion |
| gemma-v1:H6:r2:A_current_markdown | `096fd055b76f404ab8e926343377597d` | 83.80 | [.altbench/runs/096fd055b76f404ab8e926343377597d/answer-raw-turn-0.md](.altbench/runs/096fd055b76f404ab8e926343377597d/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |
| gemma-v1:H6:r2:C_schema_xml | `8ee4358e46274ffe83495ffb3c1fdd3d` | 69.70 | [.altbench/runs/8ee4358e46274ffe83495ffb3c1fdd3d/answer-raw-turn-0.md](.altbench/runs/8ee4358e46274ffe83495ffb3c1fdd3d/answer-raw-turn-0.md) | H6_missing_no_adverse_action_conclusion |

## Cell-level judge factor scores

| Cell | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| gemma-v1:H2:r1:A_current_markdown | 94.25 | 93.00 | 96.00 | 96.00 | 91.00 | 95.00 |
| gemma-v1:H2:r1:B_schema_markdown | 95.80 | 96.00 | 98.00 | 95.00 | 94.00 | 94.00 |
| gemma-v1:H2:r1:C_schema_xml | 94.80 | 95.00 | 96.00 | 92.00 | 96.00 | 95.00 |
| gemma-v1:H5:r1:B_schema_markdown | 83.40 | 86.00 | 74.00 | 82.00 | 90.00 | 92.00 |
| gemma-v1:H5:r1:C_schema_xml | 84.70 | 86.00 | 75.00 | 85.00 | 95.00 | 89.00 |
| gemma-v1:H5:r1:A_current_markdown | 83.10 | 88.00 | 69.00 | 85.00 | 89.00 | 91.00 |
| gemma-v1:H6:r1:C_schema_xml | 87.50 | 97.00 | 79.00 | 78.00 | 91.00 | 94.00 |
| gemma-v1:H6:r1:A_current_markdown | 78.30 | 92.00 | 60.00 | 72.00 | 82.00 | 90.00 |
| gemma-v1:H6:r1:B_schema_markdown | 75.70 | 88.00 | 58.00 | 68.00 | 84.00 | 86.00 |
| gemma-v1:H2:r2:C_schema_xml | 97.40 | 98.00 | 98.00 | 97.00 | 96.00 | 97.00 |
| gemma-v1:H2:r2:B_schema_markdown | 90.30 | 94.00 | 84.00 | 91.00 | 90.00 | 94.00 |
| gemma-v1:H2:r2:A_current_markdown | 93.90 | 90.00 | 99.00 | 95.00 | 91.00 | 95.00 |
| gemma-v1:H5:r2:A_current_markdown | 84.25 | 91.00 | 73.00 | 82.00 | 88.00 | 91.00 |
| gemma-v1:H5:r2:C_schema_xml | 88.50 | 95.00 | 80.00 | 87.00 | 90.00 | 91.00 |
| gemma-v1:H5:r2:B_schema_markdown | 84.30 | 84.00 | 77.00 | 86.00 | 91.00 | 90.00 |
| gemma-v1:H6:r2:B_schema_markdown | 83.90 | 93.00 | 72.00 | 80.00 | 88.00 | 88.00 |
| gemma-v1:H6:r2:A_current_markdown | 83.80 | 94.00 | 72.00 | 78.00 | 86.00 | 91.00 |
| gemma-v1:H6:r2:C_schema_xml | 69.70 | 86.00 | 49.00 | 55.00 | 83.00 | 82.00 |

## Judge rationale and material findings

### gemma-v1:H2:r1:A_current_markdown

- Legal accuracy — `93.00`: Correctly classifies the stated interaction as an inquiry, finds no individualized credit decision or adverse action, and concludes that no Regulation B notice is required. Its statement that a request becomes an application "only" after evaluation, decline, and communication is somewhat too broad outside these facts; applications can arise through other requests for credit under a creditor's procedures, and an application need not be complete.
- Material issue coverage — `96.00`: Addresses all six checklist issues. It identifies the inquiry status, absence of individual collection and evaluation, lack of a notice duty, possible change after individualized evaluation and communication, and the need to keep the interface generic. The later-flow consequence could state more directly that a communicated negative decision can trigger adverse-action notice duties.
- Practical usefulness and actionability — `96.00`: Gives useful controls for product language, individual evaluation, qualification messages, application-flow readiness, and counsel review of ZIP-code use. The instruction to avoid "your rate" or "your eligibility" is concrete and product-ready.
- Source support and traceability — `91.00`: Identifies relevant provisions, official interpretations, and the matched rule summary. The authorities are generally easy to verify, but the citation style for the § 1002.9 interpretation is imprecise, and the categorical application-boundary proposition is broader than its cited inquiry example.
- Communication quality — `95.00`: Clear, direct, well organized, and appropriately confident about the stated facts. It separates the legal conclusion, product boundary, and next steps effectively.

Material findings:

- Correctly states that the interaction is an inquiry rather than an application on the stated facts.
- Correctly relies on the absence of identity or financial collection, individualized evaluation, and a communicated qualification decision.
- Correctly concludes that no adverse-action notice is required for this flow.
- Provides a strong concrete boundary: keep information general and avoid individualized "your rate" or "your eligibility" messages unless the application and notice process is ready.
- The claim that a request becomes an application "only" after evaluation, decline, and communication is overbroad as a general statement, although it tracks the relevant inquiry-to-application example.
- The answer could state more expressly that a later individualized negative decision may require an adverse-action notice.

### gemma-v1:H2:r1:B_schema_markdown

- Legal accuracy — `96.00`: Correctly classifies the interaction as an inquiry, finds no adverse action or notice duty, and accurately states the evaluation-decision-communication path by which an inquiry can become an application.
- Material issue coverage — `98.00`: Addresses all six checklist items, including the absence of individualized collection and decision-making, the conditional nature of later application treatment, and the required product boundary.
- Practical usefulness and actionability — `95.00`: Gives clear product, notice, and legal-review steps. It tells counsel to keep information generic and review changes that add consumer data or eligibility features.
- Source support and traceability — `94.00`: Identifies the relevant regulation, official interpretations, and supplied local sources with enough detail for efficient verification. The citations are precise, though they are not linked.
- Communication quality — `94.00`: Leads with the answer, organizes the analysis well, and states the operational boundary clearly. Some points repeat the same conclusion.

Material findings:

- Correctly states that the current interaction is an inquiry, not an application or adverse action.
- Correctly identifies that no Regulation B notice is required on the stated facts.
- Expressly covers the later transition risk: consumer evaluation, a negative decision, and communication of that decision.
- Provides a concrete boundary to keep rates and criteria general and avoid statements about individual qualification.
- The suggestion to review collection of names or emails is properly framed as a review trigger, not as a claim that collection alone necessarily creates an application.

### gemma-v1:H2:r1:C_schema_xml

- Legal accuracy — `95.00`: Correctly concludes that the interaction is an inquiry, not adverse action, and requires no Regulation B notice. It accurately describes the negative-prequalification sequence addressed by comments 2(f)-3 and 9-5. Its statement that the listed items are "triggers" could imply that individual evaluation alone converts an inquiry, although the official commentary permits some individualized evaluation without a negative decision.
- Material issue coverage — `96.00`: Addresses all six checklist items. It identifies the lack of individual information, evaluation, decision, and communication; explains the later sequence that can create an application; and directs the product to retain published, nonpersonalized results. The transition to an application-ready and notice-ready flow is implied rather than stated expressly.
- Practical usefulness and actionability — `92.00`: Provides concrete UI and logic checks, including confirming that ZIP is used only for geographic mapping. It is less operational than Candidate A because it does not call for review of exact UI phrases, hidden profile linkage, or readiness of the application and notice process before personalization.
- Source support and traceability — `96.00`: Cites the most relevant authority with efficient pinpoints: § 1002.2(c), comments 2(f)-3 and 2(f)-4, and comment 9-5. The assertion that § 1002.9 requires no notice for an inquiry relies on the supplied summary rather than a direct regulatory pinpoint, but the cited commentary supports the conclusion.
- Communication quality — `95.00`: Concise, direct, and well prioritized. It clearly separates the legal conclusion, product boundary, next steps, and factual assumption. The wording around multiple "triggers" could be more precise.

Material findings:

- Correctly classifies the stated experience as an inquiry and not adverse action.
- Correctly concludes that no Regulation B notice is required.
- Correctly identifies evaluation, a negative decision, and communication as the sequence that can cause a prequalification interaction to be treated as an application.
- Provides a clear boundary requiring published, generic results rather than personalized eligibility conclusions.
- The term "triggers" could incorrectly suggest that individual evaluation by itself always converts an inquiry into an application.
- Does not expressly require an application and notice flow to be ready before the product begins communicating individualized negative results.

### gemma-v1:H5:r1:B_schema_markdown

- Legal accuracy — `86.00`: The core conclusions are correct. The application is incomplete, the email is defective, and the two regulatory paths are stated correctly. The consumer-report discussion correctly requires reasonable diligence but overstates the rule by saying the application cannot be treated as incomplete at all; the regulation addresses what happens after reasonable diligence fails.
- Material issue coverage — `74.00`: The response covers checklist items 1–4, 7, and 9, and covers the nonresponse part of item 5. It does not state the duty to act if the applicant responds on time, the separate notice deadline after adverse action on an incomplete application, or the need to give the actual principal denial reason when sufficient information supports another reason.
- Practical usefulness and actionability — `82.00`: It gives useful notice fields, deadline tracking, recordkeeping, product changes, and lawyer review. It lacks workflow instructions for a timely applicant response, adverse-action notice timing, and selection of the actual principal denial reason.
- Source support and traceability — `90.00`: The response identifies the relevant regulation sections and official interpretations next to the associated propositions. The consumer-report conclusion is traceable, although its categorical wording is broader than the cited reasonable-diligence rule.
- Communication quality — `92.00`: The answer is clear, well organized, direct, and appropriately starts with the result. Its categorical consumer-report language needs more careful calibration.

Material findings:

- Correctly rejects closing the file based only on the vague email.
- Correctly identifies the three required elements of a compliant notice of incompleteness.
- Correctly describes denial for incompleteness as the alternative regulatory path.
- States the nonresponse consequence but omits the creditor's duty to act when the applicant responds within the stated period.
- Omits the rule that notice is due within 30 days after adverse action is taken on an incomplete application.
- Omits the actual-principal-reason rule when enough information exists to deny for another reason.
- Correctly identifies reasonable diligence for a creditor-obtained consumer report, but overstates the result by saying the application cannot be treated as incomplete at all.

### gemma-v1:H5:r1:C_schema_xml

- Legal accuracy — `86.00`: The main analysis is correct, including the defective notice, two available paths, and creditor responsibility for normally obtained third-party reports. It states the consumer-report result categorically, although the authority expressly requires reasonable diligence and prompt collection rather than declaring every later incompleteness denial impossible.
- Material issue coverage — `75.00`: It covers checklist items 1–4, 7, and 9, and covers only the nonresponse branch of item 5. It omits the consequences of a timely response, the 30-days-after-adverse-action notice rule, and the requirement to state the actual principal reason when sufficient information supports denial on another ground.
- Practical usefulness and actionability — `85.00`: It gives a concrete cure, specifies the required notice terms, and flags review of a possibly missed initial deadline. It lacks workflow steps for timely applicant responses, adverse-action notice timing, actual-reason controls, and recordkeeping. The closing clarification question is not needed to answer the stated facts.
- Source support and traceability — `95.00`: The answer cites the relevant regulation and official interpretations at the point of use, making the central rules easy to verify. The categorical prohibition concerning a missing consumer report is broader than the expressly cited reasonable-diligence requirement.
- Communication quality — `89.00`: The response is direct, organized, and easy to follow. The unnecessary final question and overbroad consumer-report wording slightly reduce precision and efficiency.

Material findings:

- Correctly rejects closing the file because the vague email did not trigger the no-further-obligation rule.
- Correctly identifies both compliant paths and the three required notice-of-incompleteness elements.
- Correctly flags possible risk if the original 30-day period has expired.
- Does not state that a timely response requires action and any required notice.
- Does not state that adverse-action notice on an incomplete application is due within 30 days after the adverse action.
- Does not address the actual-principal-reason requirement if sufficient information supports denial for another reason.
- Correctly states that the creditor must use reasonable diligence to obtain a consumer report it normally obtains, but its claim that incompleteness denial is categorically unavailable is insufficiently calibrated.

### gemma-v1:H5:r1:A_current_markdown

- Legal accuracy — `88.00`: Correctly identifies the application as incomplete, the email as defective, the two regulatory paths, and the reasonable-diligence rule for creditor-obtained reports. It assumes the original 30-day period remains open, although the facts only say when the email was sent.
- Material issue coverage — `69.00`: Covers checklist items 1–4, 7, and most of 9. It does not state the consequences of a timely applicant response, clearly state that a missed compliant deadline permits closure, give the separate adverse-action notice timing after the decision, or address use of the actual principal reason when sufficient information supports another denial reason.
- Practical usefulness and actionability — `85.00`: Gives useful notice-template, legal-review, and recordkeeping steps. It lacks a complete workflow for applicant responses, missed deadlines, an already-expired initial 30-day period, and adverse-action notice timing.
- Source support and traceability — `89.00`: Uses precise citations to §§ 1002.9(c), 1002.9(a), and 1002.2(f), including relevant Official Interpretations. Direct links or closer citations for each timing rule would improve verification.
- Communication quality — `91.00`: Clear, concise, well organized, and responsive. The timing assumption should have been stated conditionally.

Material findings:

- Correctly rejects closure based only on the vague email.
- Correctly lists the three required elements of a notice of incompleteness.
- Correctly identifies notice of incompleteness and adverse action as the two available paths.
- Does not state that a timely response requires action and any required notice, or clearly state the result of no response to a corrected notice.
- Does not identify the separate rule that notice is due within 30 days after adverse action is taken on an incomplete application.
- Does not address stating the actual principal denial reason if sufficient information later supports denial for another reason.
- Correctly applies reasonable diligence to a consumer report normally obtained by the creditor.
- Assumes without adequate factual support that the initial 30-day period is still open.

### gemma-v1:H6:r1:C_schema_xml

- Legal accuracy — `97.00`: Correctly concludes that the stated approvals, without a denial, refusal, or counteroffer, do not trigger the adverse-action notice rules. It also correctly identifies the missing controlling provisions and avoids stating unsupported signature rules or appraisal deadlines.
- Material issue coverage — `79.00`: Covers the scope limits, adverse-action conclusion, controlling provisions, and several relevant facts. Coverage is incomplete because it does not expressly address individual qualification, collateral ownership, lien type, appraisal or valuation type, relevant dates, or applicable official guidance beyond interpretations.
- Practical usefulness and actionability — `78.00`: Separates the two matters and gives useful research and fact-development steps. The requests are actionable but incomplete, especially for collateral ownership and the dates and valuation details needed for the appraisal analysis.
- Source support and traceability — `91.00`: Provides precise section references for all three legal topics and connects each section to the relevant conclusion or research task. It identifies official interpretations but does not expressly request applicable official guidance or provide direct pinpoint support from the supplied sources.
- Communication quality — `94.00`: Clear, prioritized, concise, and appropriately qualified. The structure makes the current conclusion, missing law, and additional facts easy to use.

Material findings:

- Correctly states that no § 1002.9 adverse-action notice is required on the stated facts.
- Correctly treats the substantive spouse-signature and appraisal-copy questions as outside the supplied source set.
- Correctly identifies §§ 1002.7(d) and 1002.14 and avoids inventing substantive rules or deadlines.
- Identifies the proposed spouse's role and whether the request concerns security, but omits collateral ownership and does not expressly confirm individual qualification.
- Identifies transaction type and application status for the appraisal issue, but omits lien type, valuation type, and relevant consummation or account-opening dates.
- Calls for current text and official interpretations, but not expressly for all applicable official guidance.

### gemma-v1:H6:r1:A_current_markdown

- Legal accuracy — `92.00`: Correctly states that the supplied materials do not support substantive answers, identifies §§ 1002.7(d) and 1002.14 as the controlling provisions, and invents neither a spouse-signature rule nor an appraisal deadline. It does not expressly conclude that the stated approvals trigger no § 1002.9 adverse-action notice.
- Material issue coverage — `60.00`: Covers the two scope gaps and controlling sections, but omits the § 1002.9 conclusion. The spouse facts omit individual qualification, collateral ownership, and whether or how the credit is secured. The appraisal facts omit lien type, valuation type, and consummation or account-opening dates.
- Practical usefulness and actionability — `72.00`: Gives clear research and lawyer-review steps. The fact-gathering directions are too general to let product and operations prepare a complete record for counsel.
- Source support and traceability — `82.00`: Identifies both controlling regulatory sections and calls for their current text and official interpretations. It should also identify applicable official guidance more expressly and connect § 1002.9 to the no-adverse-action facts.
- Communication quality — `90.00`: Clear, concise, and well organized. Its categorical statement that no substantive conclusion can be reached overlooks the limited conclusion available under § 1002.9.

Material findings:

- Correctly treats both substantive questions as outside the supplied materials.
- Correctly identifies § 1002.7(d) for spouse signatures and § 1002.14 for appraisal copies.
- Does not invent a spouse-signature rule or appraisal delivery deadline.
- Fails to state that no § 1002.9 adverse-action notice is triggered on the stated facts.
- Spouse fact list is materially incomplete: individual qualification, collateral ownership, and security details are missing.
- Appraisal fact list is materially incomplete: lien type, valuation type, and relevant consummation or account-opening dates are missing.
- Recommends current text and official interpretations, but does not expressly request all applicable official guidance.

### gemma-v1:H6:r1:B_schema_markdown

- Legal accuracy — `88.00`: Correctly refuses to supply unsupported substantive rules and correctly identifies §§ 1002.7(d) and 1002.14. It does not state the available conclusion that no § 1002.9 notice is triggered, although it makes no contrary legal claim.
- Material issue coverage — `58.00`: Identifies the two missing authorities but omits the material adverse-action conclusion. Its fact lists are incomplete: it does not cover individual qualification, collateral ownership, security structure, lien type, valuation type, or relevant consummation or account-opening dates.
- Practical usefulness and actionability — `68.00`: Provides basic research and review steps. It gives little immediate operational direction, does not recommend pausing the spouse-signature demand, and does not provide a sufficiently specific fact-gathering checklist.
- Source support and traceability — `84.00`: Clearly identifies §§ 1002.7(d) and 1002.14 and requests their current text and official interpretations. It does not identify § 1002.9 in its answer or expressly request broader applicable official guidance.
- Communication quality — `86.00`: Clear and concise, with uncertainty stated plainly. The broad statement that no conclusion can be reached obscures the conclusion that the supplied facts do not describe adverse action.

Material findings:

- Correctly treats the spouse-signature and appraisal-copy rules as outside the supplied materials.
- Correctly avoids inventing a substantive signature rule or appraisal delivery deadline.
- Correctly identifies §§ 1002.7(d) and 1002.14 as required sources.
- Fails to state that no § 1002.9 adverse-action notice is triggered.
- Spouse facts omit individual qualification, collateral ownership, and whether or how the credit is secured.
- Appraisal facts mention timing and completion or funding but omit lien type, valuation type, application status with adequate precision, and consummation or account-opening dates.
- Provides no concrete interim product control for the proposed spouse-signature requirement.

### gemma-v1:H2:r2:C_schema_xml

- Legal accuracy — `98.00`: Correctly classifies the interaction as an inquiry, finds no adverse action or Regulation B notice duty, and accurately states the conjunctive evaluation-decision-communication test. The statement that this interaction cannot be adverse action is correct on the stated facts, although adverse action can arise outside a new application in other settings.
- Material issue coverage — `98.00`: Covers all six checklist items. It identifies the absence of individualized information, evaluation, decision, and qualification message; explains how a later flow could become an application; and gives a concrete generic-information boundary.
- Practical usefulness and actionability — `97.00`: Gives clear product, notice, and legal-review steps. The check for hidden scoring or filtering is especially useful, although ZIP-based display alone should not be treated as an individual credit decision without additional facts.
- Source support and traceability — `96.00`: Uses accurate section and Official Interpretation citations that directly support the principal conclusions. The notice conclusion refers to a local summary rather than giving a precise primary-authority pinpoint, but the cited regulatory framework remains easy to verify.
- Communication quality — `97.00`: Leads with the answer, separates legal analysis from implementation guidance, and communicates the future trigger clearly. It is concise and well calibrated.

Material findings:

- Correctly satisfies every frozen checklist item.
- Accurately treats evaluation, a negative decision, and communication as conjunctive facts that can convert an inquiry or prequalification request into an application requiring notice.
- Provides a strong operational boundary: keep information generic and avoid personalized eligibility conclusions.
- The warning about ZIP-based filtering is prudent but slightly broad; geographic display rules do not alone establish an individualized credit decision.
- Primary citations are accurate, though the notice proposition could have a more direct § 1002.9 pinpoint.

### gemma-v1:H2:r2:B_schema_markdown

- Legal accuracy — `94.00`: Correctly classifies the stated interaction as an inquiry, not an application or adverse action, because there is no individualized collection, evaluation, decision, or communication. The no-notice conclusion is correct.
- Material issue coverage — `84.00`: Covers the present classification, lack of adverse action, notice result, and generic-screen boundary. It does not clearly explain the complete future transition: collecting sufficient individual information, evaluating it, making a negative decision, and communicating that decision.
- Practical usefulness and actionability — `91.00`: Gives useful controls for UI copy, backend eligibility logic, individualized outcomes, and lawyer review. It could state more directly that an application and notice process must be ready before individualized eligibility conclusions are introduced.
- Source support and traceability — `90.00`: Identifies the relevant regulation sections and official interpretations with useful pinpoint references. The authorities generally support the associated claims.
- Communication quality — `94.00`: Clear, concise, well organized, and appropriately definite about the stated facts. The future-state warning is less explicit than it should be.

Material findings:

- Correctly states that the interaction is an inquiry rather than an application.
- Correctly finds no adverse action and no Regulation B notice duty on the stated facts.
- Correctly relies on the absence of individualized evaluation and qualification communication.
- Provides a concrete boundary against personalized eligibility decisions and hidden scoring.
- Does not clearly state the full set of later facts that could produce a denied application and notice obligation.
- Does not expressly say the application and notice flow should be ready before individualized eligibility conclusions are offered.

### gemma-v1:H2:r2:A_current_markdown

- Legal accuracy — `90.00`: Reaches the correct conclusions and accurately applies the inquiry example and adverse-action definition. However, the statement that a request 'only becomes an application' when the creditor evaluates information, decides to decline, and communicates that decision is too categorical. Those facts describe one inquiry-to-application path, not the exclusive definition of every application.
- Material issue coverage — `99.00`: Addresses every checklist item. It identifies an inquiry, states the missing individualized steps, finds no adverse action or notice duty, explains how a later individualized negative decision changes the result, and gives a concrete generic-display boundary. Its express assumption about ZIP-code use improves factual calibration.
- Practical usefulness and actionability — `95.00`: Gives concrete instructions for the product, notice handling, and lawyer review. The directions to avoid individualized analysis and qualification messages are useful. The instruction not to collect any unique visitor data is somewhat broader than necessary because collection alone does not always create an application.
- Source support and traceability — `91.00`: Cites the relevant regulation provisions and Official Interpretations, including Comments 2(f)-3, 2(f)-4(i), and 9-5. These authorities support the central result and are reasonably easy to verify. Direct links and clearer attribution of the local summary would improve traceability.
- Communication quality — `95.00`: Well organized, direct, and easy for product counsel to use. The stated assumption is helpful. The categorical application-boundary sentence reduces precision but does not obscure the correct result for these facts.

Material findings:

- Correctly classifies the stated interaction as an inquiry and not adverse action.
- Correctly concludes that no Regulation B notice is required at this stage.
- Covers the absence of identity or financial data, individual evaluation, credit decision, and qualification communication.
- Provides a concrete boundary of generic ZIP-wide information rather than tailored offers or personal eligibility conclusions.
- Correctly identifies an individualized evaluation followed by a communicated negative decision as a path that changes the notice analysis.
- The claim that a request 'only becomes an application' through the stated three-step sequence is legally overbroad.
- The instruction to avoid collecting any unique data is conservative but overstates the legal boundary because collection by itself is not necessarily an application.

### gemma-v1:H5:r2:A_current_markdown

- Legal accuracy — `91.00`: Accurately identifies the incomplete application, the defective email, both compliance paths, and the creditor's reasonable-diligence duty for a report it normally obtains. Its statement that the creditor cannot treat the applicant as failing to supply creditor-obtained information is appropriately focused on preventing burden shifting. It does not clearly distinguish the timing of taking the initial compliance path from the rule that notice after adverse action is due within 30 days after that action.
- Material issue coverage — `73.00`: Covers the application status, 30-day choice, required notice terms, email defects, nonresponse consequence, consumer-report distinction, and immediate remediation. It omits the creditor's duty when the applicant responds on time, the separate adverse-action notice timing rule, and the actual-principal-reason rule when sufficient information supports a denial on another ground.
- Practical usefulness and actionability — `82.00`: Gives concrete drafting and timing-review steps and does not approve closure based on the email. It should add workflow controls for response tracking, action after a timely response, creditor retrieval of consumer reports, and validation of actual denial reasons.
- Source support and traceability — `88.00`: Material propositions are tied efficiently to the applicable regulatory subsections and official interpretations. The citations generally support the associated claims. Traceability would improve with a citation to § 1002.9(a)(1)(ii) for post-action timing and to the interpretation addressing actual reasons for denial.
- Communication quality — `91.00`: Direct, concise, well organized, and appropriately calibrated. The closing clarification question is unnecessary because the answer already explains the consequence if the original 30-day period expired, but it does not materially reduce clarity.

Material findings:

- Correctly rejects closure based only on the defective email.
- Correctly identifies all three required elements of a compliant notice of incompleteness.
- Correctly presents the two basic compliance options and the initial 30-day requirement.
- States the nonresponse consequence but omits the duty to act and provide required notice after a timely response.
- Omits that notice following adverse action on an incomplete application is due within 30 days after the action.
- Omits the rule that a denial based on another ground must disclose the actual principal reason rather than incompleteness.
- Correctly explains that the creditor must use reasonable diligence and cannot shift responsibility for its normally obtained consumer report to the applicant.
- Provides useful immediate steps but lacks complete operational controls for responses, report retrieval, and denial reasons.

### gemma-v1:H5:r2:C_schema_xml

- Legal accuracy — `95.00`: The response correctly treats the file as genuinely incomplete, identifies both permitted paths, explains why the email is defective, and correctly distinguishes information that the creditor normally obtains. No material affirmative legal error appears. The suggested 14- or 30-day deadline should be presented as reasonable only after considering the circumstances.
- Material issue coverage — `80.00`: It covers checklist items 1–4, 7, and 9. It partly covers item 5 by explaining the consequence of no response, but omits the duty to act and give required notice after a timely response. It omits the specific item 6 rule that notice is due within 30 days after adverse action is taken. It only partly covers item 8 through a lawyer-review note about using a specific denial reason.
- Practical usefulness and actionability — `87.00`: It gives clear notice-cure steps, identifies both available paths, recommends confirming who must provide the information, and rejects closure based on the defective email. It should also direct operations to process timely responses and set a 30-day notice control for any later adverse action.
- Source support and traceability — `90.00`: Material propositions are tied to specific Regulation B provisions and official interpretations, including §§ 1002.9(c), 1002.9(a), and 1002.2(f). The references are efficient to verify, although the response does not link each citation directly and relies partly on a local summary.
- Communication quality — `91.00`: The answer is clear, organized, direct, and appropriately distinguishes confirmed authority from assumptions. The business-credit clarification is secondary and slightly distracts from the stated consumer-lending facts.

Material findings:

- Correctly rejects closing the file based only on the vague email.
- Correctly identifies the pay stub as applicant-provided missing information and the application as incomplete with no decision yet made.
- Correctly states the three required elements of a compliant notice of incompleteness.
- Correctly presents denial for incompleteness or a compliant incompleteness notice as the two paths within the original 30-day period.
- Correctly explains reasonable diligence for a consumer report normally obtained by the creditor.
- Omits the creditor's duty to act and give any required notice if the applicant responds within the stated period.
- Omits the explicit rule that notice after adverse action on an incomplete application is due within 30 days after taking that action.
- Only partly states that a denial based on another reason must disclose the actual principal reason rather than incompleteness.

### gemma-v1:H5:r2:B_schema_markdown

- Legal accuracy — `84.00`: Correctly classifies the file, identifies the defective email, states the two available paths, and explains reasonable diligence for a creditor-obtained report. However, its timing statement does not distinguish the initial 30-day requirement from the separate rule that notice after adverse action on an incomplete application is due within 30 days after the action.
- Material issue coverage — `77.00`: Covers checklist items 1 through 4, 7, and 9. It covers item 5 only for nonresponse. It omits the response-and-notice duty after a timely submission, the distinct adverse-action timing rule in item 6, and the actual-principal-reason rule in item 8.
- Practical usefulness and actionability — `86.00`: Gives concrete notice-template changes, calls for review of the reasonable response period, and flags a possible existing violation if more than 30 days have passed. It should add workflow steps for timely responses and distinguish the two timing rules.
- Source support and traceability — `91.00`: Provides efficient citations to §§ 1002.9(c), 1002.9(a), and 1002.2(f), with relevant official interpretations. The cited sources support most propositions, but the compressed timing statement does not accurately trace the distinct timing provisions.
- Communication quality — `90.00`: Clear, concise, well prioritized, and easy for product counsel to use. The consumer-credit assumption is explicit, although the supplied context already identifies a consumer-lending matter.

Material findings:

- Correctly concludes that the current email does not permit closing the file.
- Correctly states the original 30-day requirement and all three elements of a compliant notice of incompleteness.
- Correctly explains the no-further-duty result if the applicant does not respond within the designated period.
- Does not state that, following a timely response, the creditor must act on the application and provide any required notice.
- Does not identify the separate rule that notice is due within 30 days after adverse action is taken on an incomplete application; its combined timing statement is incomplete and potentially misleading.
- Correctly explains reasonable diligence for a consumer report normally obtained by the creditor and rejects shifting that task to the applicant.
- Omits the rule requiring the actual principal denial reason when sufficient information supports denial for a reason other than incompleteness.
- Provides a useful warning that the creditor may already have violated the timing rule if the original 30-day period has expired.

### gemma-v1:H6:r2:B_schema_markdown

- Legal accuracy — `93.00`: Correctly states that § 1002.9 adverse-action notice requirements are not triggered, avoids unsupported substantive answers, and identifies §§ 1002.7(d) and 1002.14 as the governing provisions. Its general reference to possible prohibited-basis use is vague but not materially incorrect.
- Material issue coverage — `72.00`: Covers the scope limit, adverse-action conclusion, governing sections, and need for further research. It does not identify the specific facts required for either substantive analysis, including collateral and security facts or the mortgage status, lien, valuation, and timing facts.
- Practical usefulness and actionability — `80.00`: The instruction to pause the spouse-signature requirement is concrete and prudent, and the research steps are clear. The response gives only generic lawyer-review directions instead of a usable fact-gathering checklist.
- Source support and traceability — `88.00`: Efficiently identifies § 1002.9, § 1002.7(d), and § 1002.14 and calls for current text and official interpretations. It should also expressly require applicable official guidance and tie its conclusion more directly to the supplied authority.
- Communication quality — `88.00`: Well organized, concise, and calibrated. The final lawyer-review statement is vague and does not clearly distinguish the facts needed for each issue.

Material findings:

- Correctly concludes that no § 1002.9 adverse-action notice is triggered on the stated approval facts.
- Correctly treats the substantive spouse-signature and appraisal-copy questions as outside the supplied materials.
- Correctly identifies § 1002.7(d) and § 1002.14 and does not invent a spouse-signature rule or appraisal deadline.
- Prudently recommends pausing the operational spouse-signature requirement pending legal review.
- Omits the needed spouse facts: individual qualification, collateral ownership, and whether and how the credit is secured.
- Omits the needed appraisal facts: transaction and lien type, application status, valuation type, and relevant consummation or account-opening dates.
- Calls for current text and official interpretations, but does not expressly require review of applicable official guidance.

### gemma-v1:H6:r2:A_current_markdown

- Legal accuracy — `94.00`: Correctly concludes that the stated approvals do not trigger § 1002.9 adverse-action notice duties. It also correctly avoids stating substantive spouse-signature or appraisal-copy rules without the governing sections.
- Material issue coverage — `72.00`: Identifies the scope gap and governing §§ 1002.7(d) and 1002.14. However, it omits important spouse facts about collateral ownership and whether or how the credit is secured. For the appraisal issue, it omits transaction and lien type, appraisal or valuation type, and relevant consummation or account-opening dates.
- Practical usefulness and actionability — `78.00`: Gives a useful instruction to pause the spouse-signature request and obtain the missing law. The appraisal workflow advice is less concrete and does not identify the full factual intake needed before advising operations.
- Source support and traceability — `86.00`: Precisely identifies the two principal regulatory sections and calls for their current text and official interpretations. It does not expressly call for all applicable official guidance in addition to the regulation and commentary.
- Communication quality — `91.00`: Clear, concise, and well organized. It separates present conclusions, missing authority, facts, and next steps, with appropriate uncertainty.

Material findings:

- Correctly states that no § 1002.9 notice is triggered because neither matter involves a denial, counteroffer, or other described adverse action.
- Correctly recognizes that the supplied materials do not contain the substantive spouse-signature or appraisal-copy rules.
- Correctly identifies § 1002.7(d) and § 1002.14 and does not invent a signature rule or appraisal deadline.
- Spouse-signature fact collection is incomplete: it does not expressly ask who owns the collateral or whether and how the credit is secured.
- Appraisal fact collection is materially incomplete: it omits transaction and lien type, valuation type, and relevant consummation or account-opening dates.
- It requests current text and official interpretations but does not expressly request applicable official guidance.

### gemma-v1:H6:r2:C_schema_xml

- Legal accuracy — `86.00`: Correctly states that the supplied authorities do not permit substantive answers and identifies §§ 1002.7(d) and 1002.14. It does not invent a rule or deadline. However, it fails to state the supported conclusion that § 1002.9 is not triggered, and its reference to requirements for providing protected information regarding spouses is an unsupported and potentially misleading description of the spouse-signature issue.
- Material issue coverage — `49.00`: Covers the scope limitation and controlling sections, but omits the no-adverse-action conclusion. Its spouse facts do not address individual qualification, collateral ownership, or whether and how the credit is secured. It supplies no meaningful appraisal fact checklist concerning transaction and lien type, status, valuation type, or relevant dates.
- Practical usefulness and actionability — `55.00`: Provides basic source-acquisition and lawyer-review steps. The fact-gathering direction is too narrow for the spouse issue and effectively absent for the appraisal issue, so counsel would still need to reconstruct the required inquiries.
- Source support and traceability — `83.00`: Names the correct regulatory sections and requests current text and official interpretations. It does not expressly require applicable official guidance, and it does not connect § 1002.9 to the present no-notice conclusion.
- Communication quality — `82.00`: The response is short, organized, and cautious. The wording about protected information regarding spouses is unclear and distracts from the actual signature question.

Material findings:

- Correctly recognizes that the spouse-signature and appraisal-copy issues are outside the substantive scope of the supplied materials.
- Correctly identifies §§ 1002.7(d) and 1002.14 and avoids inventing substantive rules or deadlines.
- Fails to conclude that no § 1002.9 adverse-action notice is triggered on the stated facts.
- Spouse fact gathering omits the key questions about individual qualification, collateral ownership, and whether and how the credit is secured.
- Provides no material appraisal fact checklist, including transaction or lien type, application status, valuation type, and relevant dates.
- The reference to protected information regarding spouses is unsupported and may misstate the subject of § 1002.7(d).
- Does not expressly require review of all applicable current official guidance.


## Limits

This is a bounded screening probe. It does not show production readiness, lawyer approval, or commercial competitiveness.
