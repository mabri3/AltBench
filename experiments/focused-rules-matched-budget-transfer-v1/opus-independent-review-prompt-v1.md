# Prompt for Opus Independent Review

You are performing the second, independent review of a completed AltBench
experiment in:

`/Users/bharris/Documents/ChatGPT/AltBench/experiments/focused-rules-matched-budget-transfer-v1/`

Your purpose is to judge the stored candidate answers independently. Do not
rerun or repair any candidate answer.

## Independence requirement

Before you create and hash your independent review artifact, do **not** read:

- `results-v1.md` beyond its headings;
- any Sol judge manifest, Sol analysis, or Sol manual review;
- the withheld G/R arm mapping;
- `current.md` or `decisions.md` entries that state this experiment's result;
- any prior conclusion about which arm should win.

If you have already seen any of those results, disclose that exposure at the
top of your review. Continue, but mark the review as non-blind.

## Read first

Read:

1. `AGENTS.md` for repository rules.
2. This prompt.
3. The completed freeze manifest only to verify file hashes and judge identity.
   Do not read its hypothesis, condition descriptions, prompts, schedules, or
   arm mappings before grading.
4. `blind-opus-package-v1/blind-package-manifest-v1.json` and the neutral pair
   directories it lists. Use only that package for substantive grading.

Verify package hashes and confirm that each pair contains neutral labels,
matter facts, authority, evaluator checks, and two answer hashes. Confirm that
it contains no condition names, model names, Sol results, or prior conclusions.

## Grade independently

For every blind pair:

1. Read the matter, fixed facts, loaded authority, required-issue checks,
   critical-error guards, and both answers.
2. Mark every required issue for each answer as:
   - `correct`
   - `incorrect`
   - `missing`
   - `not_applicable`
3. Mark every critical-error guard `pass` or `fail` and explain any failure.
4. Score the five frozen dimensions and weighted aggregate.
5. Select Candidate A, Candidate B, or tie.
6. Explain the preference using concrete answer language and authority. Do not
   reward checklist term matching when the legal treatment is wrong.

Report overall and by neutral pair. Do not guess which candidate is G or R.

## Freeze your independent artifact before unblinding

Write:

- `opus-independent-review-v1.json`
- `opus-independent-review-v1.md`

Both must contain:

- review date and model identity;
- disclosure of any prior exposure;
- package hash verification;
- all pair-level item statuses, critical errors, scores, preferences, and
  reasons;
- neutral-label overall direction;
- validation errors or missing artifacts.

Hash both files and record the hashes inside a small
`opus-review-freeze-v1.json`. Do this before opening the arm mapping or primary
results.

## Unblind and update the shared page

Only after the independent artifact is frozen:

1. Open `withheld-arm-map-v1.json`.
2. Resolve every neutral preference into `R-final minus G-final`.
3. Calculate overall, by-model, by-matter, dimension, required-issue,
   incorrect-item, and critical-error results.
4. Open the primary results and `results-v1.md`.
5. Now read `test-protocol-v1.md` and apply its advancement rule.
6. Update only:
   - `Independent Opus review`
   - the Opus column in `Reconciliation`
   - `Reconciled conclusion`
   - `Decision`
7. Do not edit the Primary runner review or its numbers.

Do not average your score with Sol's score. State whether the two reviews agree
in overall direction and in at least two of three model lanes. If they
disagree, label the outcome `judge-dependent` and identify the exact issue
checks or legal interpretations causing the disagreement.

Apply the advancement rule exactly as frozen in `test-protocol-v1.md`.

## Durable project update

After updating the shared page:

- add the independent-review artifacts to the shared artifact index;
- update `current.md` and `contextmap.md` with the completed two-review state;
- append, do not rewrite, a `decisions.md` entry with the reconciled result;
- run `git diff --check`;
- do not commit, push, deploy, or change application code or Harness settings.

Finish with a concise report that links the shared results page, your frozen
independent review, and your review-freeze manifest.
