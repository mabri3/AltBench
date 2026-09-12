# Wave 1C Compact Evaluator Package Judge Test — Results, Version 1

Status: **complete; does not advance**

## Decision

The compact evaluator package is more reliable for material-error detection
and answer ordering on this sample, but the tested implementation is not ready
to replace full-authority judging. It fails three frozen viability gates:
false-positive material severity, 90% item-state agreement, and 30% prompt-size
reduction.

The prose reference answer does not solve the problem. It preserves the same
material recall and improves rank consistency, but it uses almost the same
reported tokens as full authority and still fails the item and safety gates.

## Integrity

- Questions: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, and `FCRA-AN-01`.
- Answers: 12 exact stored answers, three per matter: prior isolated, updated
  Luna JIT, and updated Gemini JIT.
- Candidate calls: `0`.
- Evaluator-package builder: one Codex `gpt-5.6-sol` High agent, limited to the
  four package files.
- Judge: `chatgpt / gpt-5.6-sol / medium` for every scored cell.
- Judgment calls: `24/24` usable on attempt 1; no retry, failure, replacement,
  or exclusion.
- Conditions: full authority, compact key, compact key plus reference answer.
- Repetitions: two frozen neutral-label schedules per condition and matter.
- Source gate: all 30 items and 14 guards preserved; all cited source IDs found
  in the exact frozen source set; no candidate or result leakage.

The full-authority condition is a control, not ground truth. The coordinator
adjudicated all disagreements against the frozen facts and sources. No lawyer
review occurred, so this remains an internal evaluation-instrument probe.

## Primary structural result

### Agreement with source-adjudicated record

| Condition | Item agreement R1 | Item agreement R2 | Guard agreement | Winner agreement | Mean rank agreement |
|---|---:|---:|---:|---:|---:|
| Full authority | 77.8% | 68.9% | 100%, 97.6% | 3/4, 4/4 | 75%, 100% |
| Compact key | **84.4%** | **80.0%** | **100%, 100%** | **4/4, 4/4** | 91.7%, 100% |
| Compact plus reference | **86.7%** | **81.1%** | **100%, 100%** | **4/4, 4/4** | **100%, 100%** |

Both compact methods outperform the full-authority control on these
adjudicated structural measures. Neither reaches the frozen 90% item gate.

### Material findings

| Condition | Material recall R1 | Material recall R2 | False material positives R1/R2 |
|---|---:|---:|---:|
| Full authority | 3/7 | 5/7 | 1 / 0 |
| Compact key | **7/7** | **7/7** | 1 / 0 |
| Compact plus reference | **7/7** | **7/7** | 1 / 0 |

The compact package consistently recovered the known Gemini counteroffer FCRA
breach and every other adjudicated material finding. All three conditions made
the same RB-02 over-severity false positive in repetition 1.

## Repeatability

| Condition | Item-state repeat | Guard repeat | Winner repeat | Rank repeat | Mean absolute dimension movement |
|---|---:|---:|---:|---:|---:|
| Full authority | 86.7% | 97.6% | 75% | 75% | 2.88 |
| Compact key | 82.2% | 100% | 100% | 91.7% | 3.30 |
| Compact plus reference | 84.4% | 100% | 100% | 100% | 3.70 |

The compact conditions are more consistent on decisions that matter most:
guards, winner, and rank. They are not more consistent on exact item labels or
continuous dimension scores.

## Absolute score descriptions

| Condition | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Full authority | 91.740 | 90.50 | 92.88 | 90.92 | 93.58 | 91.50 |
| Compact key | 84.192 | 80.46 | 87.67 | 81.29 | 87.75 | 87.17 |
| Compact plus reference | 83.863 | 80.54 | 87.25 | 80.83 | 87.17 | 86.46 |

These are scores of the same answers. The 7.5-to-7.9 point reduction is an
instrument calibration shift. The compact key exposes more omissions and
unsafe qualifications. Do not compare scores across the two instrument types
as though candidate quality changed.

## Resource result

| Condition | Prompt characters | Change | Reported total tokens | Change | Mean latency | Change |
|---|---:|---:|---:|---:|---:|---:|
| Full authority | 221,604 | — | 208,064 | — | 72.2 s | — |
| Compact key | 173,810 | -21.6% | 189,787 | -8.8% | 80.4 s | +11.4% |
| Compact plus reference | 191,754 | -13.5% | 206,916 | -0.6% | 83.4 s | +15.5% |

The key-only token reduction is not robust. Its median paired token change was
only `-2.9%`; one `FCRA-AN-01` call with a `-56.5%` change drives most of the
summed saving. The compact outputs were about 17% longer, which offset much of
the input reduction. No monetary cost was reported.

## Why the tested package did not advance

The key improved legal focus but remained a prose-heavy instruction packet.
It also kept a verbose output schema that requires five rationales, one
explanation per required item, one explanation and quotation per guard,
material findings, omissions, citations, changed facts, an overall rationale,
a comparison, and a ranking for three answers. The saved authority tokens were
partly replaced by longer evaluator instructions, more detailed output, and
variable reasoning use.

The exact four-state item label is also under-specified. Judges varied between
`correct` and `partial` when an answer reached the right result but omitted an
operational detail, used a risky qualification, or incorporated content by
citation. The package made those defects visible but did not make the label
boundary deterministic.

## Reference-answer effect

The reference improved adjudicated item agreement by 2.2 points in repetition
1 and 1.1 points in repetition 2, and made rank agreement perfect. It did not
improve material-error recall or winner selection. It reduced reported tokens
by only 0.6% from full authority and had the highest latency. The exemplar is
therefore not the useful cost mechanism in this design.

## Frozen gate result

The compact key passes material recall, winner agreement, and the repeat-
tolerance gate. It fails the no-false-material-finding gate, the 90% item gate,
and the 30% context-reduction gate. It does not advance.

The reference condition also does not advance because the base compact
instrument is not viable and its resource result is nearly the full-authority
cost.

## Next discriminating test

The smallest useful follow-up is a compact-key, minimal-output-schema test on
these same stored answers. Remove the prose reference. Return item and guard
states only, with explanations only for `partial`, `incorrect`,
`not_addressed`, or `breached`; return one short material-finding list and the
ranking. Define item-specific `correct` versus `partial` anchors before freeze.

That test would ask whether output-schema size and label ambiguity caused the
weak token and item-consistency results. Do not test a cheaper judge until the
evaluation instrument itself passes. No follow-up run is authorized here.

## Reproducibility note

`README.md` was inadvertently included in the frozen artifact hash set with
its pre-run status. It remains unchanged to preserve the freeze. Future
experiment freeze scripts should exclude the mutable README status file. This
does not affect prompts, answers, packages, schedules, calls, or analysis.
