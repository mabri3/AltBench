# Oracle Rules-Plus-Playbook Replication — Results, Version 1

Status: **complete**

## Decision

`oracle:VRP` is the observed quality leader on this fresh test. It scored
`93.460`, ranked first for Luna and Gemini, led four of five pooled quality
dimensions, and passed the material-error gate. VALL was second at `92.825`
and led communication.

This supports VRP as the new working hypothesis for another fresh replication.
It does not yet establish a stable universal winner or authorize application
integration, routing, or a default. The result has ten new model-question
cells. The older five-arm record has 28 legacy cells and did not include VRP.

## Integrity

- Candidate calls: `130/130` usable outputs: 10 drafts, 60 claim ledgers, and
  60 revisions.
- Primary judgments: `10/10` complete with blind six-way Sol Medium.
- Provider errors: zero. Retries: zero.
- Trigger judge: not run. The pooled top-two gap was `0.635`, above the frozen
  `0.5` trigger.
- Models: `chatgpt/gpt-5.6-luna` Medium and
  `antigravity/gemini-3.7-flash-medium` Medium.
- Judge: `chatgpt/gpt-5.6-sol` Medium in a neutral temporary directory.
- Material gate: deterministic validation passed; `40/40` items and `5/5`
  guards mapped to exact candidate-visible authority. Independent review
  attempt 8 passed the exact frozen package.
- Model and schema probes: Luna, Gemini, Sol Medium, and Sol High all passed.
- Frozen artifact hashes matched before execution and at final verification.
- Gemini produced four double-wrapped verifier JSON outputs. They were
  preserved and unwrapped once under the frozen usable-output rule. The cells
  were RB-12 VALL, RB-14 V, RB-15 VP, and RB-18 VR. Luna had no wrapper
  deviation.
- No cell is missing. No answer was replaced because of answer quality.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Pooled rank | VRP first | VRP first at 93.460 | Pass |
| Luna rank | VRP top two | VRP first at 94.730 | Pass |
| Gemini rank | VRP top two | VRP first at 92.190 | Pass |
| Repeated material error | No same-type VRP-caused material error in 2+ cells | No VRP incorrect item or critical breach | Pass |
| Trigger judge | Run only if pooled top-two gap ≤ 0.5 | Gap 0.635 | Not triggered |

## Absolute pooled quality

| Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | VRP | **93.460** | **93.8** | **92.1** | **93.6** | **94.9** | 93.4 |
| 2 | VALL | 92.825 | 92.9 | 91.3 | 92.5 | 94.8 | **94.1** |
| 3 | VR | 92.565 | 93.1 | 91.1 | 92.4 | 93.6 | 93.4 |
| 4 | VP | 92.080 | 91.9 | 90.8 | 92.2 | 93.8 | 93.0 |
| 5 | V | 91.920 | 92.6 | 89.7 | 91.6 | 93.9 | 93.1 |
| 6 | VC | 91.740 | 91.8 | 90.1 | 91.6 | 93.9 | 92.7 |

VRP led the pooled aggregate and four of five pooled dimensions. VALL had the
best communication score, but VRP exceeded it on the four more heavily
weighted dimensions. Coverage was the weakest dimension for every arm.

## Full comparison by model

### Luna

| Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | VRP | **94.730** | 94.8 | **93.8** | **95.0** | 95.6 | 95.0 |
| 2 | VC | 94.720 | **95.2** | 93.2 | **95.0** | **96.0** | 94.6 |
| 3 | VALL | 94.120 | 94.4 | 92.4 | 94.2 | 95.2 | **95.8** |
| 4 | VR | 93.520 | 94.8 | 91.0 | 94.2 | 93.4 | 94.8 |
| 5 | V | 93.290 | 94.2 | 90.8 | 93.6 | 94.6 | 94.2 |
| 6 | VP | 92.650 | 92.6 | 91.2 | 93.0 | 93.8 | 94.0 |

VRP beat Luna VC by only `0.010`. It led Luna coverage and tied for best
usefulness. VC led accuracy and source support. VALL led communication. The
Luna result is therefore a very close aggregate win, not a clean sweep.

### Gemini

| Rank | Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | VRP | **92.190** | **92.8** | 90.4 | **92.2** | 94.2 | 91.8 |
| 2 | VR | 91.610 | 91.4 | **91.2** | 90.6 | 93.8 | 92.0 |
| 3 | VALL | 91.530 | 91.4 | 90.2 | 90.8 | **94.4** | **92.4** |
| 4 | VP | 91.510 | 91.2 | 90.4 | 91.4 | 93.8 | 92.0 |
| 5 | V | 90.550 | 91.0 | 88.6 | 89.6 | 93.2 | 92.0 |
| 6 | VC | 88.760 | 88.4 | 87.0 | 88.2 | 91.8 | 90.8 |

