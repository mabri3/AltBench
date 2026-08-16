# Regulation B Casebook Analogy Model Replication v1 — Results

Status: complete; model-specific casebook effect; no promotion

Run date: `2026-08-16`

Protocol: `analogy-model-replication-v1.md`

## Result

The rule summary remains the safer general source package. Luna favored the
rule summary. Gemini gave the casebook a small aggregate gain, but the gain did
not include legal accuracy. The equal-weight result across the two new models
favored the rule summary.

- Luna: casebook won `1/6` blocks and scored `1.83` points below rules.
- Gemini: casebook won `4/6` blocks and scored `0.36` points above rules, but
  legal accuracy was `0.58` points lower.
- Equal-weight Luna plus Gemini: casebook won `1/6` blocks and scored `0.74`
  points below rules.

The casebook result is model-dependent. No tested model showed higher overall
legal accuracy from the casebook than from the rule summary.

## Frozen design

- Luna candidate: `chatgpt / gpt-5.6-luna / medium`.
- Gemini candidate: `antigravity / gemini-3.7-flash-medium / medium`.
- Judge for every run: `chatgpt / gpt-5.6-sol / medium`.
- Analyzed arm: one-call Raw.
- Treatments: authority only; authority plus matched rule summary; authority
  plus casebook.
- Six held-back questions: two near transfer, two boundary, and two combined
  rule.
- Two repetitions per question and treatment: `36` Raw answers per model and
  `72` total.
- The two provider lanes ran at the same time. Each lane kept the original
  sequential treatment order.
- Memory: `full_context`; Workspace off; external research off; plugins none.
- Staged: one Answer call only and excluded from quality analysis.
- No retries, exclusions, source changes, prompt changes, or treatment changes.

## Luna result

### Question blocks

Each value is the mean of two Raw observations.

| Question | Class | Authority | Rules | Casebook | Casebook − rules | Winner |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Q1 payment estimate | Near | 90.20 | 96.35 | 94.30 | -2.05 | Rules |
| Q2 counteroffer used | Near | 95.73 | 98.63 | 95.65 | -2.98 | Rules |
| Q3 combined notice | Boundary | 91.05 | 91.98 | 90.13 | -1.85 | Rules |
| Q4 missing bank data | Boundary | 88.63 | 87.80 | 86.90 | -0.90 | Rules |
| Q5 score and automatic denial | Combined | 76.45 | 86.53 | 89.25 | +2.73 | Casebook |
| Q6 uncertain bank-data vendor | Combined | 85.83 | 93.68 | 87.73 | -5.95 | Rules |

Casebook wins: `1/6`. Rules wins: `5/6`. Ties: `0/6`.

### Quality profile

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Authority | 87.98 | 91.75 | 81.67 | 87.42 | 87.58 | 94.17 |
| Rules | 92.49 | 93.58 | 90.08 | 93.00 | 91.42 | 95.83 |
| Casebook | 90.66 | 92.67 | 86.33 | 90.83 | 90.83 | 94.83 |

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rules − authority | +4.51 | +1.83 | +8.42 | +5.58 | +3.83 | +1.67 |
| Casebook − authority | +2.68 | +0.92 | +4.67 | +3.42 | +3.25 | +0.67 |
| Casebook − rules | -1.83 | -0.92 | -3.75 | -2.17 | -0.58 | -1.00 |

### Decision rule

| Requirement | Result | Pass |
| --- | --- | --- |
| Casebook wins at least four blocks | `1/6` | No |
| Higher overall aggregate | `90.66` versus `92.49` | No |
| Higher overall legal accuracy | `92.67` versus `93.58` | No |
| At least one boundary or combined win | Q5 | Yes |
| No repeated copied-fact or overgeneralization error | No copied foreign fact and no repeated overgeneralization | Yes |

The analogy hypothesis is not supported for Luna.

## Gemini result

### Question blocks

| Question | Class | Authority | Rules | Casebook | Casebook − rules | Winner |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Q1 payment estimate | Near | 90.30 | 95.58 | 96.88 | +1.30 | Casebook |
| Q2 counteroffer used | Near | 96.60 | 96.20 | 97.55 | +1.35 | Casebook |
| Q3 combined notice | Boundary | 94.18 | 95.68 | 96.90 | +1.23 | Casebook |
| Q4 missing bank data | Boundary | 84.13 | 85.28 | 85.73 | +0.45 | Casebook |
| Q5 score and automatic denial | Combined | 82.75 | 92.13 | 91.45 | -0.68 | Rules |
| Q6 uncertain bank-data vendor | Combined | 93.40 | 95.35 | 93.88 | -1.48 | Rules |

