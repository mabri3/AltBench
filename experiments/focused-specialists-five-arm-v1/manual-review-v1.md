# Focused Specialists Five-Arm Manual Review, Version 1

Status: complete

## Scope

The review covered all `48` specialist memos, all `60` final answers, the
private issue checks and error guards for all four matters, and the `72`
paired Sol judgments. The review also checked the preserved Gemini candidate
retry and the interrupted Gemini judge attempt and retry.

## Result

`S1`, the focused rules decision associate followed by the auditor, is the
best current arm. Its gain over audit only is small and model-dependent. It
does not replicate the prior `11/12` result.

- `S1-S0`: `+0.588`, with `7` wins and `5` losses. Luna gained `+2.362`.
  Gemini lost `0.438`, and DeepSeek lost `0.163`.
- `S2-S1`: `-0.125`. The challenge memo did not add a reliable benefit for
  its extra call.
- `P-S1`: `-0.825`. A playbook associate did not improve the focused rules
  associate.
- `C-S1`: `-1.712`. A casebook associate was worse overall and lost `8/12`
  cells.
- `P-C`: `+1.608`, with `8` wins, `1` tie, and `3` losses. The playbook
  associate was safer than the casebook associate in this test.

The descriptive condition averages were `S0 89.754`, `S1 91.129`,
`S2 90.506`, `P 90.998`, and `C 90.033`. These are not causal comparisons
because each condition appears in different paired judge contexts. The paired
deltas above control the conclusions.

## What the specialists did

### Focused rules decision associate

The rules memos usually selected the correct role, trigger, and legal branch.
They were most useful when they told the auditor which branches to exclude.
The Luna auditor used that focus well. Gemini and DeepSeek often added back
unneeded FCRA, notice, state-law, or contract branches, which reduced the
general effect.

### Independent challenge associate

Most challenge memos repeated the decision memo in negative form. They found
few new errors. The final answers sometimes gained accuracy or source support,
but often lost coverage or usefulness because the auditor shortened the answer
or added another qualification. This explains why `S2-S1` is near zero even
though `S2-S0` is positive.

### Playbook associate

The playbook memos were focused and generally correct. They did not add a
repeatable advantage over the rules memo. In JR-03, some final answers added
later contract-signature or FCRA discussion that the fixed question did not
need. The playbook did not copy facts into the answers.

### Casebook associate

The casebook memos usually chose a relevant example. No copied casebook fact
was found. The problem was branch expansion after the analogy handoff.

- Gemini JR-03 `C` added FCRA and final-instrument requirements and lost
  `10.100` against `S1`.
- DeepSeek JR-03's casebook memo introduced unsupported E-SIGN attribution
  analysis. Its final answer retained E-SIGN and notice branches.
- Casebook answers also added unnecessary future-role, state-law, or
  certification points in JR-01 and JR-04.
- JR-02 was the exception. `C-S1` gained `+2.017` there because the collateral
  analogy reinforced the useful distinction between property access and
  personal liability.

This pattern is consistent with the earlier casebook tests. The casebook is
not missing the central examples. It increases the chance that the writer
opens a nearby legal branch that the answer-now question does not require.

## Repeated legal and drafting errors

1. Several answers described `15 U.S.C. § 1681e(a)` as a direct lender duty.
   The section principally states the consumer reporting agency's duties,
   including obtaining the prospective user's certification. The user's own
   procurement restriction is in § 1681b(f).
2. Several JR-02 answers said no permissible purpose could ever exist for a
   collateral owner. The fixed facts only say that no report is proposed.
3. Several DeepSeek JR-02 answers invited a later “limited guaranty” even
   though the fixed facts state that the control agreement is sufficient.
4. Several JR-01 and JR-04 answers treated written instructions as necessary
   for every future guarantor report or announced notice duties without the
   facts needed for that analysis.
5. Some JR-03 answers omitted the application or process version from the
   recommended pre-decision record, or added later note and contract issues
   that did not answer the question.

These errors came mainly from the final writer. The short memos were usually
more disciplined than the resulting answers.

## Integrity and deviations

- All `48` memos, `60` final answers, and `72` paired judgments are present.
- There are no validation errors or degenerate outputs.
- One Gemini playbook memo was `252` words against a `250`-word limit.
- One Gemini `S1` answer was `532` words against a `500`-word limit.
- One Gemini JR-01 `P` candidate call returned a provider `429`. The failed
  record was preserved. One separately recorded retry succeeded, and no usable
  answer was replaced.
- One Gemini JR-03 `P-S1` judge subprocess made no progress for about seven
  minutes. The interrupted start remains in the trace. One separately recorded
  retry succeeded.

## Decision

Keep `S1` as the only specialist arm worth extending. Do not add `S2`, `P`, or
`C` to the product or default workflow from this evidence. The next test should
use new answerable-now questions and compare a focused rules specialist plus
audit against a matched-budget two-pass control. This will test whether the
small gain comes from the focused memo or only from another model pass.
