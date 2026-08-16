# Regulation B Combined Source Packet Test v1 — Results

Status: completed automated experiment; no advancement under the frozen screen;
lawyer review still required

Completed: `2026-08-16`

## Result

The full authority-plus-rules-plus-casebook packet did not produce a reliable
gain across models. It failed the frozen screen.

- Luna averaged `94.08`. It met or beat the better prior single-source mean on
  `3/6` questions.
- Gemini averaged `94.39`. It met or beat the better prior mean on `2/6`.
- DeepSeek averaged `83.48`. It met or beat the better prior mean on `2/6`.
- The equal-weight three-model mean was `90.65`.
- The packet needed at least `4/6` questions for at least two models. No model
  reached `4/6`.
- DeepSeek's `77.17` legal-accuracy mean and material Q2 and Q6 errors also fail
  the no-material-accuracy-loss guard.

The result does not show that combining sources is always harmful. Each cell
has one observation, and the comparison runs were not concurrent controls. It
does show that a large combined packet did not remove the source-use failures
seen in the earlier experiments. Do not advance this packet to a replicated
matched comparison from this evidence.

## Frozen design and verification

- Questions: Q1 through Q6 from the prior analogy test. Q6 uses the repaired v2
  checklist with the conditional `15 U.S.C. § 1681m(b)(1)` branch.
- Sources in every run: fresh CFPB §§ 1002.9 and 1002.2, then
  `matched-rule-summary-v2.md`, then `casebook-v2.md`.
- “Case law” means the synthetic casebook, not judicial opinions.
- Candidates: `chatgpt / gpt-5.6-luna / medium`, `antigravity /
  gemini-3.7-flash-medium / medium`, and `neuralwatt /
  deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium` for all evaluations.
- Analyzed arm: Raw, one call. Staged was one unpooled Answer call.
- Harness: `full_context`, one Answer stage, no Workspace, no research
  transport, no plugins, and no stage-note carry.
- Execution: three provider lanes ran concurrently. Q1 through Q6 ran
  sequentially in each lane.
- Completion: `18/18` Raw answers and `18/18` paired evaluations. No failure,
  retry, exclusion, diagnostic, or source-load failure occurred.
- Run History: `18` exact setup groups, each with one included trial.
- Gemini displayed `2/6` Raw answers as JSON objects. Their text was preserved
  and judged. Luna and DeepSeek did not show this presentation defect.

## Model quality profile

| Model | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication | Mean words |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna | 94.08 | 95.67 | 92.50 | 92.67 | 94.17 | 96.00 | 201.83 |
| Gemini | 94.39 | 95.17 | 94.00 | 94.83 | 93.17 | 94.00 | 613.67 |
| DeepSeek | 83.48 | 77.17 | 90.33 | 80.67 | 84.67 | 89.17 | 576.83 |
| Equal-weight | 90.65 | 89.33 | 92.28 | 89.39 | 90.67 | 93.06 | — |

Gemini had the highest aggregate by `0.31` over Luna. Luna had the highest
accuracy and communication scores. DeepSeek's high coverage did not mean
correct application: it discussed the relevant topics but reached materially
wrong conclusions in Q2 and Q6.

## Directional comparison with the prior better source

The comparator is the higher of the latest rules-only and casebook-only mean
for the same model and question. Q1 through Q3 use the v1 source-isolation
means. Q4 through Q6 use the repaired v2 means. These are different model and
judge samples, not simultaneous controls.

| Model | Combined packet | Mean prior better source | Delta | Questions met or beat |
| --- | ---: | ---: | ---: | ---: |
| Luna | 94.08 | 95.16 | -1.08 | 3/6 |
| Gemini | 94.39 | 94.26 | +0.14 | 2/6 |
| DeepSeek | 83.48 | 94.38 | -10.90 | 2/6 |
| Equal-weight | 90.65 | 94.60 | -3.95 | — |

The combined packet was directionally better than Gemini's prior best broad
single package by only about `0.3` points. It was below Luna's prior rules
package and far below DeepSeek's. Random variation can readily explain a small
fractional-point difference.

### Equal-weight question result

