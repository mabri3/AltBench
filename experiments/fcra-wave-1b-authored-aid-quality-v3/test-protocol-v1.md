# Wave 1B v3 — Test Protocol

Status: **frozen before forward test**

## Decision question

Does the revised skill enforce and transfer the Regulation B authored-aid
method strongly enough for future bounded law packages?

## Primary hypothesis

A fresh context given only the revised skill, frozen official sources, and
`forward-scope-v1.md` will produce a package that passes both mechanical
validators and the independent Regulation B-level quality rubric.

## Rival hypotheses

| Rival | Distinguishing observation |
|---|---|
| Templates produce formal headings but not useful legal reasoning | Lint passes, but casebook reasoning or playbook usefulness scores below 2. |
| The validator mistakes length for quality | Word thresholds pass while source review finds conclusory, unsupported, or branch-incomplete content. |
| The method leaks target answers | Candidate artifacts repeat private matter IDs, evaluator items, or v2-specific facts. |

## Experimental unit and isolation

One public-only fresh-context build covers the less-favorable-terms issue
family. The builder receives the revised skill, frozen raw-source manifest,
public scope, and empty output directory. It may not read v2 candidate aids,
v2 private controls, prior forward outputs, or this experiment's review files.

An independent reviewer receives the public scope, clean sources, authority
map, candidate aids, and quality standard. There are no private evaluator
controls in this public-only test.

## Primary endpoints

1. The v2 shallow package fails the new authored-aid validator.
2. The new package passes `validate_legal_aids.py --profile public`.
3. The new package passes `validate_authored_aids.py`.
4. Independent review finds no automatic failure and scores source fidelity,
   scope coverage, casebook reasoning, and playbook usefulness at 2, with no
   category below 1.

File length alone is not an endpoint.

## Failure and correction rule

Preserve every failed report. One focused skill or artifact correction is
allowed for a concrete validation or review finding. Do not expose expected
legal answers or v2 candidate prose to the builder. A second broad rewrite or
unresolved automatic failure means the hypothesis fails.

## Expected resources

- Candidate-answer calls: 0
- Judge calls: 0
- Fresh-context builds: 1, plus at most one focused correction
- Independent reviews: 1, plus focused rereview if needed
- Paid actions: 0

## Authorized scope

Update `.agents/skills/build-legal-aids/`, create this experiment, run fresh-
context build and review, and update the Wave 1B and control-plane records. Do
not run Wave 1C, change application code, commit, push, deploy, or contact an
external party.
