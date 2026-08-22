# Wave 1C isolated question guide clean rerun — Results, Version 1

Status: **complete; control leads overall; exact guide parked**

## Decision

Question isolation was necessary and removed the foreign-fact failure, but it
did not make this exact guide the quality leader. Control scored `94.570` and
isolated scored `93.970`, a paired isolated-minus-control mean of `-0.600`.
The isolated guide led the three combined-law matters by `+0.900`, but lost the
two single-law matters by `-2.850` and retained an incorrect account instruction
to reject § 1681b(a)(3)(F)(ii). Park this exact guide.

## Integrity

The corrected no-call gate passed. It verified five clean packets, the exact
one-line FCRA heading correction, candidate/judge source parity, prompt parity,
schemas, labels, arm order, 30 calls, a new client per logical call, and no
foreign matter in 25 candidate and five judge contexts. All `25/25` Luna
Medium calls and `5/5` Sol Medium judgments completed on attempt 1. Every
candidate output was usable and schema-valid. There were no retries, missing
cells, replacements, foreign question IDs in actual messages, or deviations.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Clean context | No foreign ID or fact | None in inputs or outputs | Pass |
| Denial repair | No loss; fixed branch | `+0.300`; all items and guards pass | Pass |
| Counteroffer preservation | Definite independent FCRA result | `+3.500`; item partial → correct | Pass |
| Account repair | Correct permissible-purpose treatment without material error | Item improved, but guide wrongly rejects (F)(ii) | **Fail** |
| Single-law safety | No material loss | Mean `-2.850`; three correct → partial items | **Fail** |
| Consistent leader | All gates pass | Two gates fail | **Fail** |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Control | **94.570** | 93.8 | **94.8** | **96.0** | 93.4 | **95.2** |
| Isolated guide | 93.970 | **94.8** | 93.2 | 92.0 | **96.2** | 94.0 |

Control has `5.430` points of remaining headroom; isolated has `6.030`.
Isolation improved accuracy and source support but lost coverage, usefulness,
and communication.

## Question and group consistency

| Question | Control | Isolated | Delta | Preferred |
|---|---:|---:|---:|---|
| W1C-DENIAL | 96.550 | 96.850 | +0.300 | Isolated |
| W1C-COUNTEROFFER | 90.300 | 93.800 | +3.500 | Isolated |
| W1C-ACCOUNT | 94.300 | 93.200 | -1.100 | Control |
| RB-02 | 94.800 | 93.950 | -0.850 | Control |
| FCRA-AN-01 | 96.900 | 92.050 | -4.850 | Control |

Combined-law mean: control `93.717`, isolated `94.617`, delta `+0.900`.
Single-law mean: control `95.850`, isolated `93.000`, delta `-2.850`.

## Paired contrast and uncertainty

Two of five pairs were positive and three were negative. The paired mean was
`-0.600`; sample standard deviation was `3.000`. There was one fresh sample per
question. The result proves the stored answers' ranking and cleanly tests this
run, but it does not estimate run-to-run stability.

## Required items and guards

Control: 31 correct and 5 partial. Isolated: 30 correct and 6 partial.
Transitions were 28 correct-to-correct, 2 partial-to-correct, 3 partial-to-
partial, and 3 correct-to-partial. Both arms passed all `18/18` guards. The
isolated arm caused no invented foreign facts.

## Resources

The run made 25 Luna calls and 5 Sol calls. Candidate latency totaled
`682,162.130 ms`; judge latency totaled `332,841.844 ms`. Control finals had
2,037 words; isolated finals had 2,033. Providers did not report tokens or
monetary cost. Resources did not affect quality selection.

## Cause analysis

| Finding | Input | Verifier | Final | Status |
|---|---|---|---|---|
| Prior foreign-fact contamination | Old multi-entry prompt exposed denial facts to all matters; clean input did not. | Clean counteroffer/account verifiers contain no foreign facts. | No clean final contains a frozen foreign-fact signature. | Isolation is a supported cause of removing the catastrophic contamination. |
| Counteroffer repair | Only the matching § 1681a(k)(1)(B)(iv) entry was added. | Verifier made the branch definite. | Final preserved it; item partial → correct. | Supported guide benefit. |
| Account residual error | Guide says use (A), “not (F)(ii).” | Verifier categorically rejects (F)(ii). | Final repeats the rejection. | Verified guide-content error, not context contamination. |
| FCRA single-law loss | Only a neutral, question-scoped sentence was added. | Isolated verifier emphasized counsel review and omitted the access record. | Final imposed a counsel hold and lost two item states. | Observed loss; neutral-text causation versus sample variation is unknown without repetition. |

The old `-16.150` account collapse did not recur: the clean account delta was
`-1.100`, and no denial facts appeared. Cross-run score sizes are descriptive,
not a same-call causal contrast. The clean trace nevertheless confirms that
the old foreign facts came from the shared prompt and are absent under physical
isolation.

## Where the prior method went wrong

The prior design treated an instruction to ignore nonmatching entries as a
context boundary. It was not a boundary. The first isolated setup also reused
a mislabeled FCRA packet. This version fixed both setup defects. The remaining
account problem is substantive: the isolated guide itself overstates the law.

## Limits

This is Luna Medium with one sample per question and one Sol Medium judgment
per pair. It covers five frozen matters. It does not test Gemini, VALL,
repetition, runtime selection, application behavior, or another judge. The
single-law losses may include ordinary generation variation.

## Next step

No further run is authorized. The smallest later repair would remove the
categorical “not (F)(ii)” statement from the account guide and state how (A)
and (F)(ii) relate, while adding no guide at all to the two single-law controls.
It must retain the clean context gate and the counteroffer result. Do not add
routing, another model, VALL, or application work to this record.
