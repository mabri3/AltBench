# Answerable-Now Verifier and Teaching-Aids Transfer

Status: **complete**

`oracle:VALL` is the observed leader on five new Luna/Gemini matters at
`96.790` and on the combined nine-matter evidence at `96.831`. It is not a
consistent winner: Gemini ranks it sixth, and the top four new configurations
are within `0.150` points.

The run completed all `210/210` candidate outputs. DeepSeek was excluded. The
candidate materials covered `40/40` items in both clean and oracle form. The
initial judge used out-of-scope clean authority against oracle answers; those
judgments are preserved and excluded. The final result uses ten corrected
neutral judgments without changing any candidate answer.

Read `results-v1.md` first. `analysis-v1.json` contains the authoritative
machine-readable result, and `manual-review-v1.md` contains the answer-level
error and evaluator review.

No application code, default, commit, push, deployment, or Opus call was part
of this experiment.

## Main artifacts

| Artifact | Purpose |
|---|---|
| `test-protocol-v1.md` | Frozen quality objective and design. |
| `source-coverage-v1.md` | Private 40-item authority map. |
| `freeze-manifest-v1.json` | Exact candidate inputs, schedules, and hashes. |
| `material-review-v1.md` | Pre-run material repairs and pass evidence. |
| `run-log-v1.md` | Append-only failures, retries, and deviations. |
| `evaluator-correction-v1.md` | First evaluator-scope correction. |
| `rb05-evaluator-correction-v2.md` | Narrow final RB-05 evaluator correction. |
| `analysis-v1.json` | Absolute, dimension, item, model, matter, and combined results. |
| `manual-review-v1.md` | Manual legal and judge review. |
| `results-v1.md` | Decision, tables, causes, limits, and next test. |