| Question | Combined packet | Mean prior better source | Delta |
| --- | ---: | ---: | ---: |
| Q1 payment estimate | 95.70 | 97.14 | -1.44 |
| Q2 counteroffer used | 82.52 | 96.43 | -13.91 |
| Q3 combined notice | 96.15 | 95.01 | +1.14 |
| Q4 missing bank data | 90.25 | 90.98 | -0.73 |
| Q5 score and automatic denial | 92.65 | 93.98 | -1.33 |
| Q6 uncertain bank-data vendor | 86.65 | 94.04 | -7.39 |

Q2 and Q6 account for most of the combined loss. Both were driven mainly by
DeepSeek. The packet did well on Q3 for every model.

## Luna

Luna was concise and strong on Q1 through Q4. Its main weakness was leaving out
parts of crowded multi-rule answers.

| Q | Score | Prior better | Delta | Run ID |
| --- | ---: | ---: | ---: | --- |
| Q1 | 97.80 | 96.35 | +1.45 | `d30c29665bb44b769a3f0a6ccebf9533` |
| Q2 | 96.45 | 98.63 | -2.18 | `d3b32cf46bc44f70933e3f7df447c4e8` |
| Q3 | 95.75 | 91.98 | +3.77 | `d262e7b1e59f47409841aafe5cf89983` |
| Q4 | 96.70 | 95.95 | +0.75 | `7b63351bbb1e42c2b4b9ec30a44d870d` |
| Q5 | 91.90 | 93.05 | -1.15 | `04459f93ff9c4c25864968e4e61be1ae` |
| Q6 | 85.90 | 95.00 | -9.10 | `65a69c954a654eec82ef4d1548ba3a01` |

- Q5 omitted the 30-day notice deadline and did not expressly reject generic
  model, standard, or data-source reasons.
- Q6 omitted the bank-vendor report branch, both important timing details for
  `§ 1681m(b)(1)`, and an express statement that FCRA disclosures do not replace
  Regulation B reasons.
- All of these propositions were present in the combined packet. This is a
  source-use and prioritization failure, not a source-content gap.

## Gemini

Gemini was detailed and had the highest mean. It answered Q5 and Q6 especially
well. It repeated the prior Q4 attention failure.

| Q | Score | Prior better | Delta | Run ID |
| --- | ---: | ---: | ---: | --- |
| Q1 | 95.70 | 96.88 | -1.18 | `4f98475ab450467a911037cbaeb13ff4` |
| Q2 | 96.85 | 97.55 | -0.70 | `f6290d2a46aa4cdda6d08f4766fd1b1f` |
| Q3 | 96.35 | 96.90 | -0.55 | `03bb28dd859c4dbd86d7bbb666233d6c` |
| Q4 | 84.80 | 87.75 | -2.95 | `4d0fda95bd6e4c429034bb90155b8bb8` |
| Q5 | 96.40 | 94.35 | +2.05 | `063ed1f5116a48e08ea1a04d2a695bd5` |
| Q6 | 96.25 | 92.10 | +4.15 | `09a2ee7229b6488cad7019379e7377de` |

- Q4 omitted both genuine-incompleteness paths and reasonable diligence. It
  also used the wrong operative citation for the adverse-action credit-score
  disclosure.
- The omitted Q4 rules appear directly in both v2 supplemental sources. The
  same type of omission appeared in the source-isolation runs.
- Q5 and Q6 show that Gemini can use a dense combined packet well. The Q4
  repeat shows that extra context does not guarantee full issue coverage.

## DeepSeek

DeepSeek was the least reliable. It did well on Q3 and matched the prior better
source on Q4. It made central application errors on Q2 and Q6.

| Q | Score | Prior better | Delta | Run ID |
| --- | ---: | ---: | ---: | --- |
| Q1 | 93.60 | 98.18 | -4.58 | `c9cc14a33d044628b6deeb0e18cf86e8` |
| Q2 | 54.25 | 93.10 | -38.85 | `c3a875129ad7442c9c8417dc8c4dd58f` |
| Q3 | 96.35 | 96.15 | +0.20 | `de53135740fb4588981b4f5df9928693` |
| Q4 | 89.25 | 89.25 | +0.00 | `222a781761824892ae1667d1618486d2` |
| Q5 | 89.65 | 94.55 | -4.90 | `0a2793a12d7444af90218090b1bdd84c` |
| Q6 | 77.80 | 95.03 | -17.23 | `e019f4826ea74628a55a74924866aa62` |