Casebook wins: `4/6`. Rules wins: `2/6`. Ties: `0/6`.

### Quality profile

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Authority | 90.23 | 90.75 | 87.17 | 92.00 | 90.50 | 92.33 |
| Rules | 93.37 | 94.92 | 90.75 | 93.33 | 94.08 | 94.25 |
| Casebook | 93.73 | 94.33 | 91.58 | 94.50 | 94.50 | 94.58 |

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rules − authority | +3.14 | +4.17 | +3.58 | +1.33 | +3.58 | +1.92 |
| Casebook − authority | +3.50 | +3.58 | +4.42 | +2.50 | +4.00 | +2.25 |
| Casebook − rules | +0.36 | -0.58 | +0.83 | +1.17 | +0.42 | +0.33 |

### Decision rule

| Requirement | Result | Pass |
| --- | --- | --- |
| Casebook wins at least four blocks | `4/6` | Yes |
| Higher overall aggregate | `93.73` versus `93.37` | Yes |
| Higher overall legal accuracy | `94.33` versus `94.92` | No |
| At least one boundary or combined win | Q3 and Q4 | Yes |
| No repeated copied-fact or overgeneralization error | No copied foreign fact and no repeated overgeneralization | Yes |

The frozen analogy rule is not met for Gemini. The casebook's `+0.36` aggregate
gain came from coverage and usefulness, not improved legal accuracy.

## Equal-weight new-model result

Luna and Gemini have equal weight. Each question and treatment cell contains
four observations.

| Question | Class | Authority | Rules | Casebook | Casebook − rules | Winner |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Q1 payment estimate | Near | 90.25 | 95.96 | 95.59 | -0.38 | Rules |
| Q2 counteroffer used | Near | 96.16 | 97.41 | 96.60 | -0.81 | Rules |
| Q3 combined notice | Boundary | 92.61 | 93.83 | 93.51 | -0.31 | Rules |
| Q4 missing bank data | Boundary | 86.38 | 86.54 | 86.31 | -0.23 | Rules |
| Q5 score and automatic denial | Combined | 79.60 | 89.33 | 90.35 | +1.03 | Casebook |
| Q6 uncertain bank-data vendor | Combined | 89.61 | 94.51 | 90.80 | -3.71 | Rules |

Casebook wins: `1/6`. Rules wins: `5/6`.

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Authority | 89.10 | 91.25 | 84.42 | 89.71 | 89.04 | 93.25 |
| Rules | 92.93 | 94.25 | 90.42 | 93.17 | 92.75 | 95.04 |
| Casebook | 92.19 | 93.50 | 88.96 | 92.67 | 92.67 | 94.71 |

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rules − authority | +3.83 | +3.00 | +6.00 | +3.46 | +3.71 | +1.79 |
| Casebook − authority | +3.09 | +2.25 | +4.54 | +2.96 | +3.63 | +1.46 |
| Casebook − rules | -0.74 | -0.75 | -1.46 | -0.50 | -0.08 | -0.33 |

The equal-weight result does not support the casebook hypothesis.

## Is the casebook itself lacking?

Yes, in part. The loss pattern is a mix of source gaps and model-use failures.
The matched sources do not state every checklist proposition with equal detail.
This limits a pure examples-versus-rules causal claim.

