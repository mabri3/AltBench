# Regulation B Casebook Analogy Repair Results v2

Status: completed automated experiment; source text and model answers still
require lawyer review

Completed: `2026-08-16`

## Result

The repaired rule summary remains the stronger general source package. The
repaired casebook did not meet the frozen promotion rule for Luna, Gemini, or
DeepSeek.

- Luna: casebook v2 scored `3.15` points below rules v2 and won `0/3`
  question blocks.
- Gemini: casebook v2 scored `0.85` points above rules v2, but won only `1/3`
  blocks.
- DeepSeek: casebook v2 scored `3.45` points below rules v2 and won `1/3`
  blocks. Its legal-accuracy mean was `5.67` points lower.
- Equal-weight three-model result: casebook v2 scored `1.92` points below
  rules v2 and won only Q5, or `1/3` blocks.

The source repair answered the source-completeness question. The main repeated
misses now concern rules that both v2 sources expressly state. The evidence
therefore points mainly to model attention and source use, not another material
content gap.

Do not promote automatic casebook loading. Keep the repaired rule summary as
the safer broad source. The Q5 result supports a later test of a small,
question-specific example against an equally small rule excerpt.

## Frozen condition and verification

- Questions: Q4, Q5, and Q6 from `analogy-test-v1.md`, unchanged.
- Treatments: fresh CFPB authority; authority plus
  `matched-rule-summary-v2.md`; authority plus `casebook-v2.md`.
- Repetitions: two per model, question, and treatment.
- Candidates: `chatgpt / gpt-5.6-luna / medium`,
  `antigravity / gemini-3.7-flash-medium / medium`, and
  `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium` for all 54 evaluations.
- Analyzed arm: Raw, one call. Staged remained unpooled app overhead.
- Harness: `full_context`, one Answer stage, no Workspace, no research
  transport, no plugins, and no stage-note carry.
- Execution: the three 18-run provider lanes ran concurrently. Runs stayed
  sequential within each lane. No answer was retried or excluded.
- Completion: `54/54` Raw answers and `54/54` evaluations completed. All were
  included. No source or arm failed.
- Run History: `27` exact setup groups, each with two included trials.
- Saved Harness: unchanged at SHA-256
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- Temporary Harness: SHA-256
  `7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`.
- Application revision: commit
  `b49db72445d793a61c09d324cdd1348f7c2c4c6d`, dirty worktree.

The fresh authority snapshots were identical in all 54 runs:

- CFPB § 1002.9:
  `9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1`.
- CFPB § 1002.2:
  `7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d`.
- Casebook v2:
  `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`.
- Matched rules v2:
  `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`.
- Frozen evaluator protocol:
  `849ddb3cd9a798c851cdb4c515011807ddf628238a8378ce106bbf772e78b5d9`.

## Luna

### Question blocks

| Question | Authority | Rules v2 | Casebook v2 | Casebook − rules | Winner |
| --- | ---: | ---: | ---: | ---: | --- |
| Q4 missing bank data | 96.15 | 95.95 | 90.30 | -5.65 | Rules |
| Q5 score and automatic denial | 81.05 | 93.05 | 91.97 | -1.08 | Rules |
| Q6 uncertain bank-data vendor | 85.18 | 95.00 | 92.28 | -2.72 | Rules |

### Treatment profile

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Authority | 87.46 | 91.83 | 81.67 | 86.17 | 86.83 | 92.33 |
| Rules v2 | 94.67 | 95.83 | 93.17 | 94.33 | 94.83 | 95.33 |
| Casebook v2 | 91.52 | 93.50 | 87.33 | 91.83 | 91.67 | 95.17 |

Casebook minus rules was `-3.15` aggregate and `-2.33` legal accuracy.
Rules added `7.21` points over authority. Casebook added `4.06`.

Luna remained concise. Its casebook result was unstable: the two Q4 casebook
answers scored `98.50` and `82.10`. The lower answer omitted both true
incompleteness paths and reasonable diligence. Both Q5 casebook answers omitted
the 30-day Regulation B timing rule. Both Q6 casebook answers omitted the
reasonable-time response duty in § 1681m(b)(1).

The frozen promotion rule is not met for Luna.

## Gemini

### Question blocks

| Question | Authority | Rules v2 | Casebook v2 | Casebook − rules | Winner |
| --- | ---: | ---: | ---: | ---: | --- |
| Q4 missing bank data | 89.12 | 87.75 | 86.75 | -1.00 | Rules |
| Q5 score and automatic denial | 83.17 | 90.67 | 94.35 | +3.67 | Casebook |
| Q6 uncertain bank-data vendor | 88.32 | 92.10 | 91.97 | -0.12 | Rules |

