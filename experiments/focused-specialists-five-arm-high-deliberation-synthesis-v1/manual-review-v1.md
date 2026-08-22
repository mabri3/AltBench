# Higher-Deliberation Five-Arm Manual Review, Version 1

Status: complete

## Scope

The review covered all `48` specialist memos, all `60` final answers, all
`72` within-run judgments, all `60` direct new-versus-prior judgments, the
private issue checks, and the error guards for all four matters.

## Result

Higher deliberation did not produce a large clean effort gain. It did make the
focused-rules condition more reliable across the three tested configurations.

The direct new-versus-prior results were:

| Configuration | Prior | New | Change | Direction |
|---|---:|---:|---:|---:|
| Luna medium to x-high | 93.112 | 93.295 | +0.183 | 11 wins / 9 losses |
| Gemini 3.7 medium to 3.6 high | 90.302 | 91.433 | +1.131 | 14 wins / 6 losses |
| NeuralWatt DeepSeek default to official DeepSeek max | 89.980 | 92.703 | +2.723 | 16 wins / 4 losses |

Only Luna isolates effort. Its aggregate score was effectively flat. Coverage
rose `2.150`, but accuracy fell `1.250`, support fell `0.800`, and
communication fell `0.600`. This rejects the idea that a larger effort setting
alone would drastically improve this already strong Luna result on these
matters.

Gemini and DeepSeek improved as complete configurations. Those results are not
clean effort effects because the Gemini model version changed and the
DeepSeek provider path changed.

## What changed in the five arms

Across the three high-deliberation configurations, the within-run effects were:

| Contrast | Mean effect | Direction |
|---|---:|---:|
| S1-S0 | +2.221 | 10 wins / 2 losses |
| S2-S1 | -1.683 | 6 wins / 6 losses |
| P-S1 | -0.958 | 6 wins / 6 losses |
| C-S1 | -1.171 | 4 wins / 8 losses |
| S2-S0 | +1.025 | 7 wins / 5 losses |
| P-C | +0.800 | 7 wins / 5 losses |

The earlier lower-setting `S1-S0` result was `+0.588`, with `7` wins and `5`
losses. At the new settings, the focused rules decision associate became the
clear leading arm. It gained `+2.388` for Luna, `+2.800` for Gemini, and
`+1.475` for DeepSeek.

This does not yet prove that the rules memo itself caused the gain. `S1` uses
one more candidate-model call than `S0`. A matched-budget two-pass control is
still required.

## Why the other specialists did not win

### Independent challenge associate

The second associate was not a safe addition. DeepSeek's JR-02 challenge memo
invented a requirement to proceed without the collateral if the spouse refused
the control agreement. The final `S2` answer used that advice. The resulting
`S2-S1` loss was `11.950` points for that matter. More deliberation made the
unsupported correction more confident; the auditor did not reliably reject
it.

### Playbook associate

The playbook condition improved only `0.400` against its prior answers and
still lost `0.958` against `S1` across the new configurations. DeepSeek was the
only lane with a positive `P-S1` mean (`+0.225`, with three wins and one large
loss). That effect is too small and fragile to justify another source and
specialist.

### Casebook associate

The casebook condition improved `2.263` against its own prior answers, but it
still lost `1.171` against `S1` and lost `8/12` direct within-run comparisons.
Higher deliberation helped the casebook path produce better answers than
before. It did not make the casebook path better than the focused-rules path.

Gemini's JR-04 casebook memo was semantically empty: it only stated that a work
note had been prepared. The final `C` answer was still legally useful because
the final auditor had the authority, rules, and draft. This is evidence that
the auditor can recover despite a failed memo; it is not evidence that the
casebook memo helped.

## Repeated legal and drafting errors

1. Many answers described `15 U.S.C. § 1681e(a)` as a direct lender duty. The
   section principally imposes reasonable-procedure duties on the consumer
   reporting agency, including obtaining certifications from prospective
   users. The user's own procurement restriction is in § 1681b(f).
2. Several JR-04 answers made written instructions mandatory for every future
   guarantor report. Written instructions are one possible route, not the only
   possible route. A later affirmative guarantor role or other transaction
   facts require a fresh purpose analysis.
3. Several JR-02 answers reopened integrated-instrument, perfection,
   limited-guaranty, and state-law branches despite the fixed fact that the
   control agreement is required and sufficient.
4. Several JR-03 answers omitted preservation of the applicable application,
   script, or workflow version before decisioning. Some added consumer-report,
   contract, investor, or E-SIGN branches that were not needed to answer the
   fixed Regulation B question.
5. Higher deliberation often improved coverage by adding nearby branches. It
   also reduced precision when those branches were unsupported or unnecessary.

## DeepSeek max integrity

The official DeepSeek lane sent `reasoning_effort: max` with thinking enabled.
All `36` active candidate calls returned usable output. The provider reported
reasoning tokens for all `36` calls: `70,967` total, `1,971` mean, and `8,455`
maximum. This confirms that the max setting was active rather than a false
label.

Four DeepSeek final responses did not satisfy the requested top-level JSON
schema, but each contained usable answer text and was preserved and judged.
DeepSeek also produced two final-answer word-limit violations. Across all
lanes, there were two memo word-limit violations and no degenerate final
answers.

The earlier OpenCode Go DeepSeek attempt failed with a provider-region `403`.
That failed lane remains preserved and is not counted in the active results.

## Confidence

- High confidence: Luna x-high did not cause a drastic overall improvement on
  these four frozen matters.
- Medium-high confidence: at the higher configurations, one focused rules
  associate improves the final audit for this question family.
- High confidence: adding a second challenge associate is not safe by default
  under the tested prompt because it can introduce a large unsupported change.
- Medium confidence: playbook and casebook specialists do not improve on the
  focused-rules associate for this family. The sample has only four matters.
- Medium confidence: the new Gemini and DeepSeek configurations are better
  than their earlier configurations. Confidence that effort alone caused the
  gains is low because both comparisons are confounded.

## Decision

Keep `S1` as the leading experimental arm. Do not promote `S2`, `P`, or `C`.
Do not change the application from this result.

The next product-relevant experiment is `S1` versus a matched-budget generic
two-pass control on new answerable-now matters. That test will show whether the
gain comes from the focused rules memo or merely from one additional model
pass.