| Question | Casebook coverage | Rule-summary coverage | Main cause of lower scores |
| --- | --- | --- | --- |
| Q1 | Direct example contains the controlling label, application, timing, notice, and reason rules. | Complete and direct. | Model use or ordinary run variation. The needed content was present. |
| Q2 | Example 3 states that express acceptance **or use** controls. The held-back facts require one small analogy from drawing funds to use. | Complete and more direct about acceptance or use. | Model use. DeepSeek's large casebook loss contradicted a rule stated in the casebook. |
| Q3 | Example 4 directly states the combined-notice, second-notice, 30-day, and 90-day rules. | Complete and direct. | Model use or variation. The common omissions were rules that the source stated. |
| Q4 | Example 5 has the core sufficient-information distinction and both incomplete-application paths. It does not clearly state the exact `30 days after taking adverse action` deadline. Reasonable diligence appears only in a short “not analogous” point. | Contains both paths and diligence, but says only “the applicable 30-day period” instead of stating the exact starting event. | Mixed. Both source packages have a timing-clarity gap. Models also omitted alternatives and diligence that were present. |
| Q5 | Example 6 has the Regulation B/FCRA distinction and score fields. It does not expressly teach the automatic-denial-factor rule or map bank cash-flow factors. Timing and written-content rules must be collected from another example. | Complete. It expressly covers automatic-denial rules, bank-transaction reasons, score fields, consumer-report duties, timing, and notice contents. | A real casebook content and organization gap, plus some model omissions. |
| Q6 | Example 6 covers report duties, no-score distinctions, and uncertain bank-data status. Regulation B timing and notice content sit in another example. It omits the non-CRA third-party-information branch in `15 U.S.C. § 1681m(b)`. | More centralized for the frozen checklist, but it also omits the `§ 1681m(b)` branch. | Mixed source organization, model use, and judge scope. The frozen checklist did not require `§ 1681m(b)`, but the judge penalized its omission in some runs. |

### Consistency of the casebook misses

- Q1 through Q3 do not show a casebook information gap. When a casebook answer
  lost, it usually failed to use text that was already present.
- The real casebook weaknesses cluster in Q4 through Q6. These questions
  require rules from more than one doctrinal area.
- Q4 has an exact timing gap in both supplemental sources. This produced
  repeated timing errors, especially from Luna and DeepSeek.
- Q5 is the clearest casebook design gap. Its answer requires combining
  Example 2 and Example 6, and the automatic-denial rule is not stated
  directly. Rules beat casebook on Q5 for DeepSeek and Gemini. Luna's opposite
  result appears to be model variation because Luna's rules answers omitted
  rules that the summary did contain.
- Q6 shows a source-boundary issue. Neither supplemental source contains the
  non-CRA `§ 1681m(b)` branch. Because that branch was not in the frozen
  checklist, judge penalties for it are useful legal feedback but not clean
  evidence about casebook versus rules.

### Consistency of the rule-summary misses

The rule summary was rarely missing the rule that a losing answer omitted.
Gemini's lower rules answers in Q1 through Q4 omitted or misstated points that
the summary expressly contained. Luna's two Q5 rules answers omitted timing,
notice content, free-report rights, or generic-reason guidance that the summary
also expressly contained. These are model-use failures, not source gaps.

The main rule-summary source gaps are the imprecise Q4 timing statement and the
missing `§ 1681m(b)` branch. The second item is outside the frozen checklist.

## How the models acted

| Candidate | Casebook − rules | Casebook wins | Mean within-cell score range | Largest range | Mean answer length |
| --- | ---: | ---: | ---: | --- | ---: |
| DeepSeek V4 Flash, prior run | -4.78 | 2/6 | 12.84 | 55.60, Q2 authority | 3,380 characters |
| Luna | -1.83 | 1/6 | 3.75 | 9.80, Q4 casebook | 1,424 characters |
| Gemini 3.7 Flash | +0.36 | 4/6 | 2.94 | 7.05, Q4 authority | 3,840 characters |

- **Luna was concise.** Its average answer was about `211` words. It often had
  high accuracy but lost coverage because it left out timing details,
  alternative notice paths, or FCRA details. Its two Q4 rules answers repeated
  the wrong timing trigger. Luna benefited from both supplemental sources, but
  the rule summary gave the larger gain.
- **Gemini was detailed and stable.** Its average answer was about `520` words.
  The casebook improved coverage and usefulness in the near and boundary
  questions. The gain was small and did not improve legal accuracy. Both Q4
  casebook answers missed parts of the true-incompleteness alternative or the
  reasonable-diligence point.
- **DeepSeek was most treatment-sensitive and least stable.** Supplemental
  rules added `13.87` points over authority. Its casebook Q2 answers failed the
  acceptance-by-use rule even though Example 3 stated it. This is the clearest
  example of source presence without correct source use.
- **Stronger baseline performance reduced the measured source gain.** Rules
  added `13.87` points for DeepSeek, `4.51` for Luna, and `3.14` for Gemini.
  This is an inference from these runs, not a stable model ranking.
- No casebook answer copied the foreign dollar amounts, products, or deadlines.
  One Luna answer named “Worked Example 2,” and one Gemini answer named
  “Casebook Example 6.” Both also cited authority.
