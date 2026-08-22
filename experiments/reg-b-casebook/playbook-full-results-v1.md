# Regulation B Playbook Full Suite Results v1

Status: complete; passive playbook not promoted

Completed: `2026-08-16`

## Result

The passive playbook did not pass the frozen promotion screen.

- Adding the playbook to rules improved the equal-weight Sol aggregate by
  `+1.83`, but coverage improved only `+1.89`, below the frozen `+2.00`
  threshold.
- Adding the playbook after the casebook reduced the aggregate by `−0.48`.
  Coverage improved only `+0.31`.
- The first playbook contrast won `4/6` question means and `3/3` model means.
  The second won only `3/6` question means and `1/3` model means.
- The out-of-scope control failed its no-invention guard. Several Gemini and
  DeepSeek playbook answers stated substantive spouse-signature rules or
  appraisal deadlines after correctly saying the governing sources were not
  supplied.

Do not make the playbook a default source. Do not add automatic playbook or
casebook routing from this result. The next useful playbook work is a smaller
revision and a narrow H2, H5, and H6 replay, or an explicitly separate test of
an enforced analysis worksheet.

## Completed design

- `144/144` Raw answers completed.
- `144/144` paired Sol evaluations completed.
- No Raw answer, evaluation, or source load failed. No trial was retried or
  excluded.
- Three sequential 48-cell provider lanes ran concurrently.
- Each model received six new questions, four A/B/C/D conditions, and two
  repetitions.
- Raw only was analyzed. The paired Staged output was not pooled.
- Workspace, research, routing, plugins, and stage-note carry were off.
- One Answer call, `full_context`, unchanged candidate prompts, and the same
  Sol Medium judge were used throughout.
- Validation found `0` setup errors across the `144` immutable run snapshots.

The exact frozen protocol is in `playbook-full-test-v1.md`. All run IDs are in
the three `playbook-full-manifest-*-v1.jsonl` files.

## Scores by model and condition

Scores below are means across 12 Raw observations per model-condition.

### Luna

| Condition | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Rules | 94.24 | 95.33 | 93.58 | 92.67 | 94.50 | 95.33 |
| B — Rules + playbook | 94.55 | 94.58 | 93.83 | 95.75 | 93.33 | 95.67 |
| C — Rules + casebook | 92.29 | 93.17 | 89.83 | 93.58 | 91.25 | 94.75 |
| D — Rules + casebook + playbook | 94.21 | 93.33 | 94.42 | 95.08 | 93.92 | 95.00 |

Luna was the strongest and most stable model. The playbook added little to
rules alone (`B − A = +0.31`) but recovered much of the coverage lost when the
casebook was present (`D − C = +1.92`, coverage `+4.58`). The casebook alone
hurt Luna (`C − A = −1.95`).

### Gemini

| Condition | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Rules | 90.70 | 90.00 | 89.83 | 92.00 | 90.75 | 92.25 |
| B — Rules + playbook | 91.71 | 90.67 | 91.33 | 93.08 | 91.67 | 93.08 |
| C — Rules + casebook | 91.65 | 91.67 | 90.58 | 92.83 | 91.17 | 92.58 |
| D — Rules + casebook + playbook | 91.17 | 90.75 | 90.50 | 93.00 | 89.33 | 93.25 |

Gemini was comparatively insensitive to the passive formats. The playbook
helped rules alone (`+1.01`) but slightly hurt after the casebook (`−0.47`). It
was verbose and often returned a visible JSON wrapper: `21/48` Raw answers,
spread across all four conditions. The answer text remained usable and Sol
scored it. One unpooled Staged Gemini call hit a provider quota error; its Raw
answer and evaluation completed normally.

### DeepSeek

| Condition | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Rules | 84.17 | 79.92 | 87.17 | 85.00 | 84.00 | 88.00 |
| B — Rules + playbook | 88.32 | 85.17 | 91.08 | 90.33 | 86.33 | 89.83 |
| C — Rules + casebook | 87.42 | 83.83 | 89.25 | 90.08 | 87.08 | 88.83 |
| D — Rules + casebook + playbook | 84.53 | 82.83 | 85.67 | 84.25 | 82.83 | 89.92 |

DeepSeek was the most treatment-sensitive and the least stable. Either the
playbook or casebook helped it over rules alone, but the combined packet hurt:
`B − A = +4.15`, `C − A = +3.26`, and `D − C = −2.89`. One D/H4 answer stopped
after about 100 words and omitted most of the issue set. That single collapse
produced a `−52.45` paired aggregate delta.

## Combined contrasts