VRP led Gemini aggregate, accuracy, and usefulness. VALL was 0.2 higher on
source support and 0.6 higher on communication. VR was 0.8 higher on coverage.
VC was last and contained the experiment's only incorrect required item.

## Consistency by matter

| Matter | Winner | Winner score | VRP rank | VRP score | Main finding |
|---|---|---:|---:|---:|---|
| RB-12 | VRP | 86.950 | 1 | 86.950 | VRP best handled the self-test launch question, but this remained the weakest matter. |
| RB-14 | VALL | 92.800 | 4 | 90.725 | Fixed-fact calibration separated the arms. |
| RB-15 | VALL | 95.450 | 2 | 93.975 | Core direct-treatment result was stable. |
| RB-18 | V | 99.125 | 2 | 98.325 | Aids added little at the high ceiling and sometimes broadened the collection rule. |
| RB-19 | VALL | 97.500 | 2 | 97.325 | All arms were strong; VRP was 0.175 behind. |

VRP was top two on four of five matters. The frozen gate did not require a top
two rank for every matter. The RB-14 fourth-place result is a real limit and
argues for another replication.

## Paired causal contrasts

Each contrast uses the same ten model-question cells. The intervals are rough
normal approximations. With only ten cells, they show uncertainty and are not
formal proof.

| Contrast | Mean delta | Approx. 95% interval | Positive | Zero | Negative | Headroom recovered |
|---|---:|---:|---:|---:|---:|---:|
| VRP − V | +1.540 | +0.003 to +3.077 | 6 | 0 | 4 | 19.1% of V's 8.080 points |
| VRP − VR | +0.895 | −0.723 to +2.513 | 6 | 1 | 3 | 12.0% of VR's 7.435 points |
| VRP − VP | +1.380 | −0.203 to +2.963 | 8 | 0 | 2 | 17.4% of VP's 7.920 points |
| VALL − VRP | −0.635 | −2.520 to +1.250 | 4 | 0 | 6 | VALL recovered less headroom |

The direction supports a combined rules-plus-playbook effect. Only VRP−V has
an approximate interval that stays above zero, and only narrowly. The small
sample does not isolate a stable interaction with high confidence.

## Required items and errors

| Arm | Correct | Partial | Not addressed | Incorrect |
|---|---:|---:|---:|---:|
| V | 62 | 15 | 3 | 0 |
| VR | 60 | 17 | 3 | 0 |
| VC | 58 | 19 | 2 | 1 |
| VP | 60 | 19 | 1 | 0 |
| VRP | **63** | 15 | 2 | **0** |
| VALL | 61 | 17 | 2 | 0 |

Against V, VRP changed two partial items and one missing item to correct. It
changed two correct items to partial. It made no item incorrect and removed no
item completely.

The only incorrect item was Gemini RB-14 VC. The answer said the fixed facts
“expressly negate” intentional proxy design or use. The facts only say that
current evidence does not show it. This was a treatment-associated move from
V partial to VC incorrect. It supports an analogy-anchoring risk in that cell.

## Resource measurements

Resource facts are reported separately from legal quality. The protocol did
not define a valid cost-quality tradeoff rule.

| Measure | Luna | Gemini | Notes |
|---|---:|---:|---|
| Candidate calls | 65 | 65 | 5 drafts, 30 ledgers, 30 revisions per model |
| Summed candidate-call latency | 1,258,092 ms | 1,231,136 ms | Sum of call times, not elapsed wall time |
| All-stage words | 28,893 | 40,064 | Draft, ledger, and revision outputs |
| Schema-valid outputs | 65 | 61 | Four Gemini outputs needed one wrapper unwrap |
| Reported input tokens | unavailable | 1,845,929 | Luna adapter did not report tokens |
| Reported output tokens | unavailable | 246,168 | Gemini includes 141,473 reasoning-output tokens |
| Reported total tokens | unavailable | 2,092,097 | Gemini also reported 582,467 cached input tokens |
| Primary judge calls | 5 | 5 | Judge grouping follows candidate-model cells |
| Summed judge latency | 389,574 ms | 438,121 ms | Token use unavailable |

Other measurements:

- Final revision words: `22,135` across 60 answers.
- Clean plus oracle source text: `171,514` bytes.
- Aid size: rules 498 words, casebook 290 words, playbook 226 words.
- Material-development review: eight independent review attempts across
  revisions; five required repair and final attempt 8 passed. Repairs included
  omitted current text, current-branch wording, fixed-fact clarity, aid
  leakage, evaluator assembly, and source-map corrections.
- Monetary cost: unavailable from the provider records.
- Maintenance and dependency delta: not measured. No application mechanism
  was added.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Advance corrective plan stated as law | Several RB-12 cells, mainly Gemini V/VC/VP/VALL | Complete § 1002.15 text | Ledgers often corrected the trigger but some revisions retained a pre-launch requirement | Answer turned prudent planning into a legal condition | VRP won RB-12 and was better calibrated | Missing authority | Verified answer-application error; missing-material cause contradicted |