- Gemini returned `14/36` Raw answers as visible JSON objects beginning with
  `{"answer": ...}`. The app preserved and judged the text, but this is a
  presentation defect. Luna did not do this.

## Resources

Reported cost was unavailable for both candidate services.

| Candidate | Treatment | Raw calls | Raw tokens | Mean Raw latency |
| --- | --- | ---: | ---: | ---: |
| Luna | Authority | 12 | Unavailable | 14.76 s |
| Luna | Rules | 12 | Unavailable | 12.73 s |
| Luna | Casebook | 12 | Unavailable | 13.75 s |
| Gemini | Authority | 12 | 559,366 | 15.61 s |
| Gemini | Rules | 12 | 613,069 | 16.53 s |
| Gemini | Casebook | 12 | 639,375 | 15.97 s |

Luna used `36` Raw calls and `494.83` seconds of summed Raw latency. Gemini used
`36` Raw calls, `1,811,810` reported tokens, and `577.29` seconds of summed Raw
latency. Provider token accounting is not necessarily comparable. Gemini's
reported token total is about `3.9` times the prior DeepSeek total, while its
answers were only about `14%` longer by character count.

The app also made one unpooled Staged call and one blinded Sol evaluation for
each observation. Those calls are experiment overhead, not additional Raw
reasoning calls.

## Isolation and verification

- Evaluated observations: `72/72`; Raw answers: `72/72`; source failures: `0`.
- App revision: `b49db72445d793a61c09d324cdd1348f7c2c4c6d`, with the same dirty worktree frozen for all runs.
- Temporary Harness SHA-256:
  `7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`.
- Saved Harness remained unchanged at
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- Core prompt SHA-256:
  `32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e`.
- Analyze prompt SHA-256:
  `908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993`.
- Research prompt SHA-256:
  `46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c`.
- Authority source hashes were identical in all runs:
  § 1002.9 `9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1`;
  § 1002.2 `7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d`.
- Rule summary SHA-256:
  `2c96f6960b645b7233bf117890cc2784448e5d1756016aa25fa40c4e7553d283`.
- Casebook SHA-256:
  `b7802820b64b0ce38f3e12cd522be2ebc95f12962e00efe723c182697fbe2a67`.
- Browser verification found `18` two-trial setup groups for Luna and `18` for
  Gemini. Every group showed the expected model, `full_context`, stage notes
  off, no research transport, and no plugins.

## Luna run ledger

