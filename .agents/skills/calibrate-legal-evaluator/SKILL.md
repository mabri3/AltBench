---
name: calibrate-legal-evaluator
description: Bootstrap or calibrate a stable AltBench legal evaluator against a small frozen corpus of exact answers and reviewed Sol Medium baseline judgments. Use when generating weaker-model calibration answers for new evaluator-ready questions, reusing stored answers, or testing whether Sol Medium with a compact package and Sol High reference answer preserves the full-authority score scale, bands, ranking, winners, material-error findings, and repeatability. Keep Sol High reference-answer building, Opus packet review, full-authority Sol Medium baseline judging, and compact-context Sol Medium scoring separate. Do not treat any model judgment as legal ground truth.
---

# Calibrate Legal Evaluator

Test the ruler, not the answer key. Require validated question-specific
evaluator packages before calibration. Use `build-legal-aids` evaluator-only
mode to build and review those packages when candidate teaching aids are not
needed.

Read [calibration-contract.md](references/calibration-contract.md) before
creating or changing a corpus or normalized result file.

## Fixed roles

Do not combine these roles or let later roles change earlier artifacts:

- **Reference-answer builder:** `chatgpt / gpt-5.6-sol / high`. It sees the
  frozen question, closed sources, items, and guards. It does not see candidate
  answers or scores.
- **External package reviewer:** Opus. It audits the question, sources,
  required items, guards, Sol High reference answer, and evaluator package. It
  does not score candidate answers during packet review.
- **Candidate-answer builder:** one named weaker model and effort selected in
  the protocol. It sees only candidate-visible question facts, instructions,
  and sources. It never sees private controls or the reference answer.
- **Full-authority condition:** `chatgpt / gpt-5.6-sol / medium` using the
  established judge prompt, schema, and full question-specific authority. It
  scores the frozen candidate answers together under neutral labels and
  supplies the baseline.
- **Compact condition:** the same exact `chatgpt / gpt-5.6-sol / medium`
  judge. It uses the compact evaluator package and Sol High reference answer
  instead of the full authority, and scores the same byte-identical answers
  under a separately frozen neutral-label map.

The judge model and effort stay fixed. The tested variable is the evaluator
context: full authority versus the compact package plus reference answer.
Sol High's reference answer is a reviewed component of the answer key. It is
not a candidate answer and does not define legal truth by itself. The
full-authority Sol Medium score is the numeric scale reference. Source
adjudication controls legal findings, item states, guards, and ranking when a
judge is wrong.

## Select the corpus path

Use `stored_anchor` when exact answers already have suitable baseline scores
and source review. Use `new_question_bootstrap` when bringing a new question
into calibration. Do not regenerate answers merely because they are old.

For either path, use a small versioned sample. Start with answers that span
high, middle, and low baseline scores and include known material errors.
Repetitions do not add question coverage.

### Stored-anchor path

Reuse exact stored answers and their reviewed historical Sol Medium judgments.
Do not rerun the baseline merely to make the files look uniform.

### New-question bootstrap path

1. Require status `evaluator_ready` from a completed `build-legal-aids`
   evaluator-only package. The question need not be unseen and needs no
   candidate teaching packet.
2. Freeze the Sol High reference answer and completed Opus review before any
   candidate generation.
3. Select one named weaker candidate model and effort. Generate three
   independent exact answers per question when no suitable stored answers
   exist. Preserve every usable answer; do not replace an answer because it is
   weak, repetitive, inconvenient, or outside the desired score band.
4. If those three answers do not cover enough quality or error range to test
   discrimination, add a previously stored answer or one predeclared second
   weak configuration. Do not inject mistakes, rewrite an answer, or use Sol
   High as a candidate merely to manufacture score spread.
5. Freeze answer bytes and hashes. Make one full-authority Sol Medium baseline
   judge call per question with all answers together and neutral labels.
6. Manually normalize the baseline findings to source-reviewed finding IDs.
   Use Opus only to resolve a documented packet or legal disagreement, not as
   an automatic second score.
7. Freeze the resulting baseline scores, adjudicated ranking, item states,
   guards, and material findings before compact-condition Sol Medium runs.