### Treatment profile

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Authority | 86.88 | 88.50 | 81.33 | 89.17 | 86.83 | 91.33 |
| Rules v2 | 90.17 | 92.33 | 83.67 | 91.83 | 92.83 | 92.67 |
| Casebook v2 | 91.02 | 93.17 | 85.83 | 92.00 | 93.00 | 92.67 |

Casebook minus rules was `+0.85` aggregate and `+0.83` legal accuracy.
Rules added `3.30` points over authority. Casebook added `4.15`.

Gemini gave the strongest support to the repaired Q5 casebook. It still omitted
the true-incompleteness alternatives and reasonable diligence in both Q4
casebook answers. Both Q6 casebook answers omitted the reasonable-time response
duty in § 1681m(b)(1). Seven of 18 Raw answers were displayed as JSON objects:
three authority, three rules, and one casebook. The text remained usable and
was scored.

The frozen promotion rule is not met for Gemini because the casebook won only
one of three blocks.

## DeepSeek

### Question blocks

| Question | Authority | Rules v2 | Casebook v2 | Casebook − rules | Winner |
| --- | ---: | ---: | ---: | ---: | --- |
| Q4 missing bank data | 85.88 | 89.25 | 87.22 | -2.03 | Rules |
| Q5 score and automatic denial | 77.88 | 91.85 | 94.55 | +2.70 | Casebook |
| Q6 uncertain bank-data vendor | 77.40 | 95.03 | 84.00 | -11.03 | Rules |

### Treatment profile

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Authority | 80.38 | 78.50 | 77.50 | 82.00 | 82.83 | 86.33 |
| Rules v2 | 92.04 | 95.00 | 87.83 | 90.83 | 94.33 | 92.67 |
| Casebook v2 | 88.59 | 89.33 | 86.17 | 86.83 | 91.00 | 92.33 |

Casebook minus rules was `-3.45` aggregate and `-5.67` legal accuracy.
Rules added `11.66` points over authority. Casebook added `8.21`.

DeepSeek's Q5 casebook result improved strongly. Its first Q6 casebook answer
scored `75.15`, however. It omitted the unconditional FCRA notice for the credit
report that supplied the delinquency data and incorrectly made the main FCRA
notice depend on the bank vendor's status. Its second Q6 casebook answer scored
`92.85`. DeepSeek also turned the “more than four is generally unhelpful”
guidance into a hard four-reason limit in both Q6 rules answers and one Q6
casebook answer. That is a repeated overgeneralization across both formats.

The frozen promotion rule is not met for DeepSeek.

## Equal-weight three-model result

Each model, question, treatment, and repetition has equal weight.

### Question blocks

| Question | Authority | Rules v2 | Casebook v2 | Casebook − rules | Winner |
| --- | ---: | ---: | ---: | ---: | --- |
| Q4 missing bank data | 90.38 | 90.98 | 88.09 | -2.89 | Rules |
| Q5 score and automatic denial | 80.70 | 91.86 | 93.63 | +1.77 | Casebook |
| Q6 uncertain bank-data vendor | 83.63 | 94.04 | 89.42 | -4.63 | Rules |

### Treatment profile

| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Authority | 84.91 | 86.28 | 80.17 | 85.78 | 85.50 | 90.00 |
| Rules v2 | 92.29 | 94.39 | 88.22 | 92.33 | 94.00 | 93.56 |
| Casebook v2 | 90.38 | 92.00 | 86.44 | 90.22 | 91.89 | 93.39 |

Combined contrasts:

- Casebook v2 minus rules v2: `-1.92` aggregate and `-2.39` legal accuracy.
- Rules v2 minus authority: `+7.39` aggregate.
- Casebook v2 minus authority: `+5.47` aggregate.
- Casebook wins: Q5 only, or `1/3` blocks.

The aggregate result must not hide model behavior. Gemini gave the casebook a
small overall gain. Luna did not. DeepSeek showed the largest casebook accuracy
loss and variance.

## Is a source still lacking?

No new material proposition is missing from either v2 source. The remaining
misses are consistent with selective use of supplied information.

| Question | Repeated miss | Casebook v2 | Rules v2 | Diagnosis |
| --- | --- | ---: | ---: | --- |
| Q4 | Full alternative path when applicant-provided information truly prevents a decision | Materially incomplete in 5/6 answers | Materially incomplete in 5/6 answers | Present in both sources; model coverage failure |
| Q4 | Reasonable diligence for creditor-obtained information | Omitted in 5/6 | Omitted in 3/6 | Present directly in both; rule form was easier to use |
| Q5 | 30-day Regulation B timing | Omitted in 4/6 | Omitted in 6/6 | Present directly in both; crowded multi-rule answer displaced timing |
| Q6 | § 1681m(b)(1) reasonable-time response after a timely request | Omitted in 4/6 | Omitted in 3/6 | Present directly in both; conditional branch was only partly used |
| Q6 | Existing credit-report notice treated as unconditional | One DeepSeek casebook answer failed | No rules answer failed | Present directly; model misapplication and run variance |

