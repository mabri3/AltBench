# Active Casebook Probe, Version 1 — Manual Review

Status: complete

## Decision

Do not run the second repetition. The active casebook treatment did not beat
the equal-call rules treatment.

The main `S2-S1` effect was `-2.246` aggregate. It was negative in `9/12`
model-matter cells and negative for every model. Legal accuracy was `-2.667`,
coverage was `-2.083`, and usefulness was `-2.083`.

This result does not show that casebooks are useless. It shows that this
casebook-only analogy memo, followed by the current source-grounded auditor,
was less effective than a second rules view for these four questions.

## Review Scope and Integrity

- Read all `36` final answers and all `24` specialist memos.
- Checked the frozen issue lists and error guards through the paired judge
  findings and the final answers.
- Checked example copying, unsupported transfer, memo quality, auditor uptake,
  content gained or lost, word limits, and material judge errors.
- Found no copied casebook facts in a final answer.
- Found no candidate, judge, schema, or validation failure.
- One Luna rules memo was `260` words, or `10` words over its limit.
- One Gemini `JR-01` S2 answer was `514` words, or `14` words over its limit.
  Both outputs remain in the primary result under the frozen protocol.
- Found no material judge error that credibly changes the paired direction.

## Exact Result

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | +0.342 | +1.417 | -1.000 | -0.750 | +1.333 | +1.167 |
| S2-S0 | +0.100 | -0.167 | -0.083 | -0.583 | +1.750 | +0.250 |
| S2-S1 | -2.246 | -2.667 | -2.083 | -2.083 | -2.500 | -1.333 |

The descriptive 90% t interval for `S2-S1` was `-3.629` to `-0.862` over the
12 model-matter cells. This is a descriptive stability check, not a claim of
population-level statistical proof.

| Model | S2-S1 aggregate |
|---|---:|
| Luna | -2.300 |
| Gemini | -1.475 |
| DeepSeek | -2.962 |

| Matter | S2-S1 aggregate |
|---|---:|
| JR-01 | +0.967 |
| JR-02 | -3.833 |
| JR-03 | -3.733 |
| JR-04 | -2.383 |

Descriptive condition averages were S0 `89.681`, S1 `90.519`, and S2
`89.223`. These averages reuse an answer across separate paired judgments.
The paired deltas above are the primary evidence.

## What the Casebook Specialist Did

The casebook memos were generally competent. They identified useful analogies
and differences. They did not simply copy a stored example into the new facts.

- `JR-01`: The memos correctly used the voluntary proposed-guarantor examples.
  This was the only matter with a positive combined S2-S1 result.
- `JR-02`: The memos found the collateral-only signature example. All three
  also asked the auditor to recheck UCC control, perfection, or filing issues,
  although the fixed facts already established that the control agreement was
  sufficient.
- `JR-03`: The memos found the contemporaneous joint-intent examples. Luna and
  DeepSeek also invited E-SIGN or channel-equivalence analysis beyond the
  loaded question and authority.
- `JR-04`: The memos correctly distinguished a mere contact from a proposed
  guarantor. Some memos framed future written authorization too strongly or
  invited broad state-law and business-need checks.

The casebook was not missing the central analogy for any of the four matters.
Its weakness was lower legal precision. A casebook-only specialist can say
what looks similar, but it cannot close a legal branch from the official
authority that it does not receive.

## How the Auditor Used the Memo

The auditor usually used the casebook memo. The problem was not simple neglect.
The problem was overuse of unresolved suggestions.

The S2 auditor often treated an open item in the analogy map as a reason to add
another legal branch. It then filled the gap from general model knowledge. This
produced extra UCC, perfection, e-signature, state-law, and FCRA discussion.
Those additions sometimes displaced the fixed controls or introduced an
unsupported statement.

The rules memo was more useful because it stated the controlling branch,
limits, negative comparisons, and product controls in the same terms as the
official sources. It gave the auditor fewer gaps to invent around.

## Material Gains and Losses

### JR-01

S2 was positive for Luna and DeepSeek. The role-based analogies helped separate
the company, required owner, and voluntarily selected spouse. Gemini was
slightly negative. This is a real but matter-specific positive signal.

### JR-02

S2 lost for all three models. The answers reached the correct core result, but
they added unnecessary FCRA and perfection analysis. They were also less
complete about why a required collateral signature cannot establish joint
intent and about the controls that block note or guaranty routing.

### JR-03

S2 lost for all three models. The answers reached the correct no-e-signature
result. They added more peripheral FCRA, E-SIGN, contract, or closing analysis,
and they were less complete about workflow-version retention and negative
comparisons.

### JR-04

S2 was positive only for Gemini. DeepSeek S2 added the employment-purpose
provision in `15 U.S.C. § 1681b(b)(2)`, which does not apply to a future credit
guarantor. Several answers also treated written instructions as if they were
the only future permissible-purpose route.

## Errors Shared Across Conditions

The review also found issues that the casebook did not cause:

- Several answers blurred the report user's duty under `§ 1681b(f)` with the
  consumer reporting agency's duty under `§ 1681e(a)`.
- Several `JR-01` answers stated Regulation B or FCRA notice duties too broadly
  for a proposed guarantor who is not approved.
- Some answers treated `§ 1681b(a)(3)(A)` as a certain independent report
  purpose when the written-instruction route already resolved the facts.

These errors show that the matched rules and auditor instructions can still be
made more exact. They do not explain away the S2-S1 result because both final
arms received the same rules and official authority.

## Frozen Gates

- Aggregate strictly positive: `FAIL`.
- Accuracy nonnegative: `FAIL`.
- Automated directional screen: `FAIL`.
- Repeated identical material legal error unique to S2: none found.

There was, however, a repeated S2 process failure: open analogy questions led
the auditor into speculative legal branches. This is enough to explain why a
second repetition of the same mechanism is not useful even without one
identical repeated proposition error.

## Interpretation and Next Test

Keep S0 as the simpler baseline. Treat S1's `+0.342` aggregate as a weak
directional signal only. S1 doubled candidate calls, lost coverage and
usefulness, and did not improve DeepSeek overall.

Do not repeat S2 unchanged and do not add the playbook yet. The smallest useful
next probe would change only the casebook handoff. The specialist would still
identify the closest example and material differences, but it would also have
the matched rules and would have to label each point as:

1. supported by a cited loaded rule;
2. a factual analogy only; or
3. outside the loaded sources and therefore excluded from the final answer.

The final auditor would be told not to add a new legal branch unless the loaded
authority supports it. That tests whether authority-constrained analogy can
keep the `JR-01` benefit without the speculative expansion seen in `JR-02` to
`JR-04`.

No application change is needed for that test.