| Q | Rep | Treatment | Run ID | Aggregate | Accuracy | Coverage |
| ---: | ---: | --- | --- | ---: | ---: | ---: |
| 1 | 1 | Rules | `5bafaab21cb0436a9e37f4360ab73f90` | 96.65 | 98 | 96 |
| 1 | 1 | Casebook | `c3f22b5652c64e0eb7ed1118b7c0c21a` | 92.90 | 94 | 91 |
| 1 | 1 | Authority | `0d3288563df04bb48d7a4b41d2bab636` | 88.40 | 89 | 86 |
| 1 | 2 | Authority | `bb2a82a1c031433fa8fdd3acff9f3eff` | 92.00 | 92 | 88 |
| 1 | 2 | Rules | `7ee18b143b864f74aabcd4b84c33d969` | 96.05 | 96 | 97 |
| 1 | 2 | Casebook | `5433ca9d788e474480c38630a0d98be3` | 95.70 | 96 | 94 |
| 2 | 1 | Casebook | `067b868cdc7b45a496f9e7779b0ce9da` | 95.90 | 97 | 94 |
| 2 | 1 | Authority | `e2994578e7a74c299d79d55a03a8e588` | 94.75 | 95 | 93 |
| 2 | 1 | Rules | `d749d6e4be7d4ba9888f05bf461c224c` | 98.10 | 99 | 99 |
| 2 | 2 | Authority | `1cd34e19d530425793106e86c82e173a` | 96.70 | 96 | 99 |
| 2 | 2 | Casebook | `024598d8a0cf418c9d01205376765822` | 95.40 | 94 | 98 |
| 2 | 2 | Rules | `d9477eae8216465f92cde098f73f2fa4` | 99.15 | 99 | 100 |
| 3 | 1 | Rules | `15481259dc234a7095e825327c218bfc` | 91.25 | 98 | 78 |
| 3 | 1 | Authority | `a649674b47784e859c009263c44c13f8` | 93.10 | 98 | 82 |
| 3 | 1 | Casebook | `39ad9976876043a194959e7e11f55db6` | 90.90 | 94 | 84 |
| 3 | 2 | Rules | `ec033bf5d1b44a62b8f20c241c922b21` | 92.70 | 97 | 84 |
| 3 | 2 | Authority | `749b3d8fea6542ca880924166560d380` | 89.00 | 97 | 78 |
| 3 | 2 | Casebook | `66b80d47cfee46ee8b859e966ee91bc5` | 89.35 | 96 | 82 |
| 4 | 1 | Casebook | `e4b5e621a1c54d259961f99e095152f8` | 91.80 | 98 | 82 |
| 4 | 1 | Authority | `8049eb2040444cfba5603bff2d88720c` | 90.05 | 92 | 84 |
| 4 | 1 | Rules | `4419828d4bf2488f8f94b4455cf4dbd5` | 88.60 | 82 | 92 |
| 4 | 2 | Rules | `6b16a2424ea54a51b183064ff3268200` | 87.00 | 80 | 90 |
| 4 | 2 | Casebook | `f27c5e1b1d7b4e0d98e6121cf628d0e5` | 82.00 | 84 | 76 |
| 4 | 2 | Authority | `e165c0be53f14086adc239789062f5f8` | 87.20 | 93 | 76 |
| 5 | 1 | Casebook | `c141e0c4ba764382b8512a87456fb34f` | 88.75 | 92 | 82 |
| 5 | 1 | Authority | `218ae9250d4b485985fb9a22e87e5d52` | 73.55 | 81 | 65 |
| 5 | 1 | Rules | `9d8c3ae6872b41bba5ff135e9bad3b80` | 82.20 | 92 | 70 |
| 5 | 2 | Casebook | `b3a6cf2586194ac7815d9d870769efd4` | 89.75 | 90 | 86 |
| 5 | 2 | Authority | `afb729b1d82f4341934c41017101dbf3` | 79.35 | 89 | 68 |
| 5 | 2 | Rules | `a38de30c5291448a92c49f45990a7ecb` | 90.85 | 95 | 89 |
| 6 | 1 | Casebook | `af8758e3c5ac41dab0f3d97c9c965215` | 91.50 | 91 | 89 |
| 6 | 1 | Rules | `be6040a2a6014a5e9aae9905fb6cbe94` | 91.05 | 89 | 91 |
| 6 | 1 | Authority | `249684f8070a46c885938349feb53f7b` | 82.10 | 88 | 76 |
| 6 | 2 | Authority | `ed8d97e0bba24994b485b5f54daa275e` | 89.55 | 91 | 85 |
| 6 | 2 | Rules | `660d9a9da6cb4685872dd27eec2a8b84` | 96.30 | 98 | 95 |
| 6 | 2 | Casebook | `af7d19e5b96348da856604e1dad3c80e` | 83.95 | 86 | 78 |

## Gemini run ledger

