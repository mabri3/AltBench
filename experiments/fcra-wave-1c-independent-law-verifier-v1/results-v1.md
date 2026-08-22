# Wave 1C independent-law verifier instruction — Results, Version 1

Status: **complete; does not advance**

## Decision

Statement A is the observed five-question aggregate leader at `92.170`, versus
control at `91.460`. It does not advance. Its combined-law mean was effectively
flat (`+0.067`), it lost two of three combined matters, and it caused material
legal errors on denial and account. It did not harm the two single-law safety
questions. Do not promote Statement A, add Statement B, or change the app.

## Integrity

- Candidate: `chatgpt / gpt-5.6-luna / medium`; judge:
  `chatgpt / gpt-5.6-sol / medium`.
- The no-call gate passed source coverage, identical candidate/judge
  authority, stored-control message and answer hashes, Statement-A-only prompt
  diff, revision-template parity, balanced labels, and the 21-call schedule.
- `16/16` new candidate calls and `5/5` judgments completed on attempt 1.
- All outputs were usable. There were no retries or protocol deviations.

## Absolute quality

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Statement A | **92.170** | **91.4** | **93.2** | 91.0 | 92.6 | 93.6 |
| Control | 91.460 | 90.6 | 89.8 | **92.2** | **93.4** | **93.8** |

Statement A gained `+3.4` coverage points and `+0.8` accuracy points. It lost
`1.2` usefulness points, `0.8` source-support points, and `0.2` communication
points. It recovered `0.710` points of the control's `8.540` headroom.

## Per-question results

| Question | Control | Statement A | Delta |
|---|---:|---:|---:|
| W1C-DENIAL | **94.750** | 88.250 | -6.500 |
| W1C-COUNTEROFFER | 81.350 | **90.650** | +9.300 |
| W1C-ACCOUNT | **91.650** | 89.050 | -2.600 |
| RB-02 | 95.850 | **96.000** | +0.150 |
| FCRA-AN-01 | 93.700 | **96.900** | +3.200 |

Combined-law means were `89.250` control and `89.317` Statement A, a
`+0.067` change. Single-law means were `94.775` and `96.450`, a `+1.675`
change. Across five pairs, three were positive and two negative. Mean delta was
`+0.710`; sample SD was `5.984`.

## Required items and guards

Control had 29 correct, 5 partial, 1 incorrect, and 1 not-addressed item.
Statement A had 28 correct and 8 partial items. Statement A passed all 18
guards; control passed 17 and breached the account permissible-purpose guard.

Statement A repaired the counteroffer FCRA result and improved FCRA-AN-01
permissible-purpose and causation preservation. It lost three correct items to
partial status. The losses include reopening fixed denial facts and adding
unsupported account conclusions.

## Cause analysis

- **Verified:** On denial, the treatment verifier reopened fixed causation and
  the final preserved it. This is verifier application error, not transfer
  loss or missing authority.
- **Verified:** On counteroffer, the treatment verifier found the independent
  branch and the final reached the correct § 615(a) result. The answer still
  failed to name the branch and changed acceptance into acceptance and use.
- **Verified:** On account, the treatment verifier selected the wrong
  permissible-purpose branch. The final preserved it and added unsupported
  electronic Regulation B delivery. This is verifier application plus new
  final content, not a missing-source defect.
- **Verified:** Both single-law answers avoided material treatment harm.
- **Contradicted:** The unchanged revision was not the main cause of the
  treatment's material losses. No correct treatment verifier conclusion was
  later dropped on the material changed items.

## Resources

The run used 16 new Luna calls, three reused combined control finals, and five
Sol calls. Summed candidate latency was `420.287` seconds. Summed judge latency
was `252.536` seconds. New revision outputs contained 2,680 words. Providers
reported no token or monetary-cost totals. Resources did not change the legal-
quality decision.

## Limits

This is one Luna sample per matter and one Sol judgment per pair. It is a
directional mechanism probe, not consistency evidence. Judge calibration can
move reused controls, so only within-call deltas support causal comparison.

## Next step

Park Statement A. Do not run Statement B: the material errors began in the
verifier, not at revision transfer. If another experiment is authorized, the
smallest discriminating contrast is a question-specific verifier guide for the
denial causation and account permissible-purpose branches. A repair must fix
those branches without losing the counteroffer gain or single-law safety. Do
not add VALL, Gemini, routing, repetitions, or application work in this record.
