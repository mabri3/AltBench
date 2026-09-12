# Judge-Directed Cross-Examination Terra and Luna V1 — Results

Status: **complete**

## Decision

Stop this exact loop. Cross-examination finished last pooled at `81.925`. It
lost `5.825` points to the one-shot comparator and `9.375` points to the best
stored answer in each cell. It caused no critical guard breach, but it lost
material coverage, usefulness, and source support.

The loop did not make the same-model judge objective. In Terra FC18-N2, the
judge asked leading questions, both advocates converged on the same unsupported
ambiguity, and the judge treated that agreement as `both_fail`. The resulting
fallback scored `72.55`, versus `96.15` for the correct shared answer. In Luna
W1, the judge correctly noticed that both full answers had defects, but its new
fallback was much worse than either answer and scored `41.75`.

## Integrity

All eight candidate cells completed. Forty-eight answers froze before eight
blind six-way Sol Medium judgments. No cell was excluded or replaced.

There were two preserved delivery deviations:

- Terra FC18-N2 produced a usable follow-up three times but used one descriptive
  issue ID that did not exactly match the initial list. The first usable output
  was preserved under the frozen usable-output rule. Its legal content was not
  rewritten.
- Two blind judgments had identical scores, item states, and guard states for
  byte-identical answers, but used different rationale wording. The original
  usable judgments were preserved. No judge retry occurred.

One Luna W1 exact quote received a field-local repair. The locked disposition,
issue statuses, reasoning, error lists, fallback answer, and selected answer did
not change. This proves that field-local repair can avoid the prior whole-call
classification change.

## Absolute quality

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Shared start | **88.425** | 82.500 | 92.750 | 88.000 | 91.000 | 92.375 |
| Gated revision | 88.406 | **82.875** | 90.500 | **88.750** | **92.625** | **92.750** |
| Direct revision | 87.750 | 82.375 | 89.500 | 87.875 | 92.250 | 92.500 |
| One-shot comparative | 87.750 | 82.375 | 89.500 | 87.875 | 92.250 | 92.500 |
| Old fork | 86.056 | 80.750 | **92.875** | 84.000 | 90.500 | 82.375 |
| Cross-examination | **81.925** | 82.750 | **78.625** | **80.750** | **82.375** | 89.375 |

Cross-examination's accuracy mean was not its main problem. Its fallbacks were
short and cautious, but they omitted many required issues and gave weak
operational guidance. The source-support score also fell because the fallbacks
stated unresolved questions or outside-authority needs that the complete packet
did not support.

## Model lanes

| Lane | Shared | Old fork | Direct | Gated | One-shot | Cross-exam | Leader |
|---|---:|---:|---:|---:|---:|---:|---|
| Terra Medium | **94.163** | 92.413 | 88.188 | 88.375 | 88.188 | 88.263 | Shared |
| Luna Medium | 82.688 | 79.700 | 87.313 | **88.438** | 87.313 | 75.588 | Gated |

The loop did not lead either lane. It was nearly flat against the prior wrong
resolutions in Terra because its FC18-N2 fallback remained wrong in a different
way. It was sharply harmful in Luna because it replaced strong complete answers
with incomplete fallbacks.

## Changed cells

| Model and matter | Shared | One-shot | Best stored | Cross-exam | Final disposition |
|---|---:|---:|---:|---:|---|
| Terra FC18-N2 | **96.15** | 72.25 | **96.15** | 72.55 | Neither passes |
| Luna FC18-N2 | 90.30 | 89.75 | **93.45** | 89.75 | Alternative wins |
| Luna FC-18 | 85.95 | **98.60** | **98.60** | 81.85 | Neither passes |
| Luna W1 | 65.50 | 71.90 | **72.70** | 41.75 | Neither passes |

The other four cells had no admitted objection. Every arm in each such cell was
an exact tie.

## Paired contrasts

