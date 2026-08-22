# Oracle Packet Candidate Repeat Stability — Results, Version 1

Status: **complete**

## Decision

The registered packet-by-rule-pattern stability hypothesis failed. None of the
four prior stable matter winners stayed first or within `0.5` points of first
in both new repetitions. The rule required at least three of four matters.

The fresh pooled quality leader is `oracle:VC` at `95.200`. It is not a stable
universal winner. `oracle:V` wins repetition 2. `oracle:VALL` wins repetition
3. Luna favors VC, while Gemini favors V. No arm is top two in both repetitions
and for both models.

The best supported conclusion is a close top cluster, not a packet winner.
Across R1, R2, and R3, VALL, VC, and VRP are separated by only `0.080` points.
The experimental result alone does not prove a packet default or routing rule.

## Subsequent operating decision

On `2026-08-20`, the user selected `oracle:VALL` as the operating packet for
future work. This is a deliberate simplification decision, not a claim that
VALL is the statistically proven quality winner. VALL stays in the `0.080`-
point R1-R3 top cluster and keeps the rules summary, casebook, and playbook
available for later use.

Stop separate V, VR, VC, VP, VRP, and VALL packet tournaments unless a new
material failure or a different legal-work population gives a specific reason
to reopen them. This decision uses the narrow question-specific oracle
authority. It does not select the clean-statute source dose.

## Integrity

- Materials: `22/22` reused files matched the prior valid package byte for
  byte. Inherited coverage remained `40/40` required items and `5/5` critical
  guards. The prior independent material review had no finding.
- Preflight: the exact Luna Medium, Gemini 3.7 Flash Medium, and Sol Medium
  endpoint and schema probes passed on the first attempt.
- Candidate execution: `260/260` usable outputs. There were no provider errors
  and no retries. Eight Gemini verifier outputs used a nested wrapper. Their
  usable text was preserved under the frozen rule.
- Evaluation: `20/20` blind six-way judgments by one Sol Medium judge. There
  was no second judge, Sol High, Opus, DeepSeek, or other judge call.
- Freeze: `2026-08-20T05:19:15.291550Z`. Schedules, models, prompts, inputs,
  label maps, and expected calls were frozen before execution.
- Analysis integrity: valid, with no missing cell. `analysis-v1.json` SHA-256
  is `a4eafb733176268b1e5b2241f360e3fa17e74697a1ee674546aa1bf2cf6a7467`.
- Process deviation: the analysis script was written after freeze. It reads
  only frozen outputs and does not affect treatment or judgment. Its SHA-256 is
  `412fae75975d27bf0b5e6aea040d003a715698f66d9b1908625eb4ef3f7a831a`.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Prior matter winner recurrence | Prior winner first or within `0.5` in R2 and R3 for at least 3 of 4 stable matters | `0/4` | Fail |
| Generic repeatable leader | Top two in each repetition and each model, with no repeated material error | No arm qualifies | Fail |
| Critical guards | No prohibited conclusion | `0` breaches in `120` answers | Pass |
| Execution integrity | `260` candidates and `20` single-judge cells | Complete; no provider failure or retry | Pass |

## Fresh absolute quality ranking

Scores use the frozen weights: accuracy `30%`, coverage `25%`, usefulness
`20%`, source support `15%`, and communication `10%`. Each row has `20`
model-question-repetition cells.

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| VC | **95.200** | 95.900 | **92.650** | **96.350** | **96.350** | 95.450 |
| VRP | 95.062 | **96.150** | 92.200 | 95.900 | 96.250 | **95.500** |
| VALL | 94.895 | 95.950 | 91.900 | 96.000 | 95.900 | **95.500** |
| V | 94.617 | 95.400 | 92.050 | 95.600 | 95.800 | 94.950 |
| VP | 94.237 | 95.150 | 91.150 | 95.150 | 95.600 | 95.350 |
| VR | 93.785 | 94.450 | 90.450 | 95.450 | 94.950 | 95.050 |

VC leads the fresh aggregate, coverage, usefulness, and source support. VRP
leads accuracy. VRP and VALL tie for communication. The pooled spread from
first to third is only `0.305` points.

## Repetition and model consistency

### Repetition rank

| Rank | R2 | Score | R3 | Score |
|---:|---|---:|---|---:|
| 1 | V | **95.930** | VALL | **94.850** |
| 2 | VC | 95.600 | VC | 94.800 |
| 3 | VRP | 95.370 | VRP | 94.755 |
| 4 | VALL | 94.940 | VP | 94.310 |
| 5 | VP | 94.165 | VR | 93.480 |
| 6 | VR | 94.090 | V | 93.305 |

V changes by `-2.625` points between repetitions. VALL changes by only
`-0.090`, but moves from fourth to first because the other arms also move.

