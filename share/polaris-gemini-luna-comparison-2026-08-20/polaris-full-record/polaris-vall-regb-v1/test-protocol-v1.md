# Polaris VALL Regulation B Comparison — Test Protocol, Version 1

Status: **frozen for execution**

## Decision question

Does the accepted VALL packet and two-pass flow improve Polaris's legal-answer
quality over its own raw answers on the same 20 Regulation B matters?

## Decision objective and target population

- Objective: identify the legal-quality leader between Polaris Raw and Polaris
  VALL.
- Target: the 20 matters in `polaris-raw-regb-v1` and one Polaris sample per
  matter.
- Observed leader: higher paired-judge mean aggregate, with the full dimension
  profile and required items also reported.
- Consistent leader: wins at least 14 of 20 paired matter scores, has no
  repeated same-type treatment-caused incorrect required item, and has no
  VALL-caused critical-guard breach.

## Primary hypothesis

VALL will have a higher mean aggregate than Raw and will win at least 14 of 20
paired matter scores without a repeated material error or critical breach.

## Rival hypotheses

| Rival | Different prediction | Distinguishing observation |
|---|---|---|
| Authority alone is not enough for Polaris | VALL sees complete law but still omits or misstates required items. | Complete ledger evidence followed by final-answer loss. |
| Gains are matter-specific | VALL improves some rule families and harms others. | Family and matter deltas have different signs. |
| The judge drives the difference | Stored answers do not support the judge's item transitions or findings. | Manual review reverses material paired findings. |

## Experimental unit and eligibility

The unit is one frozen matter with one exact raw answer and one VALL final
answer derived from that raw answer. There are 20 paired units. These are
previously exposed synthetic matters. They measure this fixed benchmark, not
new-question generalization. No cell is removed after scores are visible.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Raw | Exact stored answer from `polaris-raw-regb-v1`. | Control. |
| VALL | The same Raw answer as draft; one verifier and one revision call with question-specific oracle authority plus rules, casebook, and playbook. | VALL context and two calls. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact normalized raw-run question. |
| Draft | Exact stored raw answer and hash. |
| Candidate materials | Exact-hash parent oracle authority, rules, casebook, and playbook. |
| Provider | `polaris / polaris-advisor / default`. |
| Candidate calls | One verifier and one revision per matter; at most two Polaris calls at one time. |
| Judge | One blind paired `gpt-5.6-sol / medium` call per matter; at most one at one time. |
| Rubric | Accuracy 30%; coverage 25%; usefulness 20%; source support 15%; communication 10%. |

## Source and evaluator gate

Exact-hash reuse is allowed only if all four parent packages retain their
40/40 item and 5/5 guard coverage and passed independent review. Candidate
materials must not include checklists, guards, held-out answers, or scores.

## Primary endpoint and planned analysis

- Report both absolute mean aggregates and five mean dimensions.
- Report the paired VALL-minus-Raw mean, 95% paired t interval, median, range,
  positive/tie/negative counts, and each matter and family.
- Report all 160 required-item transitions and every material finding.
- Report remaining headroom recovered as paired gain divided by `100 - Raw`.
- Review every apparent treatment-caused loss and critical breach.
- There is one planned contrast. No multiple-comparison correction applies.

## Evaluation

Raw and VALL are shown as neutral Candidate A and Candidate B. Mapping
alternates across matters, 10 in each direction. The judge scores both answers
independently, returns eight item states for each, then compares them. The
mapping is revealed only after the output is stored. Manual review checks all
material findings, negative item transitions, and guards.

## Failure, retry, and replacement rules

- Usable output: any non-empty provider text, including prose outside JSON.
- Retry: one retry only for a recorded transient provider failure.
- Weak usable output is never replaced.
- If the verifier has no usable output, revision still gets the complete VALL
  packet and a clear unavailable-ledger marker.
- If revision has no usable output, preserve it and do not invent or score a
  VALL answer.
- A failed judge cell is preserved and retried only after the cause is recorded.
- No post-score exclusion.

## Expected resources

| Item | Expected |
|---|---:|
| Polaris verifier calls | 20 |
| Polaris revision calls | 20 |
| Sol Medium paired judgments | 20 |
| Independent new material reviews | 0; exact-hash reuse of four passed gates |

Resource measures are descriptive. They do not discount the legal-quality
leader.

## Quality selection and stopping rule

Complete all recoverable cells. The higher mean is the observed leader. Apply
the consistency and material-error rules above before calling it consistent.
A failed setup gives no hypothesis result. One sample per matter cannot prove
generation stability or an application default.

## Authorized scope

Experiment-local design, exact-hash material reuse, 40 Polaris calls, 20 Sol
Medium paired judgments, allowed retries, analysis, manual review, results,
and control-plane updates. No application edit, packet promotion, routing,
default change, second judge, commit, push, or deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Reused source-to-score coverage identified.
- [x] Candidate/evaluator separation design verified.
- [x] Exact candidate and judge models fixed.
- [x] All 20 raw answer hashes available.
- [x] Paired judge schema probe passed.
- [x] Blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
