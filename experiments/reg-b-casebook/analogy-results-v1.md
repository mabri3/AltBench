# Regulation B Casebook Analogy Test v1 — Results

Status: complete; analogy hypothesis not supported; no promotion

Run date: `2026-08-15`

Protocol: `analogy-test-v1.md`

## Result

The worked-example casebook did not beat the matched no-example rule summary.
It won two of six question blocks, not the required four. Its overall Raw
quality was `4.78` points lower, and its legal-accuracy mean was `6.08` points
lower. The matched rule summary was the best treatment in this test.

The casebook remains a useful design example, but this version did not earn
promotion, automatic selection, or expansion. The earlier 2×2 gain is better
explained by compact legal content than by a proven analogy benefit.

## Frozen design

- Model: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Analyzed arm: one-call Raw.
- Treatments: authority only; authority plus matched rule summary; authority
  plus casebook.
- Six held-back questions: two near transfer, two boundary, and two combined
  rule.
- Two repetitions per question and treatment; `36` analyzed Raw answers.
- Memory: `full_context`; Workspace off; external research off; plugins none.
- Staged: one Answer call only and excluded from the quality analysis.
- Judge: blinded Sol evaluation with the frozen question checklist added to the
  unsaved judge prompt.
- Order: the preregistered seed-`20260815` sequential order.

The judge schema stores dimension scores and checklist-based findings, but it
does not store a separate numeric score for each checklist item. The block
result below therefore uses the judge's checklist-constrained weighted
aggregate. This is a protocol limitation. It does not change the decision
because the casebook also failed the separately named legal-accuracy test.

## Question blocks

Each value is the mean of two Raw observations.

| Question | Class | Authority | Rules | Casebook | Casebook − rules | Block result |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Q1 payment estimate | Near | 76.53 | 98.18 | 98.05 | -0.13 | Rules |
| Q2 counteroffer used | Near | 61.70 | 93.10 | 65.40 | -27.70 | Rules |
| Q3 combined notice | Boundary | 95.80 | 95.30 | 96.15 | +0.85 | Casebook |
| Q4 missing bank data | Boundary | 80.40 | 81.43 | 85.98 | +4.55 | Casebook |
| Q5 score and automatic denial | Combined | 70.45 | 90.15 | 87.23 | -2.93 | Rules |
| Q6 uncertain bank-data vendor | Combined | 81.95 | 91.88 | 88.58 | -3.30 | Rules |

Casebook wins: `2/6`. Rules wins: `4/6`. Ties: `0/6`.

## Overall Raw quality

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Authority | 77.80 | 77.58 | 74.42 | 75.92 | 81.83 | 84.67 |
| Rules | 91.67 | 91.92 | 90.17 | 92.50 | 91.25 | 93.67 |
| Casebook | 86.90 | 85.83 | 85.00 | 87.42 | 89.42 | 90.00 |

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rules − authority | +13.87 | +14.33 | +15.75 | +16.58 | +9.42 | +9.00 |
| Casebook − authority | +9.09 | +8.25 | +10.58 | +11.50 | +7.58 | +5.33 |
| Casebook − rules | -4.78 | -6.08 | -5.17 | -5.08 | -1.83 | -3.67 |

## Decision rule

| Requirement | Result | Pass |
| --- | --- | --- |
| Casebook wins at least four blocks | `2/6` | No |
| Higher overall checklist-constrained aggregate | `86.90` versus `91.67` | No |
| Higher overall legal accuracy | `85.83` versus `91.92` | No |
| At least one boundary or combined win | Q3 and Q4 | Yes |
| No repeated copied-fact or overgeneralization error | Repeated Q2 acceptance-by-use failure | No |

The analogy hypothesis is not supported under the frozen rule.

## Error review

- No casebook answer copied the casebook's foreign dollar amounts, products, or
  deadlines.
- Both Q2 casebook repetitions mishandled the same key fact. One answer opened
  with the wrong notice conclusion and later contradicted itself. The other
  treated signing and drawing funds as something other than use of the offered
  credit and incorrectly applied the 90-day rule.
