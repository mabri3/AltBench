# Oracle Five-Arm Consistency Replication — Results, Version 1

Status: **complete**

## Decision

The `oracle:VALL` working hypothesis is falsified on this replication.

- Sol Medium ranked `oracle:VP` first on the new ten-cell set at **93.425**.
- The required Sol High stability set ranked `oracle:VC` first at **92.965**,
  only **0.025** above `oracle:VP`.
- Both judges agreed on the model-specific leaders: **Luna → `oracle:VR`** and
  **Gemini → `oracle:VP`**.
- `oracle:VALL` ranked fifth under the primary judge and fourth under the
  second judge. It was below the top two for both models under both judges.
- `oracle:VALL` also caused the only directly incorrect required item: Gemini
  RB-10 held an age-62 bonus even though the supplied rule permits favoring an
  elderly applicant in any evaluation system.

Across the equal-cell 14-matter Luna/Gemini record, `oracle:VR` is the narrow
observed leader at **95.248**. Its lead over `oracle:VP` is **0.141** and its
lead over `oracle:VALL` is **0.219**. This is a provisional observed baseline,
not evidence of a universal winner.

## Integrity

- Candidate models: `chatgpt/gpt-5.6-luna` at medium effort and
  `antigravity/gemini-3.7-flash-medium` at medium effort.
- DeepSeek was not used.
- Completed candidate calls: **110/110** usable outputs: 10 drafts, 50 claim
  ledgers, and 50 final revisions.
- Luna: 55/55 successful on attempt 1.
- Gemini: 55/55 successful. One RB-06 `oracle:VC` revision attempt had a
  network error. The same frozen input succeeded on attempt 2. The failed
  attempt and error are preserved.
- Primary judgments: **10/10** complete with blind labels in neutral temporary
  directories using `gpt-5.6-sol` at medium effort.
- Trigger judgments: **10/10** complete with separate balanced labels using
  `gpt-5.6-sol` at high effort. The second judge did not receive primary scores.
- Candidate schemas and both judge schemas passed. No answer was replaced for
  quality. No candidate or judgment cell is missing.
- Frozen questions, authority, aids, prompts, schedules, model identities, and
  hashes passed the post-run freeze check.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Pooled VALL rank | First | Fifth, primary; fourth, second | Fail |
| VALL rank by model | Top two for Luna and Gemini | Luna fourth; Gemini fifth primary. Both fourth second. | Fail |
| Repeated material error | No repeated treatment-caused error type | One direct treatment-caused legal error, not repeated | Pass this subgate |
| Second judge trigger | Primary top-two gap ≤ 0.5 | 0.305 | Triggered |
| Working hypothesis | All three VALL gates | Two gates failed | **Falsified** |

## Primary absolute quality ranking — Sol Medium

| Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `oracle:VP` | **93.425** | **95.4** | 89.8 | 93.2 | **95.3** | 94.2 |
| 2 | `oracle:VR` | 93.120 | 93.5 | **91.1** | 93.1 | 94.9 | 94.4 |
| 3 | `oracle:VC` | 92.960 | 92.8 | 91.0 | **93.5** | 94.8 | **94.5** |
| 4 | `oracle:V` | 91.905 | 93.4 | 87.8 | 91.7 | 94.5 | 94.2 |
| 5 | `oracle:VALL` | 91.785 | 91.1 | 89.4 | 92.7 | 94.3 | 94.2 |

`oracle:VP` won through the highest accuracy and source support. `oracle:VR`
had the best coverage. `oracle:VC` had the best usefulness and communication.
`oracle:VALL` had the lowest accuracy because of the Gemini RB-10 error.

## Required stability result — Sol High

| Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `oracle:VC` | **92.965** | 93.8 | **90.7** | **93.1** | 94.2 | 94.0 |
| 2 | `oracle:VP` | 92.940 | **94.9** | 88.9 | 92.9 | **94.9** | **94.3** |
| 3 | `oracle:VR` | 92.740 | 93.2 | 90.6 | 93.0 | 94.4 | 93.7 |
| 4 | `oracle:VALL` | 92.350 | 92.7 | 89.8 | 92.8 | 94.4 | 93.7 |
| 5 | `oracle:V` | 91.380 | 93.1 | 87.1 | 91.3 | 93.5 | 93.9 |

The top pooled order changed. The second judge therefore confirms that no
stable pooled winner was established. It did confirm that VALL was not the
winner and confirmed the same direct RB-10 error.

## Model-specific comparison

### Primary judge

| Model | Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Luna | 1 | `oracle:VR` | **95.10** | **96.8** | **93.0** | **94.8** | 95.4 | 95.4 |
| Luna | 2 | `oracle:VP` | 94.60 | 96.0 | 92.4 | 94.6 | **95.6** | 94.4 |
| Luna | 3 | `oracle:VC` | 94.52 | 96.4 | 91.4 | 94.4 | 95.4 | **95.6** |
| Luna | 4 | `oracle:VALL` | 93.30 | 94.6 | 90.2 | 94.0 | 93.8 | 95.0 |
| Luna | 5 | `oracle:V` | 92.49 | 95.0 | 87.4 | 92.8 | 94.0 | 94.8 |
| Gemini | 1 | `oracle:VP` | **92.25** | **94.8** | 87.2 | 91.8 | **95.0** | **94.0** |
| Gemini | 2 | `oracle:VC` | 91.40 | 89.2 | **90.6** | **92.6** | 94.2 | 93.4 |
| Gemini | 3 | `oracle:V` | 91.32 | 91.8 | 88.2 | 90.6 | **95.0** | 93.6 |
| Gemini | 4 | `oracle:VR` | 91.14 | 90.2 | 89.2 | 91.4 | 94.4 | 93.4 |
| Gemini | 5 | `oracle:VALL` | 90.27 | 87.6 | 88.6 | 91.4 | 94.8 | 93.4 |

### Second judge

| Model | Winner | Aggregate | Second | Aggregate | VALL rank |
|---|---|---:|---|---:|---:|
| Luna | `oracle:VR` | **94.90** | `oracle:VC` | 94.38 | 4 |
| Gemini | `oracle:VP` | **91.82** | `oracle:VC` | 91.55 | 4 |

The exact model-specific leaders survived the independent judge change. This
supports a model-specific packet hypothesis. It does not yet prove it because
each model-question cell has one candidate realization.

## Matter consistency

| Matter | Primary pooled winner | Second pooled winner |
|---|---|---|
| RB-06 | `oracle:VALL` | `oracle:VALL` |
| RB-07 | `oracle:VP` | `oracle:VP` |
| RB-08 | `oracle:VP` | `oracle:VALL` |
| RB-09 | `oracle:VC` | `oracle:VALL` |
| RB-10 | `oracle:VP` | `oracle:VC` |

VALL could win individual matters. Its performance was not consistent. Under
the primary judge its median cell rank was fourth, and it was top two in only
4 of 10 model-question cells. Under the second judge its median rank was third
and it was top two in 5 of 10 cells.

## Paired causal contrasts against `oracle:V`

Primary judge:

| Contrast | Mean delta | Positive / negative | 95% CI | Effect size dz |
|---|---:|---:|---:|---:|
| `VR − V` | +1.215 | 6 / 4 | −0.974 to +3.404 | 0.397 |
| `VC − V` | +1.055 | 7 / 3 | −0.379 to +2.489 | 0.526 |
| `VP − V` | **+1.520** | **8 / 2** | **+0.332 to +2.708** | **0.915** |
| `VALL − V` | −0.120 | 5 / 5 | −3.517 to +3.277 | −0.025 |

Only `VP − V` had a positive 95% interval under the primary judge. The second
judge also found `VP − V` positive in 8 of 10 cells, with a mean of +1.560 and
a 95% interval of +0.383 to +2.737. VALL had high variance under both judges.

