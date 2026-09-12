# Calibration Contract

## Purpose

Keep historical score scale separate from manually reviewed legal truth.
Analyze a small frozen set of exact answers without regenerating them.

## Calibration manifest

Required top-level fields for new manifests:

- `schema_version`: `1`.
- `status`: `frozen`.
- `corpus_mode`: `stored_anchor` or `new_question_bootstrap`.
- `corpus_id`: stable versioned identifier.
- `evaluator_id`: exact compact prompt, schema, package format, judge, and
  effort ID.
- `roles`: exact reference-answer builder, external reviewer, candidate-answer
  builder, full-authority judge, and compact-condition judge identities.
- `answer_root`: repository root used to resolve relative answer paths.
- `score_band_cutoffs`: ascending numeric cutoffs, initially `[80, 90]`.
- `gates`: all first-pass and repeat thresholds.
- `questions`: ordered question records.

Frozen version 1 manifests created before the bootstrap workflow may omit
`corpus_mode` and `roles` and retain `legacy_score`. The analyzer treats those
files as `legacy_compat`; do not edit them only to adopt the new fields.

Each question contains `question_id`, `baseline_ranking`, and `answers`.
`baseline_ranking` lists each answer ID once, best first. A new-question record
also contains `evaluator_ready_status`, the reviewed package path and hash, and
the Sol High reference-answer path and hash. Each answer contains:

- `answer_id`;
- `path` and `sha256`;
- exactly one of `baseline_score` from the named fresh Sol Medium judgment or
  `legacy_score` from a historical manifest retained for compatibility;
- candidate-generation provenance for a new question; and
- `material_finding_ids`, the manually verified answer-level findings.

The baseline score is not legal ground truth. The ranking and finding IDs must
be source-adjudicated before the manifest becomes `frozen`.

## Evaluator-ready gate

`evaluator_ready_status` may be frozen only after the exact facts, expected
response type, closed sources, required items, guards, scoring boundaries, Sol
High reference answer, source coverage, and Opus packet review are complete.
It does not mean that candidate teaching aids exist or that the question is
unseen.

For `new_question_bootstrap`, record these distinct roles:

- reference answer: `chatgpt / gpt-5.6-sol / high`;
- full-authority judge: `chatgpt / gpt-5.6-sol / medium`;
- candidate answer: the predeclared weaker model and effort; and
- compact-condition judge: the same `chatgpt / gpt-5.6-sol / medium`.

The compact evaluator identity describes the prompt, schema, and package
configuration. It is not a second judge model. Calibration holds the Sol
Medium model and effort constant and tests whether compact context preserves
the established full-authority results.

The Sol High reference builder and Opus packet reviewer must not receive
candidate answers, scores, rankings, or judge findings. The weaker candidate
model must not receive private controls or the reference answer.

## Normalized evaluator result

Required fields:

- `schema_version`: `1`.
- `evaluator_id`: exact match to the manifest.
- `repetition`: positive integer.
- `questions`: exactly the manifest questions.

Each question contains `question_id`, `ranking`, and `answers`. Each answer
contains `answer_id`, `aggregate`, and `material_finding_ids` after manual
normalization of the judge's prose to the frozen finding IDs. Do not invent an
ID to make recall pass. Preserve an unmatched claimed error as a new ID so the
analyzer counts it as a false positive.

## Initial gate fields

- `max_mean_absolute_score_error`
- `max_absolute_mean_score_bias`
- `min_score_band_agreement`
- `min_spearman_correlation`
- `min_pairwise_rank_agreement`
- `min_winner_agreement`
- `min_material_finding_recall`
- `max_false_material_findings`
- `max_repeat_mean_absolute_score_change`
- `min_repeat_score_band_agreement`
- `min_repeat_pairwise_rank_agreement`
- `min_repeat_winner_agreement`
- `min_repeat_finding_set_agreement`

Pearson correlation is always reported. It is not an initial gate because
mean error and bias test score scale more directly, while Spearman and
pairwise agreement test ordering.

## Version rule

Never edit a frozen manifest after a result exists. Create a new corpus version
when an answer, baseline score, adjudicated ranking, finding ID, evaluator
identity, role identity, reference answer, evaluator package, or gate changes.
