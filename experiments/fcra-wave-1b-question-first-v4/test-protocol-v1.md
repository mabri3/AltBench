# Wave 1B v4: Question-first indexed legal aids — Test Protocol

Status: **frozen before run**

## Decision question

Can a fresh context use the revised skill to build a small, indexed, legally
useful package from Q1 without turning the broad source pool into a corpus?

## Primary hypothesis

The fresh build will pass both validators and independent review, while using
no more than one packet, four rule files, four worked examples, three playbook
modules, 20 authority units, and 4,000 indexed packet words.

## Rival hypotheses

| Rival | Distinguishing observation |
|---|---|
| The skill remains source-first | It creates aids for branches that do not change or qualify Q1. |
| Small files become shallow | Validators pass, but independent rule, example, or playbook scores fall below 2. |
| The index does not control context | Files are unindexed, packet counts are false, or the selected packet exceeds 4,000 words. |

## Isolation

The builder receives only the actual skill, `questions-v1.json`,
`build-brief-v1.md`, the frozen broad raw-source manifest, and an empty
`forward-run-v1/`. It may not read prior FCRA candidate aids, v3 forward runs,
private material, results, reviews, or expected answers.

The independent reviewer first maps Q1 to issues and sources. It then reads the
candidate plan and indexed aids. It must check both undercoverage and source-
first overproduction.

## Primary endpoints

1. Exact question and brief hashes pass.
2. Public structural validation passes.
3. Question-first authored-aid validation passes.
4. One packet fits the 4,000-word budget and indexes every aid file.
5. Independent review finds no automatic failure and scores source fidelity,
   question coverage, casebook reasoning, and playbook usefulness at 2, with no
   category below 1.

## Failure rule

Preserve the failed build or review. Do not repair it in place. One narrow
validator-only correction is allowed if legal content and question scope are
unchanged. A legal-content failure ends this version.

## Resources and authorization

- Candidate-answer calls: 0
- Judge calls: 0
- Fresh builds: 1
- Independent reviews: 1
- Paid actions: 0

Authorized work is limited to the actual skill, this experiment, fresh public
build and review, and Wave/control-plane records. Wave 1C, application changes,
commits, pushes, deployment, and external communication remain unapproved.
