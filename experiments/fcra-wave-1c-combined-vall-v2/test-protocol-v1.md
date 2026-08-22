# Wave 1C v2: Combined Regulation B and FCRA VALL smoke — Test Protocol, Version 1

Status: **ready to freeze**

## Decision question

Are the corrected combined materials ready for routing tests, and where does
the first material answer failure occur?

## Objective and target population

- Quality is primary. Runtime, tokens, cost, and preparation effort remain
  separate measurements.
- Target population: the three frozen Wave 1C issue families, one distinct
  product-counsel question each.
- Candidate: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Sole grader: `gpt-5.6-sol / medium`.
- The condition is ready only if all three final answers are usable, every
  failure is traceable, and no systematic corpus defect invalidates routing.

## Hypothesis and rivals

Primary hypothesis: the passed bounded materials support three usable combined-
law answers without a systematic corpus error.

| Rival | Distinguishing observation |
|---|---|
| Source-free draft anchors later calls. | Verifier identifies an error but revision preserves it. |
| Material package remains incomplete. | Same unsupported legal omission appears across answers despite full packet delivery. |
| Context transfer fails. | Authority and verifier contain the rule, but final answer loses it. |
| The method is ready. | All cells are usable, guards pass, required items are substantially complete, and misses are isolated. |

## Experimental unit and treatment

Each unit is one frozen matter. There is one sample per matter and one
condition: source-free draft, then exact question-specific official authority,
rules, casebook, and playbook, then verifier, then revision. The draft never
sees authority. The verifier and revision receive the same frozen combined
packet. There is no causal control arm in this smoke test.

## Held constants

| Factor | Frozen value |
|---|---|
| Questions | Exact Wave 1B v5 public question set. |
| Regulation B | Exact selected excerpts from frozen §§ 1002.2 and 1002.9 plus three frozen aids. |
| FCRA and Regulation V | Exact mapped authority units and indexed aids required by each question. |
| Candidate | Repository default model and default effort for all nine stages. |
| Judge | One identity-free Candidate A judgment per usable final answer; Sol Medium. |
| Answer length | Draft and revision each requested at no more than 500 words. |

## Evaluation

The one Sol call per answer scores legal accuracy 30%, material issue coverage
25%, practical usefulness/actionability 20%, source support/traceability 15%,
and communication 10%. The same call records every required-item state, every
critical guard, legal errors, omissions, citation defects, fact changes,
assumptions, product controls, notice steps, follow-up questions, and judge
uncertainty. Manual review audits all three drafts, ledgers, revisions,
judgments, and relevant authority. It is not outside-lawyer review.

## Failure, retry, and replacement rules

- Preserve any nonempty output even if its wrapper is malformed.
- Retry once only for a transient provider or judge execution failure.
- Never replace a weak usable output.
- If the verifier fails, revision still receives the complete packet and an
  unavailable-ledger marker.
- A cell fails only when no nonempty final revision exists. Do not score a
  no-answer as zero.
- Do not exclude any completed cell after seeing its quality.

## Resources and stopping rule

Planned successful calls: 9 candidate and 3 judge, total 12, below the 18-call
limit. Candidate stages run sequentially by matter. Judges run one at a time.
Stop after these cells. Do not add repetitions, another judge, research,
browser work, or Wave 2. Report latency, calls, usage, context characters,
estimated tokens, cost when reported, answer length, and work time separately.

## Freeze checklist

- [x] Origin complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts fixed.
- [x] Candidate and judge JSON schemas validated locally.
- [x] Expected calls reconcile at 12.
- [ ] Exact generated packets and artifacts hashed by freeze script.
- [ ] Freeze manifest status set to `frozen`.