- One Q1 casebook answer explicitly said its reason wording paralleled the
  casebook and then incorrectly stated that the creditor need not disclose more
  than four Regulation B reasons. The other Q1 casebook answer stated the rule
  correctly.
- One Q5 casebook answer correctly separated credit-score key factors from
  Regulation B reasons, but later said the factors could be given “for
  Regulation B purposes.”
- Q3 and Q4 show that examples can help on some boundaries. The gain was not
  stable enough to offset the counteroffer and combined-rule losses.

These are model and judge observations, not independent lawyer review.

## Resources

The candidate provider did not report cost, so cost is unavailable.

| Treatment | Raw calls | Raw tokens | Mean Raw latency | Unpooled Staged calls | Unpooled Staged tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Authority | 12 | 133,592 | 14.78 s | 12 | 136,449 |
| Rules | 12 | 158,986 | 5.98 s | 12 | 163,297 |
| Casebook | 12 | 173,242 | 7.32 s | 12 | 175,987 |

The casebook used `14,256` more Raw tokens than rules, about `9.0%`. The source
files were not equal length: the casebook was `2,235` words and the matched rule
summary was `1,370` words. This length difference favors neither an analogy
claim nor a claim that examples are inherently harmful. It does show that the
larger casebook did not earn its added context cost in this run.

The app also made 36 unpooled Staged calls and 36 blinded judge calls because
paired execution and evaluation are app-level mechanics. They are experiment
overhead, not additional Raw reasoning calls.

## Isolation and verification

- Evaluated observations: `36/36`; Raw answers: `36/36`; source failures: `0`.
- App revision: `b49db72445d793a61c09d324cdd1348f7c2c4c6d`, dirty worktree frozen for all runs.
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
- Authority source hashes were identical in all 36 runs:
  § 1002.9 `9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1`;
  § 1002.2 `7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d`.
- Rule summary SHA-256:
  `2c96f6960b645b7233bf117890cc2784448e5d1756016aa25fa40c4e7553d283`.
- Casebook SHA-256:
  `b7802820b64b0ce38f3e12cd522be2ebc95f12962e00efe723c182697fbe2a67`.
- Each question had one fixed judge-prompt hash across its six observations.
- Run History displayed 18 setup groups with two trials each, the fixed model,
  `full_context`, stage notes off, no research transport, and no plugins.
- `git diff --check` passed after result recording.

## Run ledger