### Fresh model rank

| Rank | Luna | Score | Gemini | Score |
|---:|---|---:|---|---:|
| 1 | VC | **96.410** | V | **94.600** |
| 2 | VALL | 95.770 | VRP | 94.535 |
| 3 | VRP | 95.590 | VALL | 94.020 |
| 4 | VP | 95.100 | VC | 93.990 |
| 5 | V | 94.635 | VR | 93.880 |
| 6 | VR | 93.690 | VP | 93.375 |

The broad model interaction remains. Luna favors context-aided arms, especially
VC. Gemini's fresh leader is V, but V is only `0.065` above VRP. The exact
winners also change by repetition. This does not support packet routing.

### Prior matter winner recurrence

| Matter | R1 winner | R2 winner | R1 winner gap | R3 winner | R1 winner gap | Qualifies both? |
|---|---|---|---:|---|---:|---|
| RB-21 | VR | VALL | 4.600 | VRP | 2.650 | No |
| RB-23 | VRP | V | 1.425 | VC | 1.475 | No |
| RB-24 | VP | V | 0.550 | VALL | 1.425 | No |
| RB-25 | VC | VP | 0.650 | VALL | 0.350 | No |

Every matter has a different winner in R2 and R3. The earlier apparent
packet-by-rule-pattern mapping does not survive candidate resampling.

## Paired causal contrasts

Each contrast has `20` paired cells. Confidence intervals are descriptive
bootstrap intervals from the frozen analysis.

| Contrast | Mean delta | 95% interval | Positive / tie / negative |
|---|---:|---:|---:|
| VR − V | -0.833 | [-2.069, 0.404] | 7 / 0 / 13 |
| VC − V | +0.582 | [-0.483, 1.648] | 12 / 0 / 8 |
| VP − V | -0.380 | [-1.799, 1.039] | 9 / 0 / 11 |
| VRP − V | +0.445 | [-0.593, 1.483] | 12 / 0 / 8 |
| VALL − V | +0.277 | [-1.134, 1.689] | 12 / 0 / 8 |
| VRP − VR | **+1.277** | **[0.406, 2.149]** | 12 / 2 / 6 |
| VALL − VRP | -0.167 | [-1.005, 0.670] | 10 / 1 / 9 |

Only VRP minus VR excludes zero. No aided arm has a stable positive contrast
over V. The quality ceiling is high, but the observed arm movement is larger
than the gaps among the pooled leaders.

## Required items and critical errors

Each arm has `160` item judgments.

| Arm | Correct | Partial | Incorrect | Not addressed |
|---|---:|---:|---:|---:|
| V | 126 | 29 | 0 | 5 |
| VR | 123 | 31 | 0 | 6 |
| VC | 127 | 28 | 0 | 5 |
| VP | 122 | 34 | 0 | 4 |
| VRP | **129** | **25** | 0 | 6 |
| VALL | 125 | 30 | 0 | 5 |

Across the five aided arms versus V, there were `36` partial-to-correct and
`5` not-addressed-to-correct transitions. There were also `42`
correct-to-partial and `3` correct-to-not-addressed transitions. Manual review
found that these `45` losses were omissions or calibration defects, not direct
wrong-bottom-line errors. No item was marked incorrect. No critical guard was
breached.

The recurring loss categories were:

- missing one branch or exception, such as the timely-response branch after an
  incompleteness notice;
- omitting a secondary point, such as the valuation-cost reimbursement rule or
  the separate day-2 notice finding;
- incomplete qualification or scope analysis in the self-test matter;
- turning optional examples, such as training, discipline, or a lookback, into
  legal duties;
- imprecise wording about spouse information, waiver form, or explanatory
  marital-status labels.

## Resource measurements

Resource data is separate from legal quality. It did not change the rank.

| Lane | Candidate calls | Candidate words | Candidate latency, summed | Judge calls | Judge latency, summed | Reported tokens |
|---|---:|---:|---:|---:|---:|---:|
| R2 Luna | 65 | 24,218 | 1,200.1 s | 5 | 511.8 s | unavailable |
| R2 Gemini | 65 | 36,654 | 1,142.6 s | 5 | 384.5 s | 1,838,149 |
| R3 Luna | 65 | 25,258 | 1,217.0 s | 5 | 463.1 s | unavailable |
| R3 Gemini | 65 | 33,657 | 1,163.8 s | 5 | 453.3 s | 1,789,050 |
| **Total** | **260** | **119,787** | **4,723.5 s** | **20** | **1,812.8 s** | **3,627,199 Gemini tokens** |

Gemini reported `3,209,294` input tokens, `417,905` output tokens, `248,011`
reasoning-output tokens, and `982,781` cached-input tokens. Luna did not report
tokens. Monetary cost was unavailable. Material-development effort was small
because exact reviewed artifacts were reused. Manual review covered all `120`
final answers and all `20` judgments.

