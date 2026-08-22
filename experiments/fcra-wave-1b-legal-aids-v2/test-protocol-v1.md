# Wave 1B v2 — Test Protocol

Status: **frozen before forward test**

## Decision question

Does the law-neutral skill create a bounded, traceable package that is fit for
later FCRA and Regulation B VALL testing?

## Primary hypothesis

A fresh agent given only the skill, frozen sources, public scope, and an empty
directory can create a structurally valid package for one issue family without
private-control leakage or a material unsupported legal rule.

## Rival hypotheses

| Rival | Distinguishing observation |
|---|---|
| The skill is still FCRA-specific | It cannot apply its contract without hard-coded FCRA data. |
| The artifact contract is incomplete | The fresh run cannot determine needed fields or validation steps. |
| Machine validation gives false confidence | Structure passes but source review finds a material error or omission. |

## Experimental units

- Main build: all three public issue families in `scope-v2.md`.
- Forward build: only the existing-account family, in a fresh context.
- Independent review: candidate aids against clean official text, with private
  coverage opened only after the reviewer's first issue inventory.

## Gates

Pass only if:

1. clean extraction is repeatable and Appendix H contains only the selected appendix;
2. every oracle excerpt is an exact clean-text range;
3. structural validation reports no error while stating that legal review is required;
4. candidate aids contain no held-out answer or evaluator checklist;
5. the fresh run can follow the general contract; and
6. source review finds no material unsupported rule, missing included branch,
   or product recommendation stated as a legal duty.

Different prose between main and forward runs is allowed. Mechanical clean and
oracle output from identical inputs must be byte-identical.

## Expected resources

- Candidate model calls: 0
- Judge calls: 0
- Fresh-context builds: 1
- Independent source reviews: 1
- Paid actions: 0

## Authorized scope

Create or revise the general skill, this experiment, the Wave 1B plan text, and
the repository control-plane record. Preserve the v1 attempt. Do not run Wave
1C, change the application, commit, push, deploy, or contact an external party.