This is normally four answer-building calls per question before judging: one
Sol High reference answer plus three weaker-model answers. Full-authority and
compact-condition judging each add one grouped Sol Medium call per question.
Reuse stored candidate answers when available to reduce that cost.

## Freeze the corpus

For every answer, freeze:

- its path and SHA-256 hash;
- its fresh or historical Sol Medium baseline aggregate and source judgment;
- its manually reviewed material-finding IDs; and
- its position in the adjudicated within-question ranking.

Use `baseline_score` for a new corpus. Existing version 1 manifests may retain
`legacy_score`; the analyzer accepts either field but rejects both together.
Keep the baseline score separate from `adjudicated_record`. The score is the
scale reference. Source-reviewed items, guards, findings, and ordering are the
legal reference. Do not add an answer whose source coverage or manual review
is unresolved.

Copy and complete `assets/calibration-manifest-template.json`. Freeze gates
before evaluator calls. Do not alter a corpus version after results exist.

## Run the minimum calibration

Use the same compact evaluator identity, prompt, schema, and package version
for every compact-condition cell. Keep the Sol Medium model and effort equal
to the baseline condition. Blind candidate identity and preserve exact
answers.

1. First pass: one compact-context Sol Medium call per question, with the
   frozen answer group together. The full-authority Sol Medium baseline is
   already frozen.
2. Normalize the output to `assets/evaluator-result-template.json` without
   changing scores, rankings, or findings.
3. Run the analyzer.
4. Stop when any scale, rank, or safety gate fails.
5. Only after the first pass succeeds, run one identical second repetition
   with a separately frozen neutral-label schedule.

This staged rule limits compact-condition evaluation on four questions to four
Sol Medium calls and the passing repeated comparison to eight calls. Candidate
generation and a fresh full-authority Sol Medium baseline are separate
bootstrap costs. Do not rerun full-authority judgments when the corpus already
contains valid scale anchors. After the compact condition is `ready`, ordinary
answer scoring uses only the compact condition. That is where the recurring
token saving occurs.

## Analyze

Run from the repository root:

```bash
uv run python .agents/skills/calibrate-legal-evaluator/scripts/analyze_calibration.py \
  --manifest <calibration-manifest.json> \
  --result <normalized-repetition-1.json> \
  --output <analysis.json>
```

After a passing first repetition, add the second `--result` argument.

The analyzer verifies answer hashes and exact corpus membership, then reports:

- mean absolute score error and mean score bias;
- Pearson score correlation;
- score-band agreement;
- Spearman rank correlation;
- within-question pairwise-order and winner agreement;
- confirmed material-finding recall and false positives; and
- repeat score, band, rank, winner, and finding-set agreement.

Apply frozen gates without moving them. A high correlation does not cure a
material false negative. A stable wrong winner does not pass. A score-scale
failure does not prove the legal ranking is wrong; report the two results
separately.

Status meanings:

- `not_ready`: one or more first-pass or repeat gates failed.
- `pass_pending_repeat`: the first pass succeeded; run the frozen repetition.
- `ready`: both repetitions and all safety gates succeeded.

## Grow the corpus slowly

Create a new corpus version only when a new answer adds a missing score band,
error type, legal family, or material boundary. Do not ingest every run. Do not
replace an existing anchor because a new evaluator dislikes it; resolve the
disagreement against sources and preserve the old version.

Recalibrate only when the evaluator prompt, schema, package format, judge
identity, or corpus version changes materially. Keep ordinary answer judging
outside this workflow.

## Boundaries

- Do not build legal sources or evaluator packages here.
- Do not call a stronger helper secretly.
- Do not tune gates after seeing results.
- Do not fit a score transformation on the same cells used to validate it.
- Do not use Sol High to generate the weak candidate-answer sample.
- Do not let Sol High or Opus review candidate answers during evaluator-package
  construction.
- Do not test a cheaper judge until the current evaluator is `ready`.
- Do not add a database, dashboard, automatic corpus selector, or continuous
  monitor for the first working calibration loop.
