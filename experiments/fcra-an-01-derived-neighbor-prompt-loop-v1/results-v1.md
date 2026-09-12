# FCRA-AN-01 Derived-Neighbor Prompt Loop — Results, Version 1

Status: **failed setup; no scored iteration**

## Decision

No quality leader exists. The adaptive prompt loop did not start. Version 1
failed at draft assembly because the selected historical prompt record had no
`draft` field. Version 2 fixed that input, but its fifth Sol High reference
build stalled and was interrupted after 979,597 ms without a completed output.

## Integrity

Version 1 recorded six complete Sol High corpus calls: one generator and five
reference builders. Its generated corpus passed the mechanical validator. The
later draft step raised `KeyError: 'draft'` before an adaptive call.

Version 2 recorded five complete Sol High corpus calls: one generator and four
reference builders. `FCRAAN01-N5` is the one failed reference cell. Its log
records status `error`, latency 979,597.256 ms, and `turn interrupted`. There
were no Luna adaptive calls and no Sol Medium judge calls. No retry result was
substituted and no legal mapping was invented.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Corpus complete | 5 generated references | 4 of 5 in corrected v2 | fail |
| Adaptive accuracy | at least 95 on all four questions | no adaptive answers | not measured |
| Material errors | none | no judged answers | not measured |
| Guards | all pass | no judged answers | not measured |
| Consistency | 3 identical-prompt passes | 0 | fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| None | — | — | — | — | — | — |

No answer configuration was scored.

## Consistency by matter and model

Not measured.

## Paired causal contrasts

Not measured.

## Required items and critical errors

Not measured. Generated controls and reference answers remain experimental
coverage aids. They are not lawyer-reviewed legal truth.

## Resource measurements

Across both setup attempts, 11 Sol High calls completed and one Sol High call
was interrupted. No adaptive Luna or Sol Medium judge calls completed. The
provider logs report latency but no reliable monetary-cost total.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Missing fifth v2 reference | FCRAAN01-N5 | frozen packet present | no completed reference | no final answer | none | provider/CLI stall versus task-specific response hang | unknown |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Prompt transfer improves all adaptive questions | adaptive answers clear the gates | none; adaptive loop did not start | setup failed before measurement | not tested |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

Version 1 used a historical prompt record that lacked the runner's required
`draft` key. Version 2 corrected this without changing shared files. The fifth
reference call then failed to return a completed result. A separate experiment
lane observed the same fifth-reference stall, which supports but does not prove
a provider or CLI cause.

## Limits

This record covers only FCRA-AN-01 and generated near neighbors. The neighbors,
controls, authority-unit labels, and model references are experimental and not
substantively reviewed by a lawyer. No candidate or judge result exists.

## Next step

If a later authorization resumes this matter, rerun only the missing frozen
`FCRAAN01-N5` reference cell with a bounded provider timeout. A prompt-input
change is not justified by this evidence. Do not invent authority mappings or
represent the incomplete corpus as evaluator-ready.