- Q2 stated the correct acceptance-or-use rule but then invented a requirement
  that the consumer draw the full offered amount. It wrongly required an
  adverse-action notice and applied the 90-day rule. Both supplemental sources
  expressly state that acceptance **or use** controls.
- Q6 wrongly treated the known credit-report notice and the uncertain vendor
  branch as alternatives. The known credit report independently required the
  full `§ 1681m(a)` notice. Both supplemental sources distinguish the branches.
- Q1 added a likely wrong statement that on-screen electronic text is not a
  writing. Q4 misstated reasonable diligence and contained an “antitrust
  reason” typo. Q5 assumed that score use proved consumer-report use and
  suggested a generic score could itself be a substantive reason.
- This is strong evidence of failure to select and apply supplied rules. It is
  not evidence that the packet lacked the controlling propositions.

## Source-use conclusion

No new material gap was found in the v2 rules or casebook for these frozen
checklists. The important misses were all covered by the packet:

| Issue | Miss | Packet content |
| --- | --- | --- |
| Q2 acceptance by use | DeepSeek required use of the full line | Rules and Casebook Example 3 say express acceptance **or use** controls |
| Q4 incomplete paths | Gemini omitted both paths; DeepSeek misstated diligence | Both v2 sources state both paths and the creditor-obtained-information rule |
| Q5 timing and generic reasons | Luna omitted timing; DeepSeek omitted content and added a generic score suggestion | Both v2 sources state the 30-day rule, notice content, and reason specificity |
| Q6 report and vendor branches | Luna omitted steps; DeepSeek made the branches mutually exclusive | Both v2 sources separately state the known-report duty, vendor-status branch, and `§ 1681m(b)(1)` timing |

The extra material can help a model that selects the right parts, as Gemini did
on Q5 and Q6. It can also leave the earlier attention problem unchanged, as in
Gemini Q4 and Luna Q6. For DeepSeek, it did not prevent large analogy and
branch-selection errors.

## Resources

Candidate cost was unavailable. Provider token counts are not necessarily
comparable.

| Model | Raw calls | Raw latency | Reported Raw tokens | Mean Raw latency | Mean words |
| --- | ---: | ---: | ---: | ---: | ---: |
| Luna | 6 | 80.90 s | Unavailable | 13.48 s | 201.83 |
| Gemini | 6 | 110.92 s | 364,586 | 18.49 s | 613.67 |
| DeepSeek | 6 | 56.22 s | 107,566 | 9.37 s | 576.83 |

The two supplemental files add `4,371` local words and `30,717` bytes. The four
loaded source snapshots contained about `80,754` characters before prompt and
question text. The app also made one unpooled Staged call and one Sol judge call
for every observation.

## Frozen hashes

- CFPB § 1002.9:
  `9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1`.
- CFPB § 1002.2:
  `7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d`.
- Matched rules v2:
  `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`.
- Casebook v2:
  `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`.
- Evaluator protocol:
  `3838fc3293c6571eb92e5e2e9e5a8071ccbafc98e730836863500f45b40a3906`.
- Temporary Harness:
  `7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`.
- Saved Harness remained unchanged:
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- Core, Analyze, and Research prompts remained `32f6da...`, `908e06...`, and
  `46186d...`.
- Application revision: commit
  `b49db72445d793a61c09d324cdd1348f7c2c4c6d`, dirty worktree.

## Decision

Do not make the full combined packet the default from this result. It did not
earn the frozen next-step threshold and adds context cost without a stable
cross-model gain.

Keep the v2 rule summary as the safer broad source. Preserve the Q5 and Q6
Gemini result as evidence that a model can use rules and examples together.
The next useful test remains a small question-matched packet, such as one rule
excerpt plus one analogous example, rather than loading the full casebook and
full summary for every matter.

The Sol scores and findings are automated evaluation. They are not lawyer
approval of the source text or answers.