| Intentional proxy fact overstated | Gemini RB-14, strongest in VC | Exact fixed fact and Comment 6(a)-2 present | VC ledger called the stronger fact supported | VC final said facts “expressly negate” intent | VC was last for Gemini; V was partial on the item | Judge severity choice | Verified fixed-fact calibration error; casebook contribution plausible |
| Detail omitted during revision | Luna and Gemini RB-12 VRP | Exact rules present | Topic and authority were available | One form detail and one inquiry-list detail became partial | VRP still improved 3 items and lost 2 | Word limit and attention | Verified omission; specific mechanism not proved |
| Collection rule stated too broadly | Several Gemini RB-18 aided cells | Packet supplied the exact § 1002.8 branch used for scoring | Aids stressed branch selection | Finals sometimes broadened no-exception into no-collection | V won RB-18 | Incomplete broader § 1002.5 context | Verified overbreadth; precise cause uncertain |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Generic VRP is the best fresh configuration | First pooled, top two in each model, no repeated material error | First pooled and for both models; four of five pooled dimensions lead; 63 correct and 0 incorrect items | Luna margin over VC was 0.010; VRP was fourth on RB-14 | Supported as working hypothesis |
| Rules alone are sufficient | VR matches or beats VRP | VR was second for Gemini and older legacy evidence favored VR | VRP beat VR by 0.895 pooled and ranked above it for both models | Weakened on this set |
| Playbook alone is sufficient | VP matches or beats VRP | VP won Gemini RB-14 | VRP beat VP by 1.380 and in 8/10 cells | Weakened |
| Casebook adds necessary value | VC or VALL beats no-casebook VRP | Luna VC was only 0.010 behind VRP; VALL won three matters | VC was last pooled and for Gemini; VALL trailed VRP; only incorrect item was VC | Not supported as a generic addition |
| Best packet must be model-specific | Different arms lead Luna and Gemini | Earlier replication selected Luna VR and Gemini VP | VRP ranked first for both models here | Weakened, not falsified |
| Missing materials explain current errors | Scored errors map to absent candidate authority | None in the final frozen package | 40/40 items and 5/5 guards had exact authority; final independent review passed | Contradicted for this run |

## Historical synthesis

The older 14-matter, 28-cell record for the five legacy arms ranked VR first at
`95.248`, then VP `95.107`, VALL `95.029`, VC `94.957`, and V `94.839`.

If the ten new cells are added only to those same five arms as a descriptive
check, the 38-cell means are VR `94.542`, VALL `94.449`, VP `94.310`, VC
`94.110`, and V `94.071`. VR remains the narrow legacy-arm leader.

VRP has only the ten new cells. It is therefore not valid to rank its `93.460`
directly against the 38-cell legacy means as if the exposure were equal. The
proper conclusion is narrower: VRP won the fresh matched six-arm replication,
while VR remains the narrow leader in the longer legacy-only record.

## Where the method went wrong

The pre-call gate found material problems before execution. It needed multiple
repairs for omitted current rules, old or incomplete branch framing,
question-fact clarity, aid examples that were too close to the answer, and an
evaluator assembly that initially dropped critical guards. These were fixed
before freezing, so they do not invalidate the run. They do show that packet
creation needs independent review and exact hash checks.

During execution, Gemini returned four nonstandard JSON wrappers. The runner
preserved the text and unwrapped it once. This was a recorded wrapper deviation,
not a missing answer or legal-quality failure.

The main measurement limit is one primary judge realization per cell. The
frozen second judge did not trigger because the pooled gap was 0.635. The Luna
VRP-VC gap was only 0.010, so that model-specific order is especially fragile.

## Limits

- Five Regulation B matters and two models are a small target population.
- Each model-question-arm answer has one stochastic realization.
- One Sol Medium judgment scored each six-answer cell.
- The matters use narrow oracle packets. The result does not establish the
  same ranking for clean statutes, incomplete materials, live research, other
  legal domains, or unseen model families.
- Three matters had high scores and limited remaining headroom. RB-12 drove a
  large part of the separable gain.
- Approximate confidence intervals are unstable at ten cells.
- No lawyer quality rating was collected.
- Provider cost and Luna token data were unavailable.

## Next step

Run one more fresh five-matter oracle replication with Luna and Gemini and the
same six arms. Keep the packet-making gate unchanged. Include one self-test
matter and four different current Regulation B branches so the result does not
depend on RB-12.

Support VRP as a stable general candidate if it is again first pooled, top two
for both models, and has no repeated treatment-caused material error. Falsify
or narrow it if it falls below top two for either model, repeats a material
error type, or its gain is confined to self-test questions.

Do not build model-specific routing, add application integration, or repeat
these same five matters. The next test should measure transfer, not memorize
this result.
