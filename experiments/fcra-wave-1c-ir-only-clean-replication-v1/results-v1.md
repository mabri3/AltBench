# Wave 1C clean interaction-resolution-only replication — Results, Version 1

Status: **complete**

## Decision

The narrow instruction works for Luna on the denial question. It does not work
as a shared rule. Luna gained a mean paired `+4.950` points. Gemini lost a mean
paired `-1.667` points, and all three Gemini treatment answers scored below
their matched controls.

Do not make this a universal default. Do not yet make it a Luna default. This
is one question. The result supports one more matched cross-law replication,
with model-specific results kept separate.

## Simple explanation

Both models had the same two finished piles of legal work. The extra sentence
told them how to join the piles.

Luna sometimes refused to join them without that sentence. The sentence fixed
that problem. Gemini already joined them. For Gemini, the extra sentence made
it sometimes join too much, including a timing rule that the sources did not
give.

## Integrity

- Preflight passed source coverage, exact-source, separation, model, schema,
  stage-diff, schedule, hash, and call-count checks.
- Candidate and judge received the same operative authority, including exact
  12 C.F.R. § 1002.12(b)(1) text.
- Each matched pair shared the exact same draft and verified Regulation B and
  FCRA records.
- Completed candidate logical calls: `78/78`.
- Completed final answers: `12/12`.
- Candidate retries: `0`.
- Completed blind Sol Medium judgments: `2/2`.
- Judge retries: `0`.
- Protocol deviations: none.

## Mean quality by model and arm

| Model and arm | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna control | 93.183 | 93.000 | 91.000 | 96.333 | 92.667 | 93.667 |
| Luna interaction resolution | **98.133** | **99.000** | **99.000** | **98.333** | **97.667** | 93.667 |
| Gemini control | **96.717** | **96.000** | **98.667** | **96.000** | **97.000** | 95.000 |
| Gemini interaction resolution | 95.050 | 94.000 | 98.000 | 94.000 | 93.667 | 95.000 |

There is no shared leader. Treatment leads for Luna. Control leads for Gemini.

## Paired deltas: treatment minus control

| Model | R1 | R2 | R3 | Mean | Positive pairs |
|---|---:|---:|---:|---:|---:|
| Luna | +6.550 | -1.000 | +9.300 | **+4.950** | 2/3 |
| Gemini | -0.950 | -2.050 | -2.000 | **-1.667** | 0/3 |

Luna control was unstable: its range was `10.700`, above the frozen 4-point
sampling diagnostic. Luna treatment's range was only `0.850`. Gemini was more
stable in both arms: control range `2.350`; treatment range `1.700`.

## What got better and worse

| Model | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|
| Luna delta | +6.000 | +8.000 | +2.000 | +5.000 | 0.000 |
| Gemini delta | -2.000 | -0.667 | -2.000 | -3.333 | 0.000 |

For Luna, the instruction fixed the combined-document item twice and changed a
conditional fifth-factor answer to a definite answer once. It caused no item
loss and no guard breach.

For Gemini, it repaired no combined-document item because every control already
had that result. It reduced one controls item from correct to partial. It also
made FCRA timing claims that the supplied FCRA text did not establish.

## Why the models separated

This result points to integration behavior, not missing rules.

- Luna's verified legal records had the right law. In two controls, integration
  still treated document combination as unresolved. The narrow sentence fixed
  that exact handoff.
- Gemini controls already combined the notices correctly. The sentence was
  redundant. In the cleanest example, Gemini R3 control preserved the correct
  limit: the supplied FCRA text has no independent numeric deadline. Treatment
  integration changed this to “July 31 satisfies” FCRA timing.
- The likely mechanism is overclosure. Gemini applied the direction to close
  resolved interactions beyond the intended document-format point. Luna applied
  it more narrowly to the missing handoff.

This is a supported explanation for these six matched pairs. It is not a broad
claim about either model on all combined-law questions.

## Required items and guards

Across 42 paired item comparisons, treatment produced two incorrect-to-correct
repairs, one partial-to-correct repair, and one correct-to-partial loss. The
loss was Gemini R2's product-controls item. All 24 paired critical guards stayed
pass-to-pass.

## Mechanical quality

One Luna treatment final had malformed inner JSON. The harness preserved the
non-empty raw answer, so its JSON wrapper remained visible. One Gemini control
answer exceeded the word limit at 738 words. These defects were scored. Field-
gate pass counts were balanced by arm within each model, so they do not explain
the legal direction.

## Resource measurements

| Measure | Luna | Gemini |
|---|---:|---:|
| Candidate calls | 39 | 39 |
| Summed candidate latency | 1,167.2 s | 855.7 s |
| Mean candidate latency | 29.9 s | 21.9 s |
| Reported total tokens | Not reported | 1,371,072 |
| Judge latency | 95.0 s | 91.9 s |

Monetary cost was not reported. These measures do not change the legal-quality
decision.

## Limits

- One legal question.
- Three generations per arm and model.
- One Sol Medium judge call per model.
- Replicates measure sampling stability, not legal-matter coverage.
- The source materials intentionally retain the known R7/C1/P4 bridge defect.
- This test isolates the prompt instruction. It does not test a repaired
  cross-law rule summary or playbook.

## Next step

If the user wants a promotion test, run the same clean matched design on one
other combined-law question where the interaction answer is different, such as
`W1C-ACCOUNT`. Keep Luna and Gemini decisions separate. A separate material-
repair experiment should compare an explicit cross-law bridge in R7/playbook
against this prompt-only instruction. Do not combine those two changes in one
arm.