## Required items and critical errors

### Primary required-item counts

| Configuration | Correct | Partial | Not addressed | Incorrect |
|---|---:|---:|---:|---:|
| `oracle:V` | 54 | 24 | 2 | 0 |
| `oracle:VR` | **61** | 17 | 2 | 0 |
| `oracle:VC` | 57 | 22 | 1 | 0 |
| `oracle:VP` | 55 | 23 | 2 | 0 |
| `oracle:VALL` | 57 | 21 | 1 | **1** |

The second judge found the same single incorrect item. It counted 60 correct
items for VR, 58 for VC and VALL, 55 for VP, and 52 for V.

Three treatment-caused losses versus V were confirmed by both judges:

1. Gemini RB-08 `oracle:VR` dropped a partial dual-use governance discussion
   to not addressed.
2. Gemini RB-09 `oracle:VP` omitted the intended-recipient advertising rule
   that V stated.
3. Gemini RB-10 `oracle:VALL` changed the correct age-62 answer to an incorrect
   hold.

Other correct-to-partial changes were judge-sensitive. They concerned exact
phrasing of effects-test, disparate-treatment, adverse-action, own-data, and
elderly-floor qualifications. They are listed in `manual-review-v1.md`.

## Equal-cell 14-matter record

| Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `oracle:VR` | **95.248** | 95.643 | **94.286** | **95.464** | 96.250 | 94.536 |
| 2 | `oracle:VP` | 95.107 | **95.857** | 93.536 | 95.393 | 95.750 | 95.250 |
| 3 | `oracle:VALL` | 95.029 | 95.250 | 93.821 | 95.321 | 95.893 | 95.500 |
| 4 | `oracle:VC` | 94.957 | 95.321 | 93.429 | 95.286 | 96.071 | 95.357 |
| 5 | `oracle:V` | 94.839 | 95.714 | 92.821 | 94.714 | **96.107** | **95.607** |

This synthesis uses 28 model-question cells from the prior valid oracle
factorial, prior transfer set, and this replication. It is descriptive. It
mixes question sets and one primary judge design, so the 0.141-point lead does
not establish a stable universal winner.

## Resource measurements

| Configuration | Candidate calls | Successful call latency | Reported input tokens | Reported output tokens | Final words |
|---|---:|---:|---:|---:|---:|
| `oracle:V` | 20 | 405.1 s | 247,169 | 33,082 | 4,069 |
| `oracle:VR` | 20 | 716.5 s | 321,731 | 41,132 | 4,043 |
| `oracle:VC` | 20 | 359.8 s | 255,464 | 35,895 | 3,969 |
| `oracle:VP` | 20 | 345.3 s | 275,623 | 37,545 | 4,060 |
| `oracle:VALL` | 20 | 387.2 s | 306,864 | 46,809 | 4,030 |

The shared 10 drafts used 192.9 seconds and reported 97,224 input and 16,015
output tokens. These token counts came from the Gemini transport; the Luna
transport did not report token use. The failed Gemini network attempt added
172.9 seconds. Primary judgments used 784.1 seconds of summed call latency.
The triggered high-effort judgments used 984.8 seconds.