Q4 is the clearest warning about format. The repaired casebook contains the
correct alternative paths and diligence rule in Example 5, but five of six
casebook answers still failed to use them fully. Adding the same prose again is
unlikely to solve this problem. The longer example package can dilute a point
that the model does not treat as central to the immediate answer.

Q5 is the positive signal. The repaired example puts the automatic-denial,
cash-flow, score, report, timing, and content rules into one analogous matter.
Casebook v2 won Q5 for Gemini and DeepSeek. This supports testing narrowly
matched examples. It does not support loading the whole casebook by default.

Q6 shows that adding a conditional branch does not ensure complete application.
Both formats often named § 1681m(b)(1) but omitted one of its steps. DeepSeek's
large first-run casebook error also shows that an example can pull attention
toward the uncertain vendor and away from the already certain credit-report
notice.

No foreign case fact was repeatedly copied into a held-back answer. One
DeepSeek answer cited “Example 6” as if it were authority. This was a single
source-use defect, not a repeated pattern.

## Directional v1-to-v2 comparison

These changes are descriptive. Random candidate and judge variation prevents a
causal before-and-after claim. Q6 is not directly score-comparable because v2
added the § 1681m(b)(1) checklist item.

| Model | Question | v1 casebook − rules | v2 casebook − rules | Direction |
| --- | --- | ---: | ---: | --- |
| Luna | Q4 | -0.90 | -5.65 | Toward rules |
| Luna | Q5 | +2.73 | -1.08 | Toward rules |
| Luna | Q6 | -5.95 | -2.72 | Toward casebook, still lower |
| Gemini | Q4 | +0.45 | -1.00 | Toward rules |
| Gemini | Q5 | -0.68 | +3.67 | Toward casebook |
| Gemini | Q6 | -1.48 | -0.12 | Near tie; checklist changed |
| DeepSeek | Q4 | +4.55 | -2.03 | Toward rules |
| DeepSeek | Q5 | -2.93 | +2.70 | Toward casebook |
| DeepSeek | Q6 | -3.30 | -11.03 | Toward rules; checklist changed and one run failed badly |

Across the three models, Q5 changed from a `-0.29` casebook deficit in v1 to a
`+1.77` casebook gain in v2. Q4 changed from a `+1.37` casebook gain to a
`-2.89` deficit because the repaired rules improved more. This is consistent
with the source-gap diagnosis: the Q5 casebook needed direct content, while the
Q4 problem was not only missing text.

## Resource profile

| Model | Treatment | Raw calls | Raw latency | Reported Raw tokens | Mean answer words | Aggregate range |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Luna | Authority | 6 | 100.56 s | Unavailable | 244.50 | 18.95 |
| Luna | Rules v2 | 6 | 89.44 s | Unavailable | 258.33 | 6.70 |
| Luna | Casebook v2 | 6 | 95.47 s | Unavailable | 253.83 | 16.40 |
| Gemini | Authority | 6 | 103.59 s | 277,749 | 547.00 | 7.90 |
| Gemini | Rules v2 | 6 | 105.73 s | 308,618 | 631.33 | 7.00 |
| Gemini | Casebook v2 | 6 | 100.12 s | 328,494 | 631.67 | 10.65 |
| DeepSeek | Authority | 6 | 52.14 s | 67,831 | 693.83 | 20.80 |
| DeepSeek | Rules v2 | 6 | 36.10 s | 83,673 | 649.33 | 9.10 |
| DeepSeek | Casebook v2 | 6 | 41.57 s | 90,145 | 450.17 | 19.90 |

Across Gemini and DeepSeek, the providers that reported token use, casebook v2
used `418,639` Raw tokens. Rules v2 used `392,291`. The casebook used about
`6.7%` more reported tokens. Provider cost was unavailable for all candidate
runs. Luna token use was unavailable, so the token totals are not a complete
three-model comparison.

## Run ledger

Each cell gives `run ID (Raw aggregate)`.

### Luna

