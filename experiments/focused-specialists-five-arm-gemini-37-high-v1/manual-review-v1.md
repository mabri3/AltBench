# Gemini 3.7 Flash High Manual Review, Version 1

Status: complete

## Review scope

Read all `16` specialist memos and all `20` final answers. Reviewed the
automated findings for the `24` within-run pairs, `20` direct pairs against
Gemini 3.7 Flash Medium, and `20` direct pairs against the preserved mistaken
Gemini 3.6 Flash High run.

## Main finding

Gemini 3.7 Flash High reached the correct bottom-line result in every final
answer. One focused rules associate was the strongest dependable treatment:
`S1-S0 +2.175`, positive in all four matters. The gain came mainly from legal
accuracy (`+4.250`) and source support (`+5.500`), not coverage (`0.000`) or
usefulness (`-0.500`).

This result is directionally sound. S1 often removed an irrelevant branch
from S0 and stated the controlling rule more narrowly. The clearest examples
were removal of unnecessary FCRA discussion from JR-02 and JR-03. The rules
memo did not find additional material issues; it helped the final auditor
select and state the right issues.

## Treatment findings

- `S2-S1 +1.025` was positive in three matters and negative in one. The
  challenge memo was usually accurate, but it mostly repeated the decision
  memo. The result does not justify a third call because the gain is small and
  did not improve coverage.
- `P-S1 -0.462` split two wins and two losses. The playbook helped JR-01 but
  caused broader or more rigid product rules in other matters. It did not
  provide a repeatable gain.
- `C-S1 +1.800` split two wins and two losses. Almost all of the mean came from
  JR-04 (`+7.450`). The casebook memo correctly emphasized the no-permissible-
  purpose example there. It did not transfer consistently across the other
  three matters, so the large average is matter-sensitive.

## Repeated legal and communication issues

1. Several answers describe `15 U.S.C. § 1681e(a)` as a direct lender duty.
   The section states the consumer reporting agency's reasonable-procedure and
   user-certification framework. The lender's obtaining-and-use restriction is
   stated directly in `§ 1681b(f)`. This imprecision affected JR-01 and JR-04.
2. Several JR-04 answers say a future guarantor report always requires written
   authorization. Written instructions are one permissible-purpose path, but
   the answer should require a fresh role-and-purpose analysis rather than make
   written instructions the only possible route.
3. JR-02 answers often added a pledge agreement, other security instruments,
   perfection review, or further governing-law confirmation even though the
   fixed facts say the control agreement is necessary and sufficient. The core
   answer remained correct.
4. JR-03 answers often called for permanent or tamper-evident retention and
   state-law or contract review without source support. They also tended to
   omit the application or workflow version from the retained record.
5. JR-01 P changed the fixed fact that the spouse agreed to be evaluated into
   an agreement to guarantee. Other JR-01 answers treated the supplied written
   instructions as an unresolved assumption. These did not change the result,
   but they show that more effort does not prevent fact drift.
6. JR-04 S2 incorrectly said an adverse-action notice was not "permitted."
   The safe statement is that no notice duty arose on the fixed facts.

## Integrity

- All `36` candidate calls and `64` judgments returned usable output.
- No provider, connection, schema-validation, or judge failure occurred.
- No retry was needed.
- One decision memo had `251` words against the `250`-word cap.
- One P final had `511` words against the `500`-word cap.
- Two schema-valid JR-02 memos preserved a JSON wrapper in `memo.md`; the final
  auditor still used the memo content and did not expose the wrapper.

## Corrected interpretation

The clean effort comparison is Gemini 3.7 Flash High minus Gemini 3.7 Flash
Medium: `+0.905`, with `12` wins, one tie, and seven losses across the twenty
direct pairs. The gain is positive but not drastic. It is concentrated in S2
and C; S0 was negative and S1 was nearly flat in direct same-arm comparison.

Gemini 3.7 Flash High minus the mistaken Gemini 3.6 Flash High run was
`-0.263`, with six wins, one tie, and thirteen losses. This is a model-version
comparison, not an effort comparison. The two high models were effectively
similar overall, with different arm behavior.

Replacing the mistaken Gemini lane in the three-model higher-deliberation
synthesis changes pooled `S1-S0` from `+2.221` to `+2.013`. The focused rules
associate remains the leading arm. Corrected pooled results are `S2-S1
-1.242`, `P-S1 -0.671`, and `C-S1 -0.029`. The corrected result therefore
strengthens the S1 direction but does not justify S2, P, or C as defaults.

## Decision

Preserve S1 as the leading experimental arm. Do not change the application.
The next clean test remains S1 against a matched-budget generic second pass on
new answerable-now matters. Add a narrow prompt warning against turning safe
controls into universal legal rules only as a separately measured prompt
ablation.