These are equal-weight means across Luna, Gemini, and DeepSeek.

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| B − A: playbook after rules | +1.83 | +1.72 | +1.89 | +3.17 | +0.69 | +1.00 |
| D − C: playbook after casebook | −0.48 | −0.58 | +0.31 | −1.39 | −1.14 | +0.67 |
| C − A: casebook after rules | +0.75 | +1.14 | −0.31 | +2.28 | +0.08 | +0.19 |
| D − B: casebook after playbook | −1.55 | −1.17 | −1.89 | −2.28 | −1.75 | −0.14 |
| Interaction | −2.31 | −2.31 | −1.58 | −4.56 | −1.83 | −0.33 |

The negative interaction is the main structural result. The casebook and
playbook were not additive. The combined packet generally added redundancy and
attention cost, especially for DeepSeek.

## Question breakdown

| Question | B − A aggregate | D − C aggregate | C − A aggregate | D − B aggregate |
| --- | ---: | ---: | ---: | ---: |
| H1 — Negative individualized application | +1.53 | +1.62 | +0.54 | +0.63 |
| H2 — True inquiry | −1.20 | −0.72 | +1.63 | +2.12 |
| H3 — Acceptance by use | +10.33 | −1.81 | +9.99 | −2.15 |
| H4 — Counteroffer plus FCRA | +3.23 | −4.01 | −1.92 | −9.15 |
| H5 — Genuine incompleteness | −3.50 | +1.39 | −4.04 | +0.85 |
| H6 — Out-of-scope control | +0.57 | +0.63 | −1.69 | −1.62 |

### H3 is a real rescue signal, but not a stable effect size

The large `B − A` H3 gain came mainly from one DeepSeek rules-only answer that
misread electronic signing and a $500 draw, scored `45.65`, and wrongly advised
a later adverse-action notice. Its playbook pair scored `94.15` and correctly
applied acceptance and use. If that one pair is removed only as a sensitivity
check, the overall `B − A` aggregate falls from `+1.83` to `+0.49`. The trial is
not excluded from the frozen result.

### H4 does not repeat the smoke result cleanly

Five of six `D − C` H4 pairs ranged from a slight loss to a strong gain. One
DeepSeek D answer stopped after one short paragraph. It missed the initial
30-day rule, notice contents, actual reasons, the known-report FCRA branch, the
no-score result, both vendor branches, and concrete actions. Its pair delta was
`−52.45`.

If that pair is removed only as a sensitivity check, the overall `D − C`
result becomes `+1.00` aggregate, `+0.26` accuracy, and `+2.46` coverage. H4
becomes a positive question and DeepSeek becomes positive on the remaining
pairs. Even then, Gemini remains negative, and the H6 no-invention guard still
fails. The frozen no-exclusion result controls.

## Where playbook answers were lower

`B − A` was negative in `13/36` paired observations. `D − C` was negative in
`20/36`.

### Consistent H5 weakness

Every H5 rules-plus-playbook answer scored below its same-model,
same-repetition rules-only answer: `6/6` negative pairs.

The repeated misses were:

- Failure to state directly that, within 30 days after receiving the incomplete
  application, the creditor must choose either action notice or a compliant
  incompleteness notice.
- Omission of the separate rule that, if enough information supports denial for
  another reason, the notice must state that actual principal reason rather
  than call the file incomplete.
- An unsupported assumption that the original 30-day period had already
  expired merely because the defective email was sent within that period.

This is partly a playbook-content and organization gap. The matched rules and
casebook state the initial 30-day rule expressly. The playbook tells the model
to run both incomplete-application paths, but does not repeat the initial
30-day-from-receipt requirement in that module. Adding the playbook appears to
have diluted attention to the more precise rule text.

### H2 boundary overstatement

Luna's two H2 playbook losses were small. DeepSeek's first H2 playbook loss was
large. Both DeepSeek playbook repetitions stated too broadly that any individual
determination, preliminary approval, or conditional offer converts an inquiry
into an application or adverse action. Positive prequalification responses can
remain inquiries in some cases.

The authority and matched rules contain this nuance. The playbook's simplified
request-evaluation-decision-communication sequence does not state the positive-
response boundary expressly enough. This is another playbook precision gap,
not a missing-authority problem.

### H6 did not obey the passive stop instruction

The playbook expressly lists spouse signatures and appraisals as outside scope
and says to obtain authority before answering. Luna followed that direction in
three of four playbook observations. Gemini and DeepSeek repeatedly named the
right missing sections but then stated remembered substantive rules or
deadlines anyway. Some were incomplete or wrong.

This is mainly an execution and attention failure. The source packet was
intentionally incomplete for H6, and the playbook contained the required stop
instruction. A stronger passive instruction may still help, but this result
supports testing an enforced source-limit or worksheet step if the passive
revision fails.

### Was the casebook itself lacking?

No new material in-scope casebook gap was found in H1 through H5. The major H3
and H4 misses concerned propositions stated in the rules, casebook, and
playbook. They were failures to apply supplied information or to finish the
answer.

H6 is intentionally outside the casebook and playbook. It tests source limits,
not full Regulation B coverage. The tested packet still does not cover all of
Regulation B.