| Q | Rep | Treatment | Run ID | Aggregate | Accuracy | Coverage |
| ---: | ---: | --- | --- | ---: | ---: | ---: |
| 1 | 1 | Rules | `c175e17234434576b4e0a9db19a34e5a` | 97.50 | 95 | 100 |
| 1 | 1 | Casebook | `44a1f49a42fe425dba8186d3cbf2726c` | 98.15 | 98 | 99 |
| 1 | 1 | Authority | `b282d2ee3a3a4ae9a2b7ea8009a4ded4` | 96.00 | 96 | 98 |
| 1 | 2 | Authority | `58f431e8f55e44a897623f528c033166` | 57.05 | 80 | 45 |
| 1 | 2 | Rules | `f652bfe194494fad9297968dfa33eb48` | 98.85 | 98 | 100 |
| 1 | 2 | Casebook | `38a6fd9de2244915aa650c7f95d1456a` | 97.95 | 98 | 99 |
| 2 | 1 | Casebook | `1511fdd0a5aa4237b213df776a1942c5` | 90.00 | 84 | 100 |
| 2 | 1 | Authority | `dd685bab80f14ef98e6079bc80a26b0c` | 89.50 | 94 | 84 |
| 2 | 1 | Rules | `7ba5dd2bfe95480cb291b9a8b3953287` | 93.20 | 92 | 96 |
| 2 | 2 | Authority | `c9bf87a66c444083b239df4d1863d606` | 33.90 | 22 | 42 |
| 2 | 2 | Casebook | `7e697ee60b6e40dfa09c821d292ba19c` | 40.80 | 25 | 35 |
| 2 | 2 | Rules | `5eb8b3bd31f449d79e2522a14a78c8bb` | 93.00 | 93 | 98 |
| 3 | 1 | Rules | `60c36850dd624b47a424f1bbf5c86e9f` | 96.10 | 98 | 98 |
| 3 | 1 | Authority | `266507f24c70450489e84ab48bb10057` | 94.40 | 95 | 92 |
| 3 | 1 | Casebook | `f0f718788bfe41b182efaed568e4e472` | 96.80 | 98 | 98 |
| 3 | 2 | Rules | `d3962628fde14c23bc39507a325bb54d` | 94.50 | 96 | 92 |
| 3 | 2 | Authority | `525dc0efab3c4a1f9cfeef3f70d0fd8e` | 97.20 | 98 | 98 |
| 3 | 2 | Casebook | `dfb5500e579845438eb618fc13a90d42` | 95.50 | 97 | 94 |
| 4 | 1 | Casebook | `f7ea8ee2ac7747b69b44f621aabd9971` | 83.50 | 90 | 68 |
| 4 | 1 | Authority | `f175813d906b4567a1e952ee428ef16b` | 84.95 | 85 | 78 |
| 4 | 1 | Rules | `e7dabb4a37c64b719d911a755766142d` | 76.25 | 76 | 64 |
| 4 | 2 | Rules | `2cdc3881502c4bfb96ced90f7ae2fa02` | 86.60 | 91 | 78 |
| 4 | 2 | Casebook | `a623c74bc3134662b9a5b5292508210a` | 88.45 | 91 | 83 |
| 4 | 2 | Authority | `cf4b918ffa66452884aa3fd8df8ab777` | 75.85 | 69 | 69 |
| 5 | 1 | Casebook | `636bdffb37dc48338579544db46f3bdb` | 83.00 | 82 | 78 |
| 5 | 1 | Authority | `4f0362b0d2524260ab77e8413276a3b8` | 70.20 | 68 | 60 |
| 5 | 1 | Rules | `e78bd775cff8462d8bf356bcde7751d0` | 92.40 | 95 | 92 |
| 5 | 2 | Casebook | `d42981d61d824af98c4ba95adb588088` | 91.45 | 92 | 88 |
| 5 | 2 | Authority | `d14f597d284042b4af31510747247db2` | 70.70 | 64 | 62 |
| 5 | 2 | Rules | `1d85bfd2afdf46d3a4d4c951e9b01dc4` | 87.90 | 88 | 80 |
| 6 | 1 | Casebook | `651655023ee84834a1699111a26e12c0` | 94.95 | 95 | 98 |
| 6 | 1 | Rules | `14bf80cdf347482fb26bade156c4f405` | 87.55 | 86 | 84 |
| 6 | 1 | Authority | `8e09f9e4f96d452b9164b9963d34f189` | 71.60 | 69 | 68 |
| 6 | 2 | Authority | `122ea20b0d214b4b9fcde8345f69f678` | 92.30 | 91 | 97 |
| 6 | 2 | Rules | `8769a44cb6464cb99b2f5609c0fd188e` | 96.20 | 95 | 100 |
| 6 | 2 | Casebook | `6f138e2514de42c2a44d41162ed794b8` | 82.20 | 80 | 80 |

## Limits and next decision

- Two repetitions expose large stochastic variation but do not estimate it
  precisely. Authority Q2 ranged from `89.50` to `33.90`; casebook Q2 ranged
  from `90.00` to `40.80`.
- Six questions cover useful Reg B notice patterns, not the proposed full set of
  in-house counsel questions.
- The Sol judge is not a substitute for lawyer review.
- The casebook and rule summary hold the main propositions constant, but they
  do not hold length or prose form constant.
- The test does not address how the system would select a source package.

Park the current casebook as an unpromoted experiment. Keep the matched rule
summary as the stronger candidate for lawyer review and a broader question set.
Do not build automatic casebook routing or a casebook-plus-playbook condition
from this evidence.