## What caused the answer differences

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Prior matter winner does not repeat | All four registered matters | Complete and hash-identical | Each repetition began with a fresh shared draft; verifier ledgers differed with the generated text | Every matter changed winner between R2 and R3 | Prior winner missed the `0.5` limit in all four matters | Single-judge call variation is not isolated | Verified end-to-end instability; candidate generation is supported, exact share unknown |
| Optional control becomes a legal duty | Mainly Gemini RB-21 | Exact rule and aids distinguish examples from duties | Verifiers sometimes selected training, discipline, branch-wide action, or audits as mandatory | Revisions repeated the stronger wording | Large R2/R3 changes include Gemini RB-21 VALL `-8.0` | Judge severity can change the numeric size | Supported candidate calibration failure |
| Required branch or exception is omitted | RB-23, RB-24, RB-25 across arms | Exact branch was present | Ledgers often focused on the main answer and shortened secondary branches | `45` correct-to-lower transitions; zero incorrect items | Arm gains and losses were mixed | Attention, compression, and draft anchoring overlap | Supported output-selection failure; exact mechanism mixed |
| One arm jumps without input change | Luna RB-24 VALL | Same frozen arm materials | Fresh draft and fresh verifier/revision text | Score changed `91.2` to `99.2`; R3 covered all checklist items | Same model, matter, and arm across repetitions | Judge-call noise remains possible | Verified outcome variation; candidate contribution directly visible |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Packet value is stable by rule pattern | Prior matter winners repeat within `0.5` in both new runs for at least 3 of 4 matters | None qualifies | `0/4`; every matter changed winner between R2 and R3 | Falsified under the registered rule |
| One generic packet is repeatably best | One arm is top two in both repetitions and both models | VC is second in both pooled repetitions; VRP is close | VC is fourth for Gemini; no arm satisfies all four rank checks | Not supported |
| Candidate generation drives much of the rank movement | Same frozen inputs produce visibly different omissions, duty calibration, and scores | Large matched changes: VALL `+8.0` on Luna RB-24 and `-8.0` on Gemini RB-21; final text defects differ | One fresh judge call also occurs per cell | Supported, but not fully isolated |
| Missing materials caused the losses | Losses align with absent law | None | `22/22` exact reuse, `40/40` items, `5/5` guards, and the omitted rules are present | Contradicted |
| The top three form a high-quality cluster | VALL, VC, and VRP remain close over R1-R3 | Combined scores are `94.878`, `94.823`, and `94.798` | Exact order changes by repetition and model | Supported descriptively |

Verified observation: the full end-to-end process is unstable at the arm and
matter-winner level. Supported cause: candidate generation changes which
secondary rules survive and how legal duties are calibrated. Plausible cause:
fresh-draft anchoring and compression in the final revision. Unknown: how much
of each numeric swing comes from the single judge's call-to-call variation.

## Where the method went wrong

The earlier result treated one candidate realization per cell as enough to
infer a matter-specific packet winner. This repeat test shows that assumption
was not valid. The method also uses one fresh judgment call for each fresh
answer set. It therefore measures end-to-end repeatability, but it does not
fully separate candidate generation variance from judge call variance.

The post-freeze analysis script is a small reproducibility defect. It did not
change any experimental input or score. Future runs must freeze the analyzer
before execution.

## Limits

- Five Regulation B matters, two candidate models, two fresh repetitions, and
  one judge configuration.
- Only one judgment call per answer set. This follows the user's token-saving
  direction, but it does not measure judge repeatability.
- The materials are complete for these fixed matters. This result does not
  prove performance on other laws or facts.
- High scores leave limited headroom. Small rank gaps are especially sensitive
  to omissions and call variation.
- R1-R3 uses the same Sol Medium configuration, but the judge calls are not the
  same random realization.

## Superseded proposed next step

Do not run another packet tournament first. The smallest useful next test is a
variance-decomposition test on two representative matters: RB-21, where duty
calibration varies, and RB-24, where checklist completeness varies. Freeze a
small set of candidate answers, then rejudge those exact answers several times
with the same Sol Medium judge. Separately generate several fresh candidate
answers and judge each once. This will estimate candidate variance and judge
variance without changing code or rebuilding materials.

Support: candidate variance is larger if repeated judgments of one frozen
answer stay close while fresh candidate answers move materially. Falsification:
repeated judgments of the same frozen answer move as much as fresh candidates.
Do not build packet routing or change an application default before this cause
is separated.

The user superseded this proposal on `2026-08-20`. Do not run the variance test
as the next packet-selection experiment. Use oracle VALL and move to product or
lawyer learning. Reopen packet comparison only for a new, specific failure or
population.