| Contrast | Mean delta | Wins | Losses | Ties | Range |
|---|---:|---:|---:|---:|---:|
| Cross-exam minus one-shot | -5.825 | 1 | 2 | 5 | -30.15 to +0.30 |
| Cross-exam minus shared | -6.500 | 0 | 4 | 4 | -23.75 to 0.00 |
| Cross-exam minus old fork | -4.131 | 2 | 2 | 4 | -19.55 to +3.00 |
| Cross-exam minus gated | -6.481 | 0 | 4 | 4 | -30.95 to 0.00 |
| Cross-exam minus best stored per cell | -9.375 | 0 | 4 | 4 | -30.95 to 0.00 |

The only nominal win over one-shot was Terra FC18-N2 by `0.30`. That is not a
substantive success. Both answers remained far below the correct shared answer.

## Required items and guards

Cross-examination had zero critical guard breaches. It converted the one breach
in shared, one-shot, and gated to passed. This safety result came with large
losses in complete issue handling.

Against one-shot, cross-examination changed four correct items to partial,
three correct items to not addressed, and one partial item to incorrect. It
also changed two incorrect items to partial. The net pattern is conservative
degradation, not reliable correction.

## What happened in the loop

### Terra FC18-N2

The initial judge framed direct first-party collection as not expressly barred.
By round two, both advocates accepted that premise. The current advocate said:

> “I concede that the prior no-direct-collection conclusion was unsupported and must be withdrawn.”

The alternative advocate also conceded that the packet did not conclusively
resolve `place for collection`. The final judge treated the shared agreement as
`both_fail`. Sol found that the private reference resolves direct collection as
prohibited. The loop therefore changed a direct wrong answer into unsupported
ambiguity. It removed the guard breach but did not recover legal accuracy.

### Luna W1

The final judge correctly found both stored complete answers materially flawed.
But it then generated a short fallback that treated FCRA adverse action as
unresolved and said not to consummate. Sol found both conclusions wrong. The
fallback also omitted the complete Regulation B notice analysis, Regulation V
coverage analysis, and the 25-month retention rule.

### Luna FC-18

The loop rejected both complete answers because each had a narrower scope
overstatement. Its fallback had no material legal error and passed all guards,
but it omitted three statutory exception groups and detailed controls. It
scored `81.85`, compared with `98.60` for direct and gated.

### Luna FC18-N2

The loop selected the exact direct answer. It was byte-identical to the one-shot
result and added no quality. Gated remained better at `93.45`.

## Root cause

The supported cause is same-model legal application failure plus destructive
synthesis. Cross-examination increased scrutiny, but it did not add independent
legal knowledge. A leading judge question shaped both advocates' later
concessions. Their convergence then looked like support even when it was wrong.

The second failure was the fallback contract. `Neither passes` was a useful
classification in Luna W1, but requiring the same judge to write a short new
answer discarded correct material from both complete answers and introduced a
new operational hold.

Missing authority is contradicted for the scored legal issue. More rounds are
not supported: the harmful conclusions became more stable after rebuttal.

## Resource use

| Measure | Observed |
|---|---:|
| Accepted candidate stage calls | 29 |
| Total candidate API attempts | 34 |
| Field-local repair calls | 1 |
| Blind judge calls | 8 |
| Frozen answers | 48 |
| Known accepted-call candidate latency sum | 466.520 seconds |
| Known judge latency sum | 732.201 seconds |
| Tokens and monetary cost | Not reported |

Five extra candidate attempts came from one round-one retry, two Luna FC-18
follow-up retries, and two extra Terra FC18-N2 follow-up attempts after the
first usable ID-mismatched output. Latency for preserved post-call outputs and
failed attempts was not available. Calls ran in parallel, so sums are not
wall-clock time.

## Stopping decision

The cross-examination arm fails every advancement requirement except the guard
test. Do not integrate it. Do not add a third round. Do not infer that consensus
is objective verification.

The useful pieces are separable:

- keep field-local evidence repair;
- keep judge findings isolated from candidate history;
- keep `neither_passes` as a classification signal;
- do not let a same-model judge synthesize a replacement answer automatically.

If another probe is authorized, use a visibly independent classifier on the
already frozen records. Let it select an exact complete answer or send a short
issue flag to counsel. Do not ask it to produce a replacement answer in the
same test.