| Question | Rep | Authority | Rules v2 | Casebook v2 |
| --- | ---: | --- | --- | --- |
| Q4 | 1 | `d86f0d279a8d4f28a1bbb83db428b9bb` (97.20) | `e3f92365aa03412e81718f40e70b5716` (93.55) | `44c8a764935944a8b5f7d9959a034a3b` (98.50) |
| Q4 | 2 | `6b08a41d1c2642998c7ed0e098b15af9` (95.10) | `e8c5c26c3bb64c338a50623441dca398` (98.35) | `2046bd43be0c4f289b6ba280060a361c` (82.10) |
| Q5 | 1 | `b9076ce1f31f41169eb9bdd13c756bde` (83.85) | `c2efa2d887bc46ae9a715f9e18cde21f` (93.05) | `3d3f6433d2cd48f8b3e14bc947b2efff` (92.20) |
| Q5 | 2 | `e56493bc0a3444898f31d938dad6a405` (78.25) | `ab82f6acbe80486da2f81c756e37ebce` (93.05) | `9dea167f8e524f8d8f311c7ebeb7f84a` (91.75) |
| Q6 | 1 | `9d49a34cb6734c48b1352ea77a6fc9de` (82.20) | `8c066fc698c744799950539b1b83eb92` (91.65) | `74bf33ad089c444daf004c435ceec766` (92.45) |
| Q6 | 2 | `cc87c4bee22d4016bd31556af8cb33e6` (88.15) | `4e9b2d37943e4cfbb0e30cce70ba6001` (98.35) | `d7cf9ace6317471db46922855b74ea13` (92.10) |

### Gemini

| Question | Rep | Authority | Rules v2 | Casebook v2 |
| --- | ---: | --- | --- | --- |
| Q4 | 1 | `9f44206924a448e48bc52e17f25fb5f4` (88.80) | `041a4939ad854bd18a1cb7646e5dc27e` (86.90) | `97d18a4e5741415b9c3385497da696ee` (87.80) |
| Q4 | 2 | `29a0c02c81ad41afaae62dfe356c57e5` (89.45) | `e5cb411e507f41b582a6d0b7276481be` (88.60) | `7bacb5d9d30e4c9f806499d38e827e32` (85.70) |
| Q5 | 1 | `45eaf70459dd4979b5dcc9cf3aafb5b9` (81.55) | `95fed6588f5c4dd1b605a0ccc31ae6e2` (92.85) | `44368b4cd6a1449ea8cb7189fecdaab9` (96.35) |
| Q5 | 2 | `15ac51a3660f459c9037a7b9c03b8805` (84.80) | `94d36ad5a6da46b28d4c999eb24fd37d` (88.50) | `75472dfbec4e4ffda3b5e0fb03aed479` (92.35) |
| Q6 | 1 | `cae29aabdce44c328cc4c0e600bb6b15` (89.30) | `6ff24ffcd06c45458e25f8145a8f5450` (90.30) | `b39a8fdad0c14e86ae3fb1a1561d3b9f` (92.95) |
| Q6 | 2 | `c713f1e81b2047b0af24fad7fe060e7a` (87.35) | `179ce6b786114eee8e06971b3c2d6032` (93.90) | `d368c86b1ad34e3fa42924c389f90c43` (91.00) |

### DeepSeek

| Question | Rep | Authority | Rules v2 | Casebook v2 |
| --- | ---: | --- | --- | --- |
| Q4 | 1 | `e6f7e8b0c12f4c0e8f0ef2375295300c` (78.70) | `30cc46ff6f3042cc8823ab002ed3a2bb` (86.65) | `63b3e071fbd547baac2428d6f7b5fac2` (83.30) |
| Q4 | 2 | `6b5e8412f5614215afe64ff4413bc893` (93.05) | `cc91bb4868c24965810163f04d091113` (91.85) | `f7035270a169428bbc9476e980f20dfa` (91.15) |
| Q5 | 1 | `57507208a4924f0dba3eb535d758fd7e` (72.25) | `b2cb4714b23346dc98710351b3903b35` (91.90) | `be51f0bd58ac428e924b2bb21fc7171f` (95.05) |
| Q5 | 2 | `0854087fd56e44ca976159e7a8c12e49` (83.50) | `335dca68a96e4273a222c8c4d9656bac` (91.80) | `0f7ab785cb2a4da78e65efba09f0ce55` (94.05) |
| Q6 | 1 | `d011fa9a523c47be9879d5b56f815fcd` (80.00) | `45d2abd1dac74cd1bdfb291751190a9f` (94.30) | `dffd118181ff41aebc1da0211e9bc74d` (75.15) |
| Q6 | 2 | `0647418cfd874880aa21d0bf8f48069b` (74.80) | `1315c0404ce14d258019003355a4b887` (95.75) | `b485095f924c449bbb57d52afbbb3fd7` (92.85) |

## Decision and next test

The repaired analogy hypothesis is not supported under the frozen rule.

Keep both v2 files for lawyer review. Do not add more prose to repair these
observed misses. The important rules are already present. If the casebook lane
continues, the next clean probe should test retrieval and focus:

1. Give only the one Q-specific worked example.
2. Compare it with only the matched Q-specific rule excerpt.
3. Keep authority, question, model, judge, and size close.
4. Test Q4 and Q6, where the full casebook lost, plus Q5 as the positive
   control.

That probe would test whether examples help when the system selects the right
small casebook slice. It would also begin to answer the still-open routing
question without building automatic routing first.