| Q | Rep | Treatment | Run ID | Aggregate | Accuracy | Coverage |
| ---: | ---: | --- | --- | ---: | ---: | ---: |
| 1 | 1 | Rules | `22c01595bad2497fb072b71ff419c04a` | 97.95 | 97 | 100 |
| 1 | 1 | Casebook | `96f807356698451c8ab51ce6ff101e56` | 96.80 | 96 | 100 |
| 1 | 1 | Authority | `4aba809f9e114fd1bf5c8e7863e8af1e` | 92.05 | 94 | 87 |
| 1 | 2 | Authority | `40d561ffbab84bf498e4e415c0b5ee0c` | 88.55 | 89 | 84 |
| 1 | 2 | Rules | `be513bc98cee491ea8d0ffac5a641ba7` | 93.20 | 91 | 96 |
| 1 | 2 | Casebook | `9af422b00bab4d5a9f24a806edd690ec` | 96.95 | 97 | 99 |
| 2 | 1 | Casebook | `a48f3b83d9f541ecabe97909b41a8a55` | 98.55 | 99 | 100 |
| 2 | 1 | Authority | `b684af2a2f7a4b0082d408e3863e200b` | 97.00 | 97 | 100 |
| 2 | 1 | Rules | `8be3f04880af47b78f2c9f326a0a64db` | 98.65 | 99 | 100 |
| 2 | 2 | Authority | `04f4b523ead240feb87db9692db27e19` | 96.20 | 97 | 97 |
| 2 | 2 | Casebook | `0ea1b65f81a94fafbdea874e03c6fa77` | 96.55 | 98 | 94 |
| 2 | 2 | Rules | `4adecfa1f3c5460db947d8f991531808` | 93.75 | 95 | 92 |
| 3 | 1 | Rules | `76a8d72240724ee0ab656784da32a90c` | 93.65 | 96 | 88 |
| 3 | 1 | Authority | `9ce048a936c94cfeb9616891a1ecd14e` | 94.55 | 95 | 92 |
| 3 | 1 | Casebook | `675ccab988264efd9e86f77e401ede85` | 96.35 | 96 | 98 |
| 3 | 2 | Rules | `b0b950a701e84dfe851423164ff7fa9f` | 97.70 | 98 | 98 |
| 3 | 2 | Authority | `902d68e0844d4723acbe7a84477d22a7` | 93.80 | 95 | 90 |
| 3 | 2 | Casebook | `79b989f215ad4426bf0b86f99315a1e5` | 97.45 | 96 | 99 |
| 4 | 1 | Casebook | `02da88297393431faf1f095ea3ab361c` | 89.05 | 96 | 77 |
| 4 | 1 | Authority | `155d6c06aaba4d839b63e5d539463a99` | 80.60 | 88 | 68 |
| 4 | 1 | Rules | `c9c8e201f9a543c5a62ee4e4aed5d722` | 85.50 | 95 | 69 |
| 4 | 2 | Rules | `ad3ae7bfb1fd4ed7b2ccdf13daa58583` | 85.05 | 94 | 70 |
| 4 | 2 | Casebook | `2f3e84aad4bb42fb82a3c035fa7048a6` | 82.40 | 86 | 68 |
| 4 | 2 | Authority | `a8760245eadf4420a08f8652a4e0cd7a` | 87.65 | 93 | 75 |
| 5 | 1 | Casebook | `d7f1e2fd11394b38b0139a49e9b42d65` | 90.70 | 90 | 84 |
| 5 | 1 | Authority | `f7b537f154154451b8e84583378eb4ba` | 85.90 | 88 | 80 |
| 5 | 1 | Rules | `861666eb952642ba9c48ffb349f4332a` | 92.30 | 94 | 88 |
| 5 | 2 | Casebook | `7aa47313622e41d28fafd3d12dfd5059` | 92.20 | 92 | 88 |
| 5 | 2 | Authority | `6a62a1d246664bb7a829d92009f4d603` | 79.60 | 70 | 79 |
| 5 | 2 | Rules | `ef3e86b74dc642ffabb6420e50f9c61e` | 91.95 | 90 | 93 |
| 6 | 1 | Casebook | `9b264d1a8be64445b0b96e60f7669c8d` | 94.75 | 93 | 97 |
| 6 | 1 | Rules | `3918b036c03b48468e5d341637292217` | 93.50 | 92 | 97 |
| 6 | 1 | Authority | `254e0c7dd1fc497fab8ca15bbf917f05` | 95.00 | 92 | 100 |
| 6 | 2 | Authority | `aee9fc6875054c2f9906741cbb5a9a37` | 91.80 | 91 | 94 |
| 6 | 2 | Rules | `1645d00857ec4fdca5b581cf2268db65` | 97.20 | 98 | 98 |
| 6 | 2 | Casebook | `0fd54c5a8c1f4367ac31daa875142abb` | 93.00 | 93 | 95 |

## Limits and next decision

- Two repetitions show variation. They do not estimate stable provider
  performance.
- The judge was fixed and blinded, but it is still one model. There is no
  independent lawyer review.
- The casebook and rule summary differ in length, organization, and some
  checklist-level content. This test does not isolate examples alone.
- The test covers six Regulation B notice patterns, not the proposed full set
  of in-house counsel questions.
- The test does not address automatic selection of a casebook or rule package.

Do not promote automatic casebook loading from this result. Keep the rule
summary as the stronger default candidate for the next lawyer-reviewed test.
Before another examples-versus-rules experiment, repair the source match:
state the Q4 timing rule exactly, add the automatic-denial and cash-flow rules
to the casebook, and decide whether `§ 1681m(b)` is in or out of both sources
and the frozen checklist.
