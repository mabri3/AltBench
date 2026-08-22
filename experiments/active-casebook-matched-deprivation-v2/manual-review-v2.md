# Active Casebook Matched-Deprivation Manual Review, Version 2

Status: complete

## Result

Equalizing the specialists' source access did not remove the negative casebook
result.

- `S2-S1p` was `-2.758` aggregate. It was negative in `9/12` cells and in
  every model.
- The predeclared sensitivity result, which excludes the three reused S2 cells
  with memo-boundary violations, was still negative at `-1.639` over nine
  cells.
- `S1p-S0` was `+2.429`. It was positive in `11/12` cells and in every model.
- The old `S2-S1` value was `-2.246`. The matched-deprivation result is not
  meaningfully closer to zero.

This supports a narrow conclusion: for these four near-transfer matters and
this audit workflow, a question-matched rule-summary memo was more useful than
the current casebook-only analogy memo. It does not prove that analogy is
generally harmful.

## Model Pattern

| Model | S2-S1p | S1p-S0 |
|---|---:|---:|
| Luna | -1.825 | +1.150 |
| Gemini | -1.712 | +3.225 |
| DeepSeek | -4.737 | +2.913 |

The direction replicated across all three models. DeepSeek was most harmed by
the casebook path. Its S2 answers added or retained the largest authority and
legal-accuracy problems.

## Matter Pattern

| Matter | S2-S1p |
|---|---:|
| JR-01, voluntary spouse guarantor | -0.983 |
| JR-02, collateral-only spouse signature | -5.350 |
| JR-03, authenticated joint intent | -2.367 |
| JR-04, non-party report purpose | -2.333 |

JR-02 was the clearest failure. The casebook path often expanded beyond the
fixed fact that the control agreement was sufficient. It added unnecessary
security documents, perfection issues, or broad FCRA conclusions. The rules
path usually stayed on the property-access versus personal-liability branch.

## Specialist Content

All twelve S1p memos identified the correct central result. They generally did
four useful things:

1. Fixed each person's legal role.
2. Selected one controlling branch.
3. Applied the fixed facts without importing a case example.
4. Named concrete records and product controls.

The memos were not flawless. Several compressed the allocation of duties under
`15 U.S.C. § 1681e(a)`. Some treated written instructions as the expected
future report route too categorically. These errors came from legal shorthand
in the rule-summary path, not from a failure to use the memo.

## Auditor Use

The auditors used the S1p memos. The final answers consistently repeated their
role classification, central result, and controls. The gain was therefore not
caused by a memo that the auditor ignored.

The S1p final sometimes added its own weak branch. Examples include:

- Luna JR-03 added an unnecessary FCRA discussion.
- Gemini JR-03 added broad closing-instrument advice.
- DeepSeek JR-01 added an overbroad future-notice statement.

These defects did not erase the overall S1p gain.

## Why the Casebook Path Lost

The current casebook memos usually found the correct analogy. The repeated
problem was what happened next. They raised open factual or legal differences,
and the source-grounded auditor often converted those differences into extra
legal branches. That caused three recurring losses:

- More unsupported or unnecessary law, especially FCRA, UCC, perfection,
  notice, electronic-signature, and state-law branches.
- Less focus on the fixed answerable-now question.
- Weaker coverage of the requested product controls because answer space was
  spent on those extra branches.

The largest automated losses match this reading: S2 was lower by `3.333` in
accuracy, `2.667` in coverage, and `3.167` in source support.

## Connection and Retry Record

Version 1 remains preserved as a failed infrastructure attempt. It had one
missing DeepSeek final and one Gemini final that ran without its intended memo.

Version 2 reran all twelve cells under a new experiment ID. During version 2,
the Gemini JR-02 final failed once because authentication timed out. The user
authorized a connection retry. The failed record remains in the append-only
manifest. Attempt 2 succeeded and is marked as a user-authorized retry. No
usable answer was replaced.

## Durable Interpretation

Confidence is high that unequal specialist source access does not explain the
old negative result in this four-matter experiment. Confidence is moderate
that the current casebook-only memo is worse than a matched rules-summary memo
for this narrow workflow. Confidence is low that casebooks are generally
unhelpful, because all four matters had close stored analogies and the tested
casebook handoff invited open-ended branch expansion.

Do not add the playbook. The next test should isolate whether iterative
revision adds value when the comparison receives the same model-call budget.