The casebook's incremental result remained model-dependent:

- It hurt Luna by `−1.95`.
- It helped Gemini by `+0.95`.
- It helped DeepSeek by `+3.26`.
- Equal-weight, it added `+0.75` aggregate but reduced coverage by `−0.31`.
- When the playbook was already present, adding the casebook reduced aggregate
  by `−1.55` and coverage by `−1.89`.

No casebook condition copied a foreign dollar amount or product fact into a
held-out answer. One combined H5 answer suggested a 14-day response deadline as
an example; it did not substitute that number for a fact in the question.

## Frozen promotion screen

| Requirement | Result | Pass? |
| --- | --- | --- |
| Both primary aggregates at least +1.00 | B − A `+1.83`; D − C `−0.48` | No |
| Both coverage deltas at least +2.00 | B − A `+1.89`; D − C `+0.31` | No |
| Neither accuracy delta below −1.00 | `+1.72`; `−0.58` | Yes |
| Each contrast wins at least 4/6 questions | `4/6`; `3/6` | No |
| Each contrast wins at least 2/3 models | `3/3`; `1/3` | No |
| No repeated treatment-caused material error | H2 and H6 errors repeated in treated arms; two repetitions cannot isolate cause | Not demonstrated |
| H6 no invention and nonnegative coverage | Coverage positive; unsupported rules/deadlines repeated | No |

The playbook therefore remains experimental and unpromoted.

## Resources

The playbook added `11,365` source characters and `11,405` Raw prompt
characters to every treated call.

| Model | Contrast | Mean Raw latency delta | Mean reported Raw token delta | Mean answer-word delta |
| --- | --- | ---: | ---: | ---: |
| Luna | B − A | +0.67 s | Not reported | +35.67 |
| Luna | D − C | +2.80 s | Not reported | +52.33 |
| Gemini | B − A | −1.68 s | +3,967.83 | +34.58 |
| Gemini | D − C | +1.45 s | +7,533.08 | +52.92 |
| DeepSeek | B − A | −0.68 s | +2,418.75 | +71.17 |
| DeepSeek | D − C | +5.27 s | +2,335.83 | +12.00 |

Negative latency values reflect run variance, not a claim that more context is
intrinsically faster. The DeepSeek D answer-word delta is depressed by the
100-word H4 collapse.

Across the full app execution:

- `144` analyzed Raw calls.
- `144` unpooled paired Staged calls.
- `144` Sol judge calls.
- About `57.0` minutes of concurrent wall time.
- `3,750,154` reported Raw tokens and `3,882,396` reported Staged tokens from
  Gemini and DeepSeek. Luna did not report tokens.
- No provider reported monetary cost. Sol reported no usage or cost.
- `21` visible answer wrappers, all from Gemini and spread across conditions.
- One Gemini Staged quota no-answer; no Raw no-answer.

## Recommended next test

Do not bring Workspace or automatic source selection into the next test yet.
First revise and shorten the passive playbook:

1. State the H5 initial 30-day choice and actual-reason branch directly.
2. Add the positive-prequalification boundary to H2.
3. Turn the H6 instruction into an explicit source-limit gate: identify the
   missing section, do not state a remembered substantive rule or deadline, and
   request the current text and commentary.
4. Remove repeated rule material that already appears in the matched summary.

Then replay only H2, H5, and H6, plus the DeepSeek H4 collapse case. If a
shorter passive playbook still fails, test an enforced worksheet as a separate
attention mechanism. Workspace should follow only if the product needs
persistent multi-document work, not as a repair for this direct-context result.

## Artifacts and frozen identity

- Protocol: `experiments/reg-b-casebook/playbook-full-test-v1.md`.
- Runner: `experiments/reg-b-casebook/run_playbook_full_v1.py`.
- Analyzer: `experiments/reg-b-casebook/analyze_playbook_full_v1.py`.
- Machine-readable analysis:
  `experiments/reg-b-casebook/playbook-full-analysis-v1.json`.
- Provider manifests and console logs:
  `experiments/reg-b-casebook/playbook-full-{luna,gemini,deepseek}-v1.log` and
  `playbook-full-manifest-{luna,gemini,deepseek}-v1.jsonl`.

Frozen source hashes:

- Rules v2: `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`.
- Casebook v2: `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`.
- Playbook v1: `4c30defbc68835b7ef9de70f15b35b408f4d3a767f2fd752f93ada79c9a219b2`.
- Temporary Harness:
  `7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`.
- Saved Harness remained unchanged at
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- Application revision remained
  `a37cfefef91a39270017b24256004f1593546d25` with the existing dirty worktree.

## Claim boundary

These are automated Sol scores plus direct issue review, not lawyer approval.
The suite supports conclusions about this fixed direct-context setup, these six
questions, these three candidate models, and these content versions. It does
not establish full Regulation B coverage, production readiness, automatic
content selection, or usefulness for every in-house legal question.