The three teaching aids total 9,227 bytes. The five oracle packets total
66,952 bytes. Artifact work included deterministic 40/40 rule coverage, two
independent material-review passes, four execution/schema probes, and one
repair cycle. Monetary cost was not reported by the selected transports.
Resource data did not change the quality ranking.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Wrong hold on age-62 bonus | Gemini RB-10 VALL | Exact “any system may favor” text was in oracle and rules; casebook said elderly-only use was not analogous | Verifier correctly marked the draft contradicted, then invented an unsupported integrated-feature exception | Revision copied the exception | V was correct; VALL became incorrect | Missing law is contradicted | **Verified treatment-caused reasoning/correction failure** |
| Intended-recipient omission | All Luna RB-09 arms; Gemini VP | Exact rule was in oracle; rules aid also stated it | Relevant ledgers did not recover it | Final answers omitted it | For Gemini, V correct → VP not addressed; for Luna, all arms omitted | Packet absence explains Gemini VP only, not Luna VALL | **Verified extraction and draft-anchoring failure** |
| Fraud/credit governance omission | Gemini RB-08 VR | Oracle covered the law; casebook contained the operational lesson; rules-only arm did not | VR ledger focused on effects test and notice correction | Final omitted separate dual-use governance | V partial → VR not addressed | Pure legal error contradicted; this is control coverage | **Verified packet/attention coverage loss** |
| Legal duties stated as controls, or controls stated as duties | Several Gemini cells | Materials repeatedly required separation | Some ledgers corrected this; others added unsupported legal prerequisites | Scores fell mainly in accuracy and traceability | Occurred across arms, more costly in dense packets | Missing authority contradicted | **Supported classification/overcorrection failure** |
| Incomplete exact rule elements | RB-07 and RB-10 across arms | Exact component and scoring elements were present | Ledgers often recovered some, not all, elements | Mostly partial checklist items | No one aid eliminated the pattern | Checklist defect not found | **Verified completeness failure; cause remains mixed** |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| VALL is the universal best packet | First pooled and top two for each model | Won some matters | Fifth/fourth pooled; below top two by model; one direct error | **Falsified** |
| Materials were missing or sloppy | Errors track absent or conflicting authority | None after repair | 40/40 coverage, independent pass, and exact error rules present | **Contradicted for the material error** |
| Packet preference is model-specific | Luna and Gemini have different stable leaders | Both judges: Luna VR, Gemini VP | One candidate realization per cell | **Supported hunch, not proved** |
| Combined aids dilute attention | VALL loses to single aids and causes losses | Low rank, high variance, direct error | VALL won several matters | **Supported on this set, not universal** |
| Process structure is the main Gemini gain | VP leads Gemini and beats V in matched cells | Both judges select Gemini VP | Coverage remains below VC | **Supported for Gemini** |
| Rules are the main Luna gain | VR leads Luna | Both judges select Luna VR | VC is close under second judge | **Supported for Luna** |
| Judge preference drives the pooled winner | Top pooled order changes under a fresh judge | VP primary; VC second by 0.025 | Model leaders and main VALL error remain stable | **Supported for pooled order only** |

## Where the method went wrong

- The initial independent material review found a missing RB-10 provision and
  overbroad prompt language. Both were repaired before freeze. The second
  review passed. No candidate saw the failed materials.
- One Gemini network call failed and was retried under the frozen rule. This
  did not change the input or replace a usable answer.
- The verifier is not a reliable correctness gate. It can identify the right
  rule and still write an unsupported correction. The final revision can then
  follow that bad correction.
- A five-way judge can rank close answers differently. The independent judge
  changed the pooled top order. This limits claims based on a few tenths of a
  point.

## Limits

- Five new Regulation B matters, two candidate models, and one candidate
  realization per model-question cell.
- Both judges are the same Sol model at different effort levels.
- Answers used question-specific current CFPB authority and do not test open
  research, other law, or missing-source behavior.
- Scores are near the top of the scale. Small raw differences are sensitive
  to judge wording and one material answer error.
- The 14-matter synthesis combines separate experiments. It is useful for a
  cumulative hunch, not a causal estimate across one uniform population.

## Next step

Do not promote VALL. Treat VR as the narrow cumulative observed leader and the
Luna-VR/Gemini-VP split as the new working hypothesis.

The smallest next contrast is a fresh question set with all five existing
arms plus one `VRP` arm containing rules and playbook but no casebook. This
tests whether a generic rules-plus-process packet keeps Luna's rule precision
and Gemini's process gain without VALL's analogy load. Support requires VRP to
lead or remain top two for both models without a treatment-caused material
error. Falsify it if the Luna-VR/Gemini-VP split repeats or VRP causes the same
correction and attention losses. Do not build model-specific application
routing before that replication.
